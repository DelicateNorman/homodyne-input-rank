# 19. Recentering by coherent packets

The one-mode operator $K=PQ+QP$ is compact: $P$ times the inverse Fourier transform restricted to the bounded frequency interval has square-integrable kernel. Since $H^2-H=K\otimes1$,
$$
       \liminf_j\langle\Psi_j,(K\otimes1)\Psi_j\rangle
                        \ge\lambda^2-\lambda>0 .
$$
Use normalized packets $g_z(x)=e^{2\pi i p x}g_0(x-q)$, $z=(q,p)\in\mathbb R^2$, $g_0(x)=2^{1/4}e^{-\pi x^2}$. They satisfy
$$
          \int|\langle g_z,h\rangle|^2\,dz=\|h\|^2
$$
by Plancherel in $p$ then integration in $q$. Thus their span is dense. Approximate $K$ in norm by a finite sum of outer products of such packets. Along a subsequence some fixed difference packet $g_\alpha$ gives a partial inner product of norm bounded below, or all the corresponding finitely many matrix elements would tend to zero.

Pair also with the sum packet $g_\beta$. Write $C_j(\beta)$ for that joint amplitude. The resolution above gives $\int |C_j|^2\,d\beta\ge\delta>0$. In input coordinates the joint packet is the product at $(\beta+\alpha)/\sqrt2$ and $(\beta-\alpha)/\sqrt2$ by the Gaussian formula. Hence
$$
              \int |C_j(\beta)|\,d\beta\le 2\sqrt r .
$$
Indeed apply Cauchy–Schwarz in $\beta$ to each Schmidt product; the two-dimensional dilation costs 2 and the Schmidt coefficients sum to at most $\sqrt r$.

There are therefore $\beta_j$ with $|C_j(\beta_j)|\ge\delta/(4\sqrt r)$. Undo the sum displacement, so the overlap with a fixed packet pair stays bounded below in modulus. A weakly convergent subsequence now has nonzero limit.
