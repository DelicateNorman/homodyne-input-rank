"""Check determinant geometry independently of propagation."""

from flint import acb, arb, ctx
from itertools import permutations
from fractions import Fraction as Q
import sympy as sp

ctx.prec = 208


def cost(z):
    return 1 - (1 - z * z).sqrt()


def patch():
    z = acb(arb(1, ".001"), arb(".25", ".001"))
    root = (1 - z * z).sqrt()
    assert root.real > 0
    assert (1 / root**3).real < -1 and abs(z / root) < 2
    real = arb(0, ".001")
    assert 1 / (1 - real * real).sqrt() ** 3 >= 1 - arb("1e-4")
    print("complex box: Re I'' < -1, |I'| < 2; real control positive")


def geometry(k):
    tv = sp.symbols("t0:" + str(k))
    uv = sp.symbols("u0:" + str(k))
    i = list(range(k))

    def change(perm):
        return [(tv[a] + tv[b] + uv[a] - uv[b]) / 2 for a, b in enumerate(perm)] + [
            (uv[a] + uv[b] + tv[a] - tv[b]) / 2 for a, b in enumerate(perm)
        ]

    if k <= 4:
        for p in permutations(i):
            new = change(p)
            assert abs(sp.Matrix(new).jacobian(tv + uv).det()) == 1
            assert sp.expand(sum(new[:k]) - sum(tv)) == 0
    # Exact rational grid: separated inputs with nonconstant sum coordinate.
    gap = Q(1, 2000 * k)
    width = gap**2 / (64 * k)
    t = [(j - k // 2) * gap for j in i]
    u = [Q((-1) ** j, 2) * width for j in i]
    x = [(s + h) / 2 for s, h in zip(u, t)]
    y = [(s - h) / 2 for s, h in zip(u, t)]
    z = acb(1, arb(1) / 4)

    def ar(q):
        return arb(q.numerator) / q.denominator

    table = [[cost(z + ar(a - b)).real for b in y] for a in x]
    wrong = [[cost(ar(a - b)).real for b in y] for a in x]

    def margin(M, p):
        return sum(M[j][v] - M[j][j] for j, v in enumerate(p))

    count = 0
    for p in permutations(i):
        if list(p) == i:
            continue
        assert sum(x[j] - y[v] for j, v in enumerate(p)) == sum(t)
        assert margin(table, p) > ar(gap**2 / 16)
        assert margin(wrong, p) < 0
        count += 1
    return count


def minors(k):
    # A degree k-2 kernel has rank <= k-1. One extra degree has full rank.
    v = [Q(j - 1, 2 * k) for j in range(k)]
    w = [Q(2 * j + 1, 4 * k) for j in range(k)]
    for s in [Q(-1, 4), Q(0), Q(1, 7)]:

        def table(power):
            return sp.Matrix(
                [[(1 + (x + s / 2) * (y - s / 2)) ** power for y in w] for x in v]
            )

        assert table(k - 2).rank() == k - 1
        assert table(k - 1).det() != 0


if __name__ == "__main__":
    patch()
    print(
        sum(geometry(k) for k in range(2, 8)),
        "strict complex margins and reversed real margins",
    )
    for k in range(2, 8):
        minors(k)
    print("18 exact translated minors with 18 added-degree controls")
