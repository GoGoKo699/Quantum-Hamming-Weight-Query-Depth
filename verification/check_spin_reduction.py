#!/usr/bin/env python3
"""Deterministic tests of one-batch Hamming-weight spin reduction.

Requires NumPy and SciPy. No network, external data, or SDP solver is used.
Run from any directory: python path/to/check_spin_reduction.py
"""

from math import comb, sqrt

import numpy as np
from scipy.linalg import null_space
from scipy.optimize import linprog
from scipy.sparse import coo_matrix


TOL = 2e-9


def check(a, b, why):
    np.testing.assert_allclose(a, b, atol=TOL, rtol=TOL, err_msg=why)


def multiplicity(n, j2):
    k = (n - j2) // 2
    return comb(n, k) - (comb(n, k - 1) if k else 0)


def spins(n):
    return list(range(n % 2, n + 1, 2))


def spin_matrices(j2):
    """Basis in ascending magnetic number m=-j,...,j."""
    j = j2 / 2
    m = np.arange(j2 + 1, dtype=float) - j
    jp = np.zeros((j2 + 1, j2 + 1))
    for k, z in enumerate(m[:-1]):
        jp[k + 1, k] = sqrt((j - z) * (j + z + 1))
    return np.diag(m), (jp + jp.T) / 2, jp


def eigenbasis_x(j2):
    z, x, _ = spin_matrices(j2)
    vals, vecs = np.linalg.eigh(x)
    check(vals, np.diag(z), "spin J_x eigenvalues")
    return vecs


def walsh(n):
    h = np.ones((1, 1))
    h1 = np.array([[1., 1.], [1., -1.]]) / sqrt(2)
    for _ in range(n):
        h = np.kron(h, h1)
    return h


def explicit_schur(n):
    """Construct an independent full-space Schur basis via highest-weight nullspaces."""
    dim = 1 << n
    pop = np.array([i.bit_count() for i in range(dim)])
    jp = np.zeros((dim, dim))
    for i in range(dim):
        for k in range(n):
            if i & (1 << k):
                jp[i ^ (1 << k), i] = 1.
    jz = np.diag(n / 2 - pop)
    jx = (jp + jp.T) / 2
    blocks = {}
    for j2 in spins(n):
        t = (n - j2) // 2
        src = np.flatnonzero(pop == t)
        dst = np.flatnonzero(pop == t - 1)
        highs = (null_space(jp[np.ix_(dst, src)]) if t else np.ones((1, 1)))
        d = multiplicity(n, j2)
        assert highs.shape == (len(src), d)
        block_list = []
        for a in range(d):
            u = np.zeros(dim)
            u[src] = highs[:, a]
            cols = [u]
            for s in range(j2):
                # Starting at m=j and lowering to m-1; j-m+1=s+1.
                u = jp.T @ u / sqrt((j2 - s) * (s + 1))
                cols.append(u)
            block_list.append(np.column_stack(cols[::-1]))
        blocks[j2] = block_list
    basis = np.column_stack([b for bb in blocks.values() for b in bb])
    check(basis.T @ basis, np.eye(dim), "full Schur basis orthonormality")
    # Direct matrix check, including all off-block entries.
    for matrix, coord in [(jz, 0), (jx, 1), (jp, 2)]:
        target = np.zeros((dim, dim))
        offset = 0
        for j2 in spins(n):
            sj = spin_matrices(j2)[coord]
            for _ in blocks[j2]:
                m = j2 + 1
                target[offset:offset + m, offset:offset + m] = sj
                offset += m
        check(basis.T @ matrix @ basis, target, "full collective operator reduction")
    return pop, blocks


def reduced_block_weight(n, j2):
    return np.arange((n + j2) // 2, (n - j2) // 2 - 1, -1, dtype=int)


def check_multiplicity_and_projection(n):
    assert sum((j2 + 1) * multiplicity(n, j2) for j2 in spins(n)) == 2**n
    for t in range(n + 1):
        assert sum(multiplicity(n, j2) for j2 in spins(n) if j2 >= abs(n - 2*t)) == comb(n, t)
        for cap in spins(n):
            lhs = sum(multiplicity(n, j2) for j2 in spins(n) if abs(n - 2*t) <= j2 <= cap)
            l = (n - cap) // 2 - 1
            rhs = (comb(n, t) - (comb(n, l) if l >= 0 else 0)) if cap >= abs(n - 2*t) else 0
            assert lhs == rhs
    for j2 in spins(n):
        v = eigenbasis_x(j2)
        z = np.arange(j2 + 1) - j2 / 2
        for q in range((n + 1) // 2, n + 1):
            g = q - n / 2
            left = np.sum(v[z >= -g, :] ** 2, axis=0)
            right = (1 + np.sum(v[np.abs(z) <= g, :] ** 2, axis=0)) / 2
            check(left, right, "inclusive window symmetry on parity grid")


def check_full_instance(n, q, pop, blocks, rng):
    dim = 1 << n
    # Nonuniform deterministic amplitudes, with a deliberately vanishing
    # interior layer when available to test the pseudoinverse argument.
    w = (1 + (np.arange(n + 1) * 7 + n) % 11).astype(float)
    w[q + 1:] = 0.
    if q >= 2:
        w[1] = 0.
    w /= np.dot([comb(n, t) for t in range(n + 1)], w)
    D = np.sqrt(w[pop])
    H = walsh(n)
    # A genuinely arbitrary (not permutation-symmetric) full-space projective
    # POVM, converted to (n+1) effects, exercises the multiplicity averaging.
    R, _ = np.linalg.qr(rng.standard_normal((dim, dim)))
    E = [R[:, idx] @ R[:, idx].T for idx in np.array_split(np.arange(dim), n + 1)]
    tau = [(D[:, None] * H[:, pop == h]) @ (D[:, None] * H[:, pop == h]).T for h in range(n + 1)]
    check(sum(np.trace(a) for a in tau), 1., "normalization of unnormalized ensemble")
    s_full = sum(float(np.sum(a * e)) for a, e in zip(tau, E))
    s_reduced = 0.
    s_sdp = 0.
    s_reconstructed = 0.
    pgm_reduced = 0.
    recon_tau = [np.zeros((dim, dim)) for _ in range(n + 1)]
    for j2, copies in blocks.items():
        d = len(copies)
        t = reduced_block_weight(n, j2)
        Dj = np.diag(np.sqrt(w[t]))
        Di = np.diag(np.divide(1., np.sqrt(w[t]), out=np.zeros(j2 + 1), where=w[t] > 0))
        P_support = np.diag((w[t] > 0).astype(float))
        # Invert h=n/2-m_x: ascending m_x corresponds to descending h.
        v = eigenbasis_x(j2)
        pj = {int(h): np.outer(v[:, k], v[:, k]) for k, h in enumerate(t)}
        Z = np.zeros((j2 + 1, j2 + 1))
        E_j = [sum((b.T @ e @ b for b in copies), start=Z.copy()) / d for e in E]
        B_j = [Dj @ e @ Dj for e in E_j]
        check(sum(E_j), np.eye(j2 + 1), "multiplicity-averaged POVM complete")
        check(sum(B_j), Dj @ Dj, "SDP completeness")
        assert min(np.linalg.eigvalsh(b).min() for b in B_j) >= -TOL
        # Reconstruct complete effects, including zero-amplitude coordinates.
        E1 = [Di @ b @ Di for b in B_j]
        E1[0] += np.eye(j2 + 1) - P_support
        check(sum(E1), np.eye(j2 + 1), "SDP inverse construction")
        for h in range(n + 1):
            target = pj.get(h, Z)
            tj = Dj @ target @ Dj
            for b in copies:
                recon_tau[h] += b @ tj @ b.T
            s_reduced += d * float(np.sum(tj * E_j[h]))
            s_sdp += d * float(np.sum(target * B_j[h]))
            s_reconstructed += d * float(np.sum(tj * E1[h]))
            pgm_reduced += d * float(np.sum(tj * target))
            # Two finite per-label upper estimates used by the analytic proof.
            payoff = float(np.sum(target * B_j[h]))
            C = np.diag((t <= q).astype(float))
            assert payoff <= np.sum(target * C) * np.trace(B_j[h]) + TOL
            assert payoff <= np.sum(target * (Dj @ Dj)) + TOL
    for actual, reconstructed in zip(tau, recon_tau):
        check(actual, reconstructed, "full ensemble reconstructed from Schur blocks")
    check(s_full, s_reduced, "arbitrary full POVM vs Schur POVM")
    check(s_full, s_sdp, "linear SDP objective vs arbitrary full POVM")
    check(s_full, s_reconstructed, "SDP inverse reconstruction preserves score")
    pgm_full = sum(np.sum(a * (H[:, pop == h] @ H[:, pop == h].T)) for h, a in enumerate(tau))
    check(pgm_full, pgm_reduced, "direct Hadamard readout score")


def finite_bounds(n, q):
    """Numerical lower bound (one explicit strategy) and upper bound (LP relaxation).

    p_t=C(n,t) w_t is total amplitude weight at mask size t. For each
    (j,h), s and a are d_j-scaled payoff and trace variables respectively.
    Constraints s<=c*a and s<=b keep the two per-label bounds but drop PSD
    coupling. Consequently the LP is an outer relaxation, never an exact-SDP
    solve. Floating point LP output is illustrative, not an interval certificate.
    """
    # The variable list: p[0:q+1], a[j,h] for allowed spin labels, s[j,h].
    labels = [(j2, k) for j2 in spins(n) for k in range(j2 + 1)]
    L = len(labels)
    p_idx = lambda t: t
    a_idx = lambda i: q + 1 + i
    s_idx = lambda i: q + 1 + L + i
    N = q + 1 + 2 * L
    eq_r, eq_c, eq_d = [], [], []
    ineq_r, ineq_c, ineq_d = [], [], []
    def put(r, c, x, rr, cc, dd):
        if x:
            rr.append(r); cc.append(c); dd.append(x)
    for t in range(q + 1):
        put(0, p_idx(t), 1., eq_r, eq_c, eq_d)
    c = np.zeros(N)
    c[q + 1 + L:] = -1.
    mask_count = sum(comb(n, t) for t in range(q + 1))
    lp_rows = 0
    lower = 0.
    for row, j2 in enumerate(spins(n), 1):
        d = multiplicity(n, j2)
        t = reduced_block_weight(n, j2)
        V2 = eigenbasis_x(j2) ** 2
        valid = t <= q
        ratios = np.array([d / comb(n, int(k)) if good else 0. for k, good in zip(t, valid)])
        for z in t[valid]:
            put(row, p_idx(int(z)), -float(d / comb(n, int(z))), eq_r, eq_c, eq_d)
        # Uniform over all allowed masks + Hadamard readout.
        lower += (d / mask_count) * float(np.sum(np.sum(V2[valid, :], axis=0) ** 2))
        for k in range(j2 + 1):
            i = lp_rows
            lp_rows += 1
            assert labels[i] == (j2, k)
            put(row, a_idx(i), 1., eq_r, eq_c, eq_d)
            pr = np.sum(V2[valid, k])
            put(2*i, s_idx(i), 1., ineq_r, ineq_c, ineq_d)
            put(2*i, a_idx(i), -float(pr), ineq_r, ineq_c, ineq_d)
            put(2*i+1, s_idx(i), 1., ineq_r, ineq_c, ineq_d)
            for z, tval in enumerate(t):
                if valid[z]:
                    put(2*i+1, p_idx(int(tval)), -float(V2[z, k] * ratios[z]), ineq_r, ineq_c, ineq_d)
    neq = len(spins(n)) + 1
    Aeq = coo_matrix((eq_d, (eq_r, eq_c)), shape=(neq, N)).tocsr()
    Aub = coo_matrix((ineq_d, (ineq_r, ineq_c)), shape=(2*L, N)).tocsr()
    beq = np.zeros(neq); beq[0] = 1.
    res = linprog(c, A_ub=Aub, b_ub=np.zeros(2*L), A_eq=Aeq, b_eq=beq,
                  bounds=(0., None), method="highs")
    assert res.success, res.message
    upper = -res.fun
    interrogation = mask_count / 2**n
    assert interrogation <= lower + 1e-8 <= upper + 2e-8 <= 1. + 3e-8
    return interrogation, lower, upper


def main():
    rng = np.random.default_rng(20261221)
    instances = 0
    for n in range(2, 8):
        check_multiplicity_and_projection(n)
        pop, blocks = explicit_schur(n)
        for q in sorted(set((0, 1, n // 2, (n + 1) // 2, n))):
            check_full_instance(n, q, pop, blocks, rng)
            instances += 1
    print(f"FULL-SPACE CHECKS: {instances} (n=2,...,7), all passed")
    for n in (8, 9, 16, 17, 32, 33, 64, 65):
        q = (n + 1) // 2
        a, b, c = finite_bounds(n, q)
        print(f"n={n:2d}, q={q:2d}: string recovery={a:.8f}, Hamming readout={b:.8f}, LP upper={c:.8f}")
    # Endpoint checks are exact independent of numerical optimization.
    for n in (2, 3, 4, 5):
        _, _, upper0 = finite_bounds(n, 0)
        check(upper0, comb(n, n // 2) / 2**n, "zero query optimum")
        a, b, uppern = finite_bounds(n, n)
        check([a, b, uppern], [1., 1., 1.], "full query endpoint")
    print("LP RELAXATION: deterministic finite tests passed")


if __name__ == "__main__":
    main()
