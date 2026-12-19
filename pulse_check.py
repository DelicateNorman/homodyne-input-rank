"""Interval quadrature versus the differentiated entire Bessel transform."""

from flint import arb, acb, ctx, acb_series as S
from math import factorial

ctx.prec = 224
pi = arb.pi()


def integrate(f):
    return 2 * acb.integral(
        lambda z, analytic: f(z), 0, pi / 2, rel_tol=1e-31, abs_tol=1e-32
    )


def series(c, k):
    ctx.cap = 2 * k + 2
    y = S([0, 1])
    polynomial = ((1 - y / 2 - (1 - y).sqrt()) * c).exp()
    assert polynomial[0] == 1 and polynomial[1] == 0
    assert all(polynomial[i].real > 0 for i in range(2, k + 1))
    return [polynomial[j] for j in range(k + 1)]


def trial(c, k):
    coeff = series(c, k)
    factor = 2 * arb(-c).exp()
    for s in [arb(0), arb(1) / 3, arb(19) / 20, arb(1), arb(23) / 20, arb(3) / 2]:

        def sampled(theta):
            t = theta.sin()
            b = theta.cos()
            P = 0
            for a in coeff[::-1]:
                P = P * t * t + a
            return factor * (c * b).sinh() * P * (c * s * t).cos() * b

        direct = integrate(sampled)
        z = S([s, 1])
        base = S.hypgeom([], [2], (1 - z * z) * (c * c) / 4)

        def weighted(correct):
            return (
                factor
                * pi
                * c
                / 2
                * sum(
                    v
                    * base[2 * j]
                    * factorial(2 * j)
                    * ((-1) ** j if correct else 1)
                    / c ** (2 * j)
                    for j, v in enumerate(coeff)
                )
            )

        result = weighted(True)
        assert direct.overlaps(result) and abs(direct - result) < arb("1e-22"), (
            c,
            s,
            direct,
            result,
        )
        assert not direct.overlaps(weighted(False))
    print("c, degree", c, k, ": six overlaps and six wrong-sign rejections")


if __name__ == "__main__":
    for pair in [(6, 3), (13, 5), (25, 7), (49, 9)]:
        trial(*pair)
