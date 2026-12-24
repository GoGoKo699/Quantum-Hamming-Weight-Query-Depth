"""Finite checks of the loss law. Run with Python 3.10+ and NumPy."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb, pi, sqrt

import numpy as np

TOL = 1e-11


def check_words(n, q, m):
    """Count virtual words, collapse idles, trace physical letters, decode."""
    total = 2 * q - m
    t = q - m
    # All idle labels correspond to a single physical plus letter, coded n.
    words = Counter(tuple(min(i, n) for i in word)
                    for word in permutations(range(total), q))

    def mask(word):
        return sum(1 << i for i in word if i != n)

    assert sum(v for w, v in words.items() if w[0] == n) * total == (
        (total - n) * sum(words.values()))
    all_bits = np.arange(1 << n)
    parity = np.array([(-1.) ** i.bit_count() for i in range(1 << n)])
    signs = parity[all_bits[:, None] & all_bits[None, :]]
    hadamard = signs / sqrt(1 << n)
    peak = 0.
    for erased in combinations(range(q), m):
        branches = defaultdict(Counter)
        for word, copies in words.items():
            lost = tuple(word[i] for i in erased)
            kept = tuple(word[i] for i in range(q) if i not in erased)
            branches[lost][kept] = copies
        for lost, kept_words in branches.items():
            missing = mask(lost)
            idle_left = total - n - lost.count(n)
            size = sum(kept_words.values())
            orders = Counter(mask(w) for w in kept_words)
            vec = np.zeros(1 << n)
            # Project onto the uniform ordering for each mask.
            for word, copies in kept_words.items():
                s = mask(word)
                vec[s] += sqrt(copies / (size * orders[s]))
            assert abs(np.linalg.norm(vec) - 1) < TOL
            for s, amp in enumerate(vec):
                d = t - s.bit_count()
                prob = (comb(idle_left, d) / comb(2 * t, t)
                        if not s & missing and 0 <= d <= idle_left else 0.)
                peak = max(peak, abs(amp - sqrt(prob)))
            # The lost phase is common to the branch. Columns index all x.
            decoded = (hadamard @ (vec[:, None] * signs)) ** 2
            expected = vec.sum() ** 2 / (1 << n)
            for flip in range(1 << n):
                if flip & missing == flip:
                    score = decoded[all_bits ^ flip, all_bits]
                    peak = max(peak, float(np.max(abs(score - expected))))
    assert peak < TOL
    print(f"n={n}, q={q}, m={m}: {len(words)} physical words, max error {peak:.3g}")


def check_estimator(n, q, m):
    """Independently enumerate the ideal experiment for every input weight."""
    total = 2 * q - m
    for k in range(n + 1):
        first = second = 0.
        for lost in combinations(range(total), m):
            real = [i for i in lost if i < n]
            survivors = k - sum(i < k for i in real)
            for fair in product((0, 1), repeat=len(real)):
                weight = 1 / (comb(total, m) * (1 << len(real)))
                estimate = n / 2 + (survivors + sum(fair) - n / 2) / (1 - m / total)
                first += weight * estimate
                second += weight * (estimate - k) ** 2
        assert abs(first - k) < TOL and second <= 2 * m + TOL


def check_marks():
    """Enumerate repeated letters and plus entries, with two and three losses."""
    for word in product(range(4), repeat=5):  # 0,1,2 are active, 3 is idle
        odd = {i for i in range(3) if word.count(i) % 2}
        marks = {word.index(i) for i in odd}
        for m in (2, 3):
            histogram = Counter()
            for lost in combinations(range(5), m):
                k = len(marks.intersection(lost))
                unknown = {word[i] for i in lost} - {3}
                assert len(odd & unknown) >= k
                histogram[k] += 1
            for k in range(m + 1):
                assert histogram[k] == comb(len(odd), k) * comb(5-len(odd), m-k)


def check_coefficients(n, k, masks):
    """Compare a bilinear tensor Fourier coefficient with fixed-weight signs."""
    p = k / n
    exact = np.zeros((len(masks), len(masks)))
    for i, s in enumerate(masks):
        for j, t in enumerate(masks):
            d = (s ^ t).bit_count()
            exact[i, j] = sum((-1)**r * comb(d, r) * comb(n-d, k-r)
                              for r in range(min(k, d)+1)) / comb(n, k)
    if (n, k) == (8, 3):
        assert abs(exact[1, 2] + 1 / 14) < TOL
    # Strip the common inactive factors so the check can also cover n=48.
    width = max(masks).bit_length()
    coefficient = np.zeros_like(exact, dtype=complex)
    for j in range(n + 1):
        theta = 2 * pi * j / (n + 1)
        h = 1 - p + p * np.exp(1j * theta)
        active = [(1 - p - p * np.exp(1j * theta)) / h,
                  2 * sqrt(p * (1-p)) * np.exp(.5j * theta) / h]
        rows = []
        for s in masks:
            row = np.ones(1)
            for i in range(width):
                row = np.kron(row, active if s & (1 << i) else [1, 0])
            rows.append(row)
        v = np.array(rows)
        coefficient += np.exp(-1j * k * theta) * h**n * (v @ v.T)
    coefficient /= (n+1) * comb(n, k) * p**k * (1-p)**(n-k)
    discrepancy = np.max(abs(coefficient - exact))
    assert discrepancy < TOL
    print(f"n={n}, k={k}: fixed-weight error {discrepancy:.3g}")


if __name__ == "__main__":
    for model in ((5, 4, 1), (6, 5, 2)):
        check_words(*model)
        check_estimator(*model)
    check_estimator(10, 9, 2)
    check_marks()
    for n, k in [(8, 3), (48, 12), (48, 24), (48, 36)]:
        check_coefficients(n, k, [0, 3, 6, 9, 13])
    print("PASS")
