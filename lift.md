# 7. The diagonal stays visible

Fix any $U_c$ as in (7). For every fixed real subinterval $J$ of positive length with closure in $(-1,1)$,
$$
       \int_J\!\int_{U_c} |b_c(t,u)|^2\,du\,dt\ \ge e^{-o(c)}.   \tag{8}
$$
Here $b_c(t,u)$ denotes the $L^2(du)$ vector from p. 5. Equation (8) means that the liminf of the logarithm divided by $c$ is nonnegative.

To see this, project $b_c$ onto $L^2(U_c)$, writing $P_c$ for this projection. If (8) failed, pass to a subsequence with the integral exponentially small. On any closed interval strictly inside $J$, $P_cb_c$ then has exponentially small **supremum**. Indeed its derivative is at most $e^{o(c)}$ by (4) and the Cauchy estimate. If the squared integral is at most $e^{-\eta c}$, average on a subinterval of length $e^{-\eta c/3}$ about each point and use the derivative bound to estimate the difference from that average. Both terms are exponentially small.

By (4) and the propagation rule, the supremum of $\|P_c b_c\|$ must then be exponentially small on $[-1/2,1/2]$. But $|e^{cI(t)}|\ge1$ there. This contradicts (7) and concentration of $B$ near zero.

**Analytic lifts used next.** For a bounded real interval $J$ the map
$$
          z\longmapsto [(t,u)\mapsto b_c(z+t,u)]
$$
is analytic in $L^2(J\times\mathbb R)$ wherever $z+\overline J\subset\Omega$, by uniform vector Taylor bounds on compacta. Here $\overline J$ denotes closure. This construction never needs pointwise evaluation in $u$. We use products of these maps on independent argument pairs, followed by invertible linear changes of variables and restriction.
