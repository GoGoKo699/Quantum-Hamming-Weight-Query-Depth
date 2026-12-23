"""Numerical diagnostics for two flagged losses. Run with Python 3, NumPy, SciPy."""

import numpy as np
from scipy.optimize import brentq
from scipy.stats import binom


def equation(z):
    return 15 * (1 - z * z) - 24 * z + np.sqrt(10) * (5 - z) * np.hypot(1, z)


z = brentq(equation, 0.871, 0.872, xtol=1e-15)
c = 1 / np.hypot(1, z)
s = c * z
A, B, C, T = c + 5 * s, 5 * c - s, 5 * c + s, np.sqrt(10)
V = ((A + T) ** 2 / 4 + (C * C + 10) / 2) / 36
u = np.array([c, 0, 0, s])
v = np.array([-s, 0, 0, c])
F = np.array([0, 1, 1, 0]) / np.sqrt(2)


def povm(t):
    f = np.sqrt(1 - t * t / 16) * F + t * v / 4
    p = np.outer(u + f, u + f) / 2
    r = np.outer(u - f, u - f) / 2
    return np.array([p, np.eye(4) - p - r, r])


# Generate the ensemble directly from the product letters, including the prior.
letters = np.array([[1, np.sqrt(5)], [1, -np.sqrt(5)]]) / np.sqrt(6)
states = np.kron(letters, letters)
labels = np.array([0, 1, 1, 2])
R = np.array([states[labels == i].T @ states[labels == i] / 4 for i in range(3)])
Y = sum(r @ m for r, m in zip(R, povm(0)))
assert np.max(np.abs(Y - Y.T)) < 1e-13 and abs(np.trace(Y) - V) < 1e-13
Dinv = np.diag([6, 6 / np.sqrt(5), 6 / np.sqrt(5), 6 / 5])
Z = Dinv @ Y @ Dinv
g = Z.diagonal()
assert g[0] > g[1] > 1 > g[3] and abs(g[1] - g[2]) < 1e-14
print("z, c, s, optimum:", z, c, s, V)
print("Diagonal prices:", g)
for i, r in enumerate(R):
    slack = Z - Dinv @ r @ Dinv
    eig = np.linalg.eigvalsh(slack)
    print("dual slack", i, eig)
    assert eig.min() > -2e-13
assert abs(g @ np.array([1, 5, 5, 25]) / 36 - V) < 2e-14
# False strengthening: one cannot charge a repeated address by duplicating its parity.
assert 16 * g[3] + g[0] < 17 / 2 + 4
print("Repeated-index negative control:", 16 * g[3] + g[0], "<", 17 / 2 + 4)

for t in np.linspace(-1, 1, 2001):
    M = povm(t)
    assert np.max(np.abs(M @ M - M)) < 1e-14
    probs = np.einsum("ij,ijk,ik->i", states, M[labels], states)
    w = np.array([1 + t, 1 - t]) / 2
    direct = probs @ np.kron(w, w)
    h = np.sqrt(1 - t * t / 16)
    formula = (
        (1 + t * t) * ((A + T * h) ** 2 + B * B * t * t / 16) / 4
        + B * (A + T * h) * t * t / 4
        + (1 - t * t) * (10 + C * C * h * h) / 2
    ) / 36
    assert abs(direct - formula) < 2e-14 and direct >= V + t * t / 36 - 2e-14
fixed = states[0] @ povm(0)[0] @ states[0]
bit = (3 + np.sqrt(5)) / 6
print(
    "Fixed decoder on 00, separate sum (fair), whole string:",
    fixed,
    bit**2 + (1 - bit) ** 2 / 2,
    bit**2,
)
assert fixed < bit**2 < V and bit**2 + (1 - bit) ** 2 / 2 < V
# Whole-string variant. The same prices apply for the four separate outcomes
# with a different Z. Verify all four unweighted dual slacks.
a = np.array([1, np.sqrt(5), np.sqrt(5), 5])
prices = a.sum() / (4 * a)
for row in np.kron([[1.0, 1.0], [1.0, -1.0]], [[1.0, 1.0], [1.0, -1.0]]):
    assert np.linalg.eigvalsh(np.diag(prices) - np.outer(row, row) / 4).min() > -1e-13
assert (
    prices[0] > prices[1] > 1 > prices[3]
    and abs(prices @ (a * a) / 36 - bit**2) < 1e-13
)


# Lower bound counting only branches with two distinct active labels
# and a correct Walsh readout of the remaining n-2 bits.
def finite(n):
    q = 3 * n // 5
    rest = np.arange(q + 1)
    pmf = binom.pmf(rest, n - 2, 0.5)
    norm = binom.cdf(q, n, 0.5)
    amp = []
    for j in (0, 1, 2):
        k = rest + j
        d = np.maximum(0, (q - k) // 2)
        r = n - k
        if j == 0:
            h = 4 * d * (d - 1) / (r * (r - 1))
        elif j == 1:
            h = 2 * d / r
        else:
            h = (k <= q).astype(float)
        amp.append(pmf @ np.sqrt(h) * np.sqrt(n * (n - 1) / (norm * q * (q - 1))) / 2)
    a, b, d = amp
    # For each possible true weight, average over a sample without replacement.
    m = np.arange(n + 1, dtype=float)
    scores = np.zeros_like(m)
    for j, chance in enumerate([(n - m) * (n - m - 1), 2 * m * (n - m), m * (m - 1)]):
        t = 1 - 2 * np.clip(m - j, 0, n - 2) / (n - 2)
        h = np.sqrt(1 - t * t / 16)
        if j == 1:
            prob = (s * a + c * d) ** 2 * h * h + 2 * b * b
        else:
            prob = (
                c * a + s * d + np.sqrt(2) * b * h + (1 - j) * t * (c * d - s * a) / 4
            ) ** 2 / 2
        scores += chance * prob / (n * (n - 1))
    return scores.min(), scores.argmin(), np.array([a, b, b, d])


for n in [100, 1000, 10000, 100000]:
    val, k, amp = finite(n)
    print(
        "n=%d  retained success >= %.10f (numerical), minimum at weight %d"
        % (n, val, k)
    )
    print(" amplitudes", amp)
assert abs(val - V) < 0.0002
print("PASS")
