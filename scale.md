# 3. A partial transform

Use scaled input coordinates $v=x/m,w=y/m$ and the isometric rescaling $A(v,w)=m\Psi(mv,mw)$. Put
$$
 t=v-w,\quad u=v+w,\quad
 F(t,u)=2^{-1/2}A((u+t)/2,(u-t)/2),\qquad c=\pi m^2.
$$
Thus $\|F\|_2=1$. Regard $F(t)$ as a vector in $\mathcal H=L^2(du)$. Define
$$
 (\mathcal F_cF)(s)=\sqrt{c/(2\pi)}\int_{\mathbb R}
                                 F(t)e^{-icst}\,dt .
$$
It is unitary in the Plancherel sense. Writing $T=T_m(\Psi)$ gives
$$
 T=\int_{|t|\ge1}\|F(t)\|^2\,dt+
   \int_{|s|\ge1}\|(\mathcal F_cF)(s)\|^2\,ds.                 \tag{1}
$$
Indeed with $p-q=ms$ and $p+q=mz$, the phase $2\pi(px+qy)$ is $c(st+zu)$. Fourier transformation in $u$ does not change the norm in the second term.

Let $B$ be the inverse transform after truncating $\mathcal F_cF$ to $[-1,1]$. It is entire with
$$
 \begin{aligned}
 \|B-F\|_{L^2(dt;\mathcal H)}&\le\sqrt T,\quad
 \|B\|_{L^2(|t|\ge1;\mathcal H)}\le 2\sqrt T,\\
 \|B(z)\|_{\mathcal H}&\le\sqrt{c/\pi}\ e^{c|\operatorname{Im} z|}.
 \end{aligned}                                                \tag{2}
$$
These follow by Plancherel, the triangle inequality and Cauchy–Schwarz. Only the truncated function is evaluated at complex points. The original wavefunction is specified up to null sets.
