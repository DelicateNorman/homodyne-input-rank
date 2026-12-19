# 8. Translate a full minor

Put $k=r+1$. Use independent pairs $(t_i,u_i)\in J_i'\times U_c$, $1\le i\le k$, with $J_i'\subset[-d,d]$. We will choose $d$ small, the intervals separated, and $|U_c|=w_0\le d$. Put
$$
 \begin{aligned}
 v_i&=(u_i+t_i)/2,\qquad w_i=(u_i-t_i)/2,\\
 t_{ij}&=v_i-w_j=(t_i+t_j+u_i-u_j)/2,\\
 u_{ij}&=v_i+w_j=(u_i+u_j+t_i-t_j)/2.
 \end{aligned}
$$
In particular $t_{ii}=t_i$, $u_{ii}=u_i$, and $|t_{ij}|\le 2d$.

Use the $L^2$ norm over this full box of $2k$ real variables. For each permutation $\pi$, the map
$$
           (t_i,u_i)_i\mapsto(t_{i\pi(i)},u_{i\pi(i)})_i
$$
has absolute determinant one: it just permutes the $w_i$ in input coordinates. Thus the norm of a product over these pairs is bounded by a product of separate norms over $[-2d,2d]\times\mathbb R$.

Consider the analytic functions in this Hilbert space
$$
 \begin{aligned}
 M(z)&=\exp\!\left(c\sum_i I(z+t_i)\right)
                      \det[B(z+t_{ij},u_{ij})]_{i,j=1}^k,\\
 P(z)&=\prod_i b_c(z+t_i,u_i).
 \end{aligned}                                                \tag{9}
$$
The determinant denotes a finite signed sum of the lifted products just described. $P$ is its normalized diagonal term. On compacta with room for all shifts, $\|P(z)\|\le e^{o(c)}$ by (4); independence and (8) give $\|P(0)\|\ge e^{-o(c)}$.
