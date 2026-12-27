'Check a finite encoder in port order, including the finite probability certificate.'
from itertools import combinations, product
from math import comb, isqrt
from fractions import Fraction as F
import numpy as np
if not __debug__:
    raise RuntimeError('Enable assertions to run this verification')

# GF(3^6) in the basis 1,x,...,x^5 modulo x^6+x^5+x^4+1.
# Rolling shifts x^5 into the constant slot, so subtract it twice there.
# Check every nonzero element has a multiplicative inverse.
Q = 729
pw = 3 ** np.arange(6)
digits = np.arange(Q)[:, None] // pw % 3
plus = (digits[:, None, :] + digits[None, :, :]) % 3 @ pw
neg = -digits % 3 @ pw
prod = np.zeros((Q, Q), int)
coeff = digits.copy()
for j in range(6):
    prod = plus[prod, coeff[:, None, :] * digits[None, :, j, None] % 3 @ pw]
    coeff = (np.roll(coeff, 1, axis=1) - coeff[:, 5, None] * np.array([2, 0, 0, 0, 1, 1])) % 3
inv = (prod == 1).argmax(axis=1)
assert np.all(prod[np.arange(1, Q), inv[1:]] == 1)

def total(values):
    return int(digits[values].sum(axis=0) % 3 @ pw)

def sub(a, b):
    return plus[a, neg[b]]

def evaluate(c, t):
    z = 0
    for a in reversed(c):
        z = plus[a, prod[z, t]]
    return z

def interpolate(points, vals):
    a = np.array([[1, t, prod[t, t], prod[t, prod[t, t]], y] for t, y in zip(points, vals)], dtype=int)
    for j in range(4):
        a[j] = prod[a[j], inv[a[j, j]]]
        for i in range(4):
            if i != j:
                a[i] = sub(a[i], prod[a[i, j], a[j]])
    assert np.array_equal(a[:, :4], np.eye(4))
    return a[:, 4]

def rot(t, k):
    return t[k:] + t[:k]

def canon(t):
    return min((rot(t, k) for k in range(3)))

# Test 149 singles, 15 doubles and a plus, including a repeated symbol in one triple.
a = list(range(149)) + [j for j in range(149, 164) for _ in range(2)] + [300 + 164]
a[1], a[149] = (a[149], a[1])
a[2], a[150] = (a[150], a[2])
L = 108
base = sum([canon(a[i:i + 3]) for i in range(0, L, 3)], []) + a[L:]
coeff = [136, 572, total(base), total(prod[np.arange(180), base])]
shares = [evaluate(coeff, j) for j in range(6)]
trits = digits[shares].reshape(-1)

def ordmap(ds):
    return sum([rot([i, i + 1, i + 2], ds[i // 3]) for i in range(0, L, 3)], []) + list(range(L, 180))
word = np.array(base)[ordmap(trits)]

# Reconstruct all six rotations per group using just the four intact groups.
dec = {}
for keep in combinations(range(6), 4):
    values = []
    for group in keep:
        ds = []
        for i in range(group * 18, group * 18 + 18, 3):
            triple = word[i:i + 3].tolist()
            ds.append(next((k for k in range(3) if rot(canon(triple), k) == triple)))
        values.append(ds @ pw)
    c = interpolate(keep, values)
    assert np.array_equal(c, coeff)
    dec[keep] = (c, ordmap(digits[[evaluate(c, j) for j in range(6)]].reshape(-1)))

# Solve on canonical positions, even when two erased slots are in one triple.
passed = 0
for i, j in combinations(range(180), 2):
    keep = tuple((u for u in range(6) if u not in (i // 18, j // 18)))[:4]
    c, idx = dec[keep]
    rest = [k for k in range(180) if k not in (i, j)]
    p, q = (idx[i], idx[j])
    u = sub(c[2], total(word[rest]))
    v = sub(c[3], total(prod[np.array(idx)[rest], word[rest]]))
    a0 = prod[sub(v, prod[q, u]), inv[sub(p, q)]]
    assert (a0, sub(u, a0)) == (word[i], word[j])
    passed += 1

# Each pair of shares must realize every pair of symbols exactly once.
for i, j in combinations(range(6), 2):
    s, t = [plus[plus[np.arange(Q)[:, None], prod[k, :]], evaluate([0, 0] + coeff[2:], k)] for k in (i, j)]
    assert np.bincount((s * Q + t).ravel(), minlength=Q ** 2).min() == 1
print('position pairs', passed, 'four-share subsets', 15, 'joint share histograms', 15)


def check_conditioning():
    """Two touched groups, with 1, 2 or 3 admissible rotations per trit.

    A four-coefficient example over GF(3) tests the affected
    projections only, without decoding the entire polynomial. Integrate over the free coefficients and compare the
    positive amplitudes on the canonical words, retaining their phases.
    """
    for points in [(0,), (1,), (0, 1), (1, 2)]:
        for allowed in product(((0,), (0, 2), (0, 1, 2)), repeat=len(points)):
            probabilities = []
            for h0, h1 in product(range(3), repeat=2):
                good = []
                for r, s in product(range(3), repeat=2):
                    y = tuple((r+s*z+h0*z**2+h1*z**3) % 3 for z in points)
                    if all(v in choices for v, choices in zip(y, allowed)):
                        good.append(y)
                target = list(product(*allowed))
                assert sorted(good) == sorted(target * 3**(2-len(points)))
                probabilities.append(F(len(good), 9))
            assert len(set(probabilities)) == 1
            # The conditional inner products between different canonical
            # branches are tested after coherent removal of rotations.
            x = np.exp(2j*np.pi*np.arange(9)/9)/3
            psi = x * np.sqrt(np.array(probabilities, dtype=float))
            assert np.max(abs(np.outer(psi, psi.conj()) -
                              np.outer(x, x.conj())*len(target)/3**len(points))) < 1e-14


def root_bounds(x):
    unit = 10**35
    k = isqrt(x.numerator * unit**2 // x.denominator)
    return F(k, unit), F(k+1, unit)


def amplitude(j):
    n, q = 300, 180
    W = sum(comb(n, k) for k in range(q+1))
    scale = F(n*(n-1), q*(q-1)*W*2**(n-2))
    # Include binomial coefficients under the radical before rounding.
    lo = hi = F(0)
    for k in range(j, q+1):
        mass = (scale * comb(n-2, k-j)**2 * 2**(2-j) *
                F(comb((q-k)//2, 2-j), comb(n-k, 2-j)))
        left, right = root_bounds(mass)
        lo += left
        hi += right
    return lo, hi


def score_bounds():
    # Each product below is monotone in its positive factors. Bound
    # the negative term of B using the opposite endpoint.
    amp = [amplitude(j) for j in range(3)]
    b = F(1, 12)
    R, L, S = [], [], []
    for i in (0, 1):
        a, e, d = (p[i] for p in amp)
        f = root_bounds(F(1, 181))[i]
        c, s = 10*f, 9*f
        h = root_bounds(1-b*b)[i]
        A = a*c+d*s
        B = d*c-amp[0][1-i]*9*root_bounds(F(1, 181))[1-i]
        assert B > 0
        C = a*s+d*c
        T = root_bounds(F(2))[i]*e
        R.append(((A+T*h)**2+(B*b)**2)/2)
        L.append((A+T*h)*B*b)
        S.append(T*T+(C*h)**2)
    slopes = [(R[i]-S[1-i])/2+L[i] for i in (0, 1)]
    assert slopes[0] > 0
    lower, upper = [(R[i]+S[i])/2-slopes[1-i]/299 for i in (0, 1)]
    assert F('0.75105295937') < lower <= upper < F('0.75105295939')
    for m in (464, 465):
        r = m-300
        score = (1+F(4*r*(r-1), m*(m-1)))/2
        assert (score >= F(3,4)) == (m == 465)
    print('minimum credited probability', float(lower), float(upper))


check_conditioning()
score_bounds()
