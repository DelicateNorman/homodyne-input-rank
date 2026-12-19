"""Rational integration on either side of the box-length average."""

from fractions import Fraction as Q
from math import ceil


def compare(B, width, k):
    A = B + width
    N = ceil(2 * A * B)
    # Probe g(p)=p^k on [B,3B], positive side only.
    js = list(range(N + 1, ceil(6 * B * A) + 1))
    original = Q(0)
    split = {B, 3 * B}
    for j in js:
        lo = max(B, Q(j) / (6 * B))
        hi = min(A, Q(j) / (2 * B))
        if lo < hi:
            original += (Q(j, 2) ** k) * (lo ** (-k) - hi ** (-k)) / (2 * k * width)
        for t in [Q(j) / (2 * A), Q(j) / (2 * B)]:
            if B < t < 3 * B:
                split.add(t)
    points = sorted(split)
    dual = Q(0)
    single = Q(0)
    for a, b in zip(points, points[1:]):
        p = (a + b) / 2
        count = sum(2 * p * B < j < 2 * p * A for j in js)
        assert count <= 2 * p * width + 1
        weight = (b**k - a**k) / (2 * width * k)
        dual += count * weight
        single += int(count > 0) * weight
    assert original == dual
    assert dual <= (1 + 1 / (2 * width * B)) * ((3 * B) ** (k + 1) - B ** (k + 1)) / (
        k + 1
    )
    assert single < dual


if __name__ == "__main__":
    for B in [Q(1), Q(3, 2), Q(5, 2), Q(3), Q(9, 2)]:
        for width in [Q(1, 2) / B, Q(4, 5) / B, Q(1) / B]:
            for k in range(1, 5):
                compare(B, width, k)
    print("60 rational averages and 60 missing-multiplicity controls")
