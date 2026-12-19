# 12. A compensated sinh window

Let $c=\pi m^2$ and take an integer $L=L(c)$ with $\sqrt c\le L=o(c)$. We need a pulse very close to a Gaussian without paying the Gaussian tail cost. Set
$$
 J(y)=1-y/2-\sqrt{1-y},\qquad
 P_L(y)=\sum_{j=0}^L a_j y^j,\quad
              e^{cJ(y)}=\sum_{j\ge0}a_j y^j\quad (|y|<1).
$$
Coefficients are nonnegative since $J$ has nonnegative coefficients starting at degree two. Use
$$
 f_c(t)=2e^{-c}\sinh(c\sqrt{1-t^2})P_L(t^2)
                         \,{\bf1}_{[-1,1]}(t).
$$
The unnormalized Gaussian $G_c(t)=e^{-ct^2/2}$ dominates $f_c\ge0$ pointwise. For $y=t^2<1$,
$$
 \frac{f_c(t)}{G_c(t)}=
     (1-e^{-2c\sqrt{1-y}})\,P_L(y)e^{-cJ(y)} .
$$
If $y\le L/c$, the omitted power series tail is at most $2^{-L}e^{cJ(2y)}\le e^{-L\log2+o(L)}$. Outside this core the squared Gaussian tail is at most $e^{-L/2}\int e^{-ct^2/2}\,dt$. Thus with $\phi=f_c/\|f_c\|_2$ and $G=G_c/\|G_c\|_2$,
$$
                \|\phi-G\|_2\le e^{-L/5}                      \tag{13}
$$
eventually, and $\|f_c\|_2\asymp c^{-1/4}$. Also $\sum_{j\le L}a_j\le e^{o(c)}$: evaluate at $y=\sqrt{L/c}$ and bound the sum by $y^{-L}e^{cJ(y)}$, using $L\log(c/L)=o(c)$. Here $G$ denotes a pulse, not Catalan's constant.
