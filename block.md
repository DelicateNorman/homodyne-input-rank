# 6. Preventing escape in the sum coordinate

Suppose, towards contradiction, that there are kernels $A_0$ of a fixed rank at most $r$ with
$$
                  \|A-A_0\|_2\le e^{-\sigma c},\qquad\sigma>0. \tag{5}
$$
Let $F_0$ be obtained from $A_0$ as on p. 3. By (2),
$$
                   \|B-F_0\|_2\le e^{-\sigma_0 c}             \tag{6}
$$
eventually, for some $\sigma_0>0$ smaller than both $\sigma$ and 1. Thus $F_0$ also concentrates near $t=0$.

For every fixed width $w_0>0$ there is an interval $U_c$ of that width with
$$
                 \|{\bf1}_{u\in U_c} B(t,u)\|_{L^2(dt\,du)}
                              \ge \kappa_r>0                 \tag{7}
$$
for all sufficiently large $c$. Its center need not stay bounded.

Partition the input line into intervals $J_i$ of length $w_0/2$ and let $a_{ij}$ be the $L^2$ norm of $A_0$ on $J_i\times J_j$. For each integer $d$, a Schmidt expansion and Cauchy–Schwarz give
$$
       \sum_i a_{i,i+d}\le\sum_{l=1}^r s_l
                        \le\sqrt r\,\|A_0\|_2 ,
$$
where $s_l$ are its singular values. Indeed in a normalized product the two sequences of local norms have unit $\ell^2$ norms. The sum of $a_{ij}^2$ over $|i-j|\le1$ tends to one by concentration of $v-w$. Hence some such $a_{ij}$ stays bounded below uniformly, since the sum of those $a_{ij}$ is bounded. On this cell $u=v+w$ lies in a single interval of length $w_0$. Use (6) to conclude.
