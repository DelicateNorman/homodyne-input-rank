# 9. Controlling the remaining columns

Let $\|\cdot\|_F$ denote the Frobenius norm. Bessel's inequality gives
$$
          \|J_1\|_F^2\le X,\qquad \|H_1\|_F^2\le Y.
$$
The differentiated columns are controlled in the opposite direction by the adjoint:
$$
 \begin{aligned}
 \|A_1\|_F^2
    &\le \sum_{i=1}^k \|(1-P)D^*e_i\|^2\\
    &=\sum_{i=1}^k(\|De_i\|^2+\kappa)-\|A_0^*\|_F^2\\
    &=X+k\kappa .
 \end{aligned}
$$
The first line uses only the subordinate vectors in the Schmidt expansion, which need not span the whole orthogonal complement. The second line is (7) and adjunction of the compression. Likewise $\|B_1\|_F^2\le Y+k\kappa$.

Each term from column $l>k$ and row $i\le k$ in the trace is weighted by $s_l/s_i\le\tau$. By Cauchy–Schwarz, its full absolute contribution in (11) is bounded by
$$
   \tau\big(\sqrt{(X+k\kappa)(Y+k\kappa)}+\sqrt{XY}\big)
                           \le\tau(X+Y+k\kappa).
$$
Thus
$$
       \bar\partial\partial h\ge
              (1/2-\tau)(X+Y)-\tau k\kappa.
$$
This proves (10), including when the remaining columns are empty. The estimate only needs a small ratio at the maximizing point, not a gap on an open strip. We do not assume that these products are themselves log-subharmonic.

The factor $k$ in the last term is important. The comparison function in the next step has curvature proportional to the same $k$, so the threshold on $\tau$ will be independent of the rank.
