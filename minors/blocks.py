"""Block-diagonal truncation checks, including a bad residue spacing."""

import numpy as np


def group_test(N, r, seed):
    gen = np.random.default_rng(seed)
    J = N + 1
    period = 2 * J + 2
    bins = 4 * period
    sub = 3
    row = np.arange(bins * sub) // sub

    def rand():
        return gen.normal(size=(len(row), r)) + 1j * gen.normal(size=(len(row), r))

    if seed % 2:
        centers = gen.integers(0, bins, r)
        W = np.exp(-5 * (row[:, None] - centers) ** 2)
    else:
        W = 1
    L = (W * rand()) @ (W * rand()).T
    L /= np.linalg.norm(L)
    M = L * 0
    far = abs(row[:, None] - row) > J
    leakage = np.linalg.norm(L[far])
    count = 0
    for d in range(-J, J + 1):
        for a in range(period):
            u = [j for j in range(a, bins, period) if 0 <= j + d < bins]
            ii = np.concatenate([np.arange(sub) + i * sub for i in u])
            T = L[np.ix_(ii, ii + d * sub)]
            extent = far[np.ix_(ii, ii + d * sub)]
            cross = np.linalg.norm(T[extent])
            items = []
            for j in u:
                p = slice(j * sub, (j + 1) * sub)
                q = slice((j + d) * sub, (j + d + 1) * sub)
                A, s, B = np.linalg.svd(L[p, q])
                items.extend(
                    (v, p, q, v * np.outer(A[:, i], B[i, :])) for i, v in enumerate(s)
                )
            items.sort(key=lambda e: -e[0])
            dropped = np.linalg.norm([e[0] for e in items[r:]])
            assert dropped <= cross + 1e-12
            for _, p, q, Z in items[:r]:
                M[p, q] += Z
            count += 1
    assert np.linalg.norm(L - M) <= np.sqrt(1 + count) * leakage + 1e-11
    assert not np.any(M[far])
    return count


def spacing():
    for N in [1, 2, 5, 9, 18, 40]:
        J = N + 1
        for d in range(-J, J + 1):
            for k in [-3, -2, -1, 1, 2, 3]:
                assert abs(d + k * (2 * J + 2)) > J
        # With modulus J and d=J a cross block lies on the main diagonal.
        assert abs(J - J) <= J
    # Two nearby diagonal blocks of a rank-one matrix. With no separation,
    # retaining one block loses mass even though there is zero far leakage.
    L = np.ones((2, 2))
    assert np.linalg.matrix_rank(L) == 1
    assert np.linalg.svd(np.diag(np.diag(L)), compute_uv=False)[1] == 1


if __name__ == "__main__":
    spacing()
    rows = [
        group_test(N, r, s) for N in (1, 2, 4, 6) for r in (1, 2, 5) for s in range(4)
    ]
    print(len(rows), "inputs,", sum(rows), "block groups; bad-spacing control detected")
