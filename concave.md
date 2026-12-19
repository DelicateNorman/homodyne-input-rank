# 10. A region of strict concavity

At $z_*=1+i/4$ the number $1-z_*^2=1/16-i/2$ has argument strictly between $-\pi/2$ and $-\pi/3$. Thus
$$
                   \operatorname{Re}I''(z_*)
                =\operatorname{Re}(1-z_*^2)^{-3/2}<0 .
$$
Choose a fixed closed disk $D$ of positive radius about $z_*$ inside $K$. Shrink the disk so that for all sufficiently small $d$ the real functions
$$
                        H(s)=\operatorname{Re}I(z+s),\quad z\in D
$$
satisfy $H''\le-\gamma<0$ and $|H'|\le C$ on $|s|\le2d$.

By the propagation rule from $[-a,a]$ to $D$, (10) and (12) now give
$$
          \sup_D \|M(z)\|\le
            \exp\big((-\theta\sigma_0/2+C_K k d^2)c+o(c)\big).
$$
Here $\theta>0$ is independent of $d$. Fix $d>0$ sufficiently small to make this exponentially small. Choose $k$ disjoint intervals $J_i'$ of positive length in $[-d,d]$, with minimum gap $\Delta>0$. Choose $w_0\in(0,d]$ so small that $k C w_0/2<\gamma\Delta^2/16$, and use (7) for that width.

For a nonidentity permutation, strict concavity gives
$$
 \begin{aligned}
 \sum_i H(t_{i\pi(i)})-\sum_i H(t_i)
 &\ge\frac{\gamma}{8}\sum_i(t_i-t_{\pi(i)})^2-\frac{k C w_0}{2}\\
 &\ge\frac{\gamma\Delta^2}{16}.
 \end{aligned}
$$
Indeed first use the midpoints of $t_i,t_{\pi(i)}$, then perturb by at most $w_0/2$. Hence every nondiagonal term is exponentially small on $D$ by (11).
