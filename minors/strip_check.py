"""Real strip integrals, sharp two-level example and discrete maximum principle."""

from mpmath import mp
from fractions import Fraction as Q
import sympy as sy

mp.dps = 64


def strip(a):
    # V(0,0) integral after integration by parts to avoid subtracting at zero.
    c = (
        2
        * a
        / mp.pi
        * mp.quad(lambda x: mp.sech(x) * mp.tanh(x) / x, [0, 1, 4, mp.inf])
    )
    p = mp.quad(lambda x: x * mp.sech(mp.pi * x / (2 * a)) / a, [0, a, 4 * a, mp.inf])
    assert max(abs(c - p), abs(c - 8 * a * mp.catalan / mp.pi**2)) < mp.mpf("1e-58")
    assert abs(c - 4 * a * mp.catalan / mp.pi**2) > 0.1 * a
    return c / a


def negative():
    r, t = sy.symbols("r t", positive=True)
    # kappa=1, r=|z|^2. Trace and determinant are radial.
    u = sy.symbols("u", real=True)
    A = sy.Matrix([[1 - t * u * u, -t * u], [-t * u, -t]])
    assert sy.expand(A.det() + t) == 0
    trace = sy.expand((A.T * A).trace()).subs(u**2, r)
    top = sy.symbols("top")
    poly = top**2 - trace * top + t**2
    slope = -poly.diff(r) / poly.diff(top)
    mixed = (slope / (2 * top)).subs({r: 0, top: 1})
    assert sy.cancel(mixed + t / (1 + t)) == 0
    print("two-level mixed derivative", sy.factor(mixed))


def ratios():
    # The limiting geometric sequence is attained if the recurrence is non-strict.
    for n in range(1, 37):
        d = Q(2, 9)
        for excess in (Q(1), Q(101, 100)):
            L = [Q(1)]
            for j in range(n):
                L.append(L[-1] * excess * d ** (j - n + 1))
            assert all(L[j + 1] * L[j - 1] == d * L[j] ** 2 for j in range(1, n))
            assert L[-1] / L[-2] == excess
            assert (all(L[j] > L[j - 1] for j in range(1, n + 1))) == (excess > 1)
    print("72 exact recurrence and endpoint cases")


if __name__ == "__main__":
    print(
        "strip center per half-width",
        *[mp.nstr(strip(mp.mpf(a)), 14) for a in (".3", "1", "2", "7.1")]
    )
    negative()
    ratios()
