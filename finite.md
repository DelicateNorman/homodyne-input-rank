# 18. Strict improvement at fixed threshold

Here $m>0$ is fixed. Return to physical output coordinates $a=(x-y)/\sqrt2$, $b=(x+y)/\sqrt2$. Let $P$ project onto $[-m/\sqrt2,m/\sqrt2]$ in $a$, and $Q$ onto the same interval in its Fourier variable. In output coordinates put
$$
              H=(P+Q)\otimes 1,\qquad
              \lambda_r=2-D_r(m).
$$
Thus $\lambda_r$ is the supremal expectation of $H$ with rank constrained in **input** coordinates. We use the unitary coordinate change implicitly.

We have $\lambda_r>1$: use identical smooth inputs supported in a common sufficiently short interval, with nonzero integrals. They give position success one and momentum success positive. Suppose $\lambda_{r+1}=\lambda_r=\lambda$, and take normalized rank-at-most-$r$ inputs $\Psi_j$ with expectations tending to $\lambda$.

For every normalized input product vector $h$, the form $\lambda-H$ is nonnegative on $\operatorname{span}\{\Psi_j,h\}$, by the rank cap $r+1$. Consequently
$$
 |\langle h,(\lambda-H)\Psi_j\rangle|^2
       \le\lambda\,(\lambda-\langle\Psi_j,H\Psi_j\rangle)
                  \longrightarrow0 .                          \tag{19}
$$
The estimate is uniform in $h$. The same reasoning holds after any common position translation and common modulation of the two inputs, which act only on the sum mode and preserve input rank.

It follows that any weak limit after such recentring must solve $H\Psi=\lambda\Psi$, by density of the span of products. It has input rank at most $r$: all $(r+1)$-rowed minors in fixed product bases vanish, and every entry converges. We next ensure a **nonzero** weak limit, without assuming an optimizer.
