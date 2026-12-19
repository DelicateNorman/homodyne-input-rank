"""Direct differences of the moving determinant in polynomial Fock space."""

from mpmath import mp

mp.dps = 86


def basis(n, seed):
    A = mp.matrix(n, n)
    for j in range(n):
        for l in range(n):
            A[j, l] = (((j + 7) * (l + 2) + seed * l) % 13 - 6) + mp.j * (
                (3 * j + seed * l * l + 2) % 11 - 5
            )
    K = (A - A.H) / 9
    I = mp.eye(n)
    R = (I + K) * (I - K) ** -1
    assert mp.norm(R.H * R - I) < mp.mpf("1e-75")
    return R


def test(E, F, s, k, kappa):
    n = E.rows
    D = mp.matrix(n, n)
    for j in range(1, n):
        D[j - 1, j] = mp.sqrt(kappa * j)

    def T(t):
        # Translation, independently from binomial expansion of each normalized monomial.
        A = mp.matrix(n, n)
        for j in range(n):
            for l in range(j + 1):
                A[l, j] = (
                    mp.binomial(j, l)
                    * mp.sqrt(mp.factorial(l) / mp.factorial(j))
                    * (mp.sqrt(kappa) * t) ** (j - l)
                )
        return A

    P = E[:, :k]
    Q = F[:, :k]
    U = (mp.eye(n) - P * P.H) * D * P
    V = (mp.eye(n) - Q * Q.H) * D * Q
    X = mp.norm(U) ** 2
    Y = mp.norm(V) ** 2

    def value(t):
        M = T(t) * E * mp.diag(s) * F.T * T(mp.conj(t)).T
        R = P + t * U
        W = Q + mp.conj(t) * V
        a = abs(mp.det(R.H * M * W.conjugate()))
        b = abs(mp.det(R.H * R) * mp.det(W.H * W))
        return mp.log(a) - mp.log(b) / 2

    h = mp.mpf("1e-18")
    diff = (sum(value(z * h) for z in (1, -1, mp.j, -mp.j)) - 4 * value(0)) / (
        4 * h * h
    )
    A = P.H * D * E
    B = Q.H * D * F
    J = U.H * E
    H = V.H * F

    def tail(L, R):
        return mp.re(
            sum(s[l] / s[i] * L[i, l] * R[i, l] for l in range(k, n) for i in range(k))
        )

    C1 = tail(A, B)
    C2 = tail(J, H)
    predicted = (X + Y) / 2 + C1 + C2
    err = abs(diff - predicted) / (1 + abs(predicted))
    assert err < mp.mpf("1e-28")
    tau = s[k] / s[k - 1] if k < n else 0
    assert diff + mp.mpf("1e-24") >= (mp.mpf(".5") - tau) * (X + Y) - tau * k * kappa
    assert mp.norm(A[:, k:]) ** 2 <= X + k * kappa + mp.mpf("1e-70")
    return err, int(abs(C1) > 1e-8), int(abs(C2) > 1e-8), diff


if __name__ == "__main__":
    rows = []
    for n in (4, 6):
        for seed in [2, 7, 11]:
            E, F = basis(n, seed), basis(n, seed + 5)
            for k in range(1, n + 1):
                s = [mp.mpf(1)] * k + [mp.mpf(".37") / (j + 1) for j in range(n - k)]
                rows.append(test(E, F, s, k, mp.mpf("1.75")))
    print(
        len(rows),
        "mixed derivatives, worst normalized residual",
        mp.nstr(max(q[0] for q in rows), 6),
    )
    print(
        "detect omitted first and second cross terms",
        sum(q[1] for q in rows),
        sum(q[2] for q in rows),
    )
    assert min(sum(q[i] for q in rows) for i in [1, 2]) >= 20
    for tau in map(mp.mpf, [".1", ".5", ".9"]):
        for flip in [False, True]:
            E = mp.matrix([[0, 1], [1, 0]]) if flip else mp.eye(2)
            F = E * mp.diag([1, -1])
            d = test(E, F, [mp.mpf(1), tau], 1, mp.mpf(3))[-1]
            assert abs(d - 3 * (int(flip) - tau)) < mp.mpf("1e-28")
    print("six sign controls, including negative curvature and gap equality")
