# 20. An oblique jump cannot have finite rank

For $\lambda>1$ the eigenspace of $P+Q$ is finite dimensional by compactness of $K$. Each member $e$ satisfies
$$
 e=\frac{Qe}{\lambda-{\bf1}_{[-m/\sqrt2,m/\sqrt2]}} .
$$
The numerator extends to an entire function by bounded Fourier support. Thus no nonzero $e$ is smooth: smooth matching at an endpoint would force the numerator to vanish to every order there. Also $e'$ is an $L^2$ function plus at most two point masses.

A finite input rank eigenvector as on p. 18 would have representations
$$
  \Psi(x,y)=\sum_l f_l(x)g_l(y)
          =\sum_i e_i((x-y)/\sqrt2)h_i((x+y)/\sqrt2)
$$
with both sums finite, $g_l$ and $f_l$ separately linearly independent, and the $e_i$ an orthonormal eigenbasis at $\lambda$. We show inductively that $\Psi$ belongs to $H^k(\mathbb R^2)$ for every integer $k\ge0$.

If true at $k$, projection gives $h_i\in H^k$. Contract against smooth compactly supported functions of $y$. The contractions belong to $H^{k+1}$ in $x$: absorbing fixed dilations into $e,h$, they are sums of
$$
                    \int e(x-y)h(x+y)\varphi(y)\,dy .
$$
Use $k$ derivatives at fixed $x-y$ on $h,\varphi$, then one at fixed $x+y$ on $e,\varphi$. The terms with two $L^2$ factors are in $L^2(dx)$ by Cauchy–Schwarz against the test factor and the linear substitution. A point mass from $e'$ yields a translate of a rescaled $h^{(j)}$ times a bounded function, also in $L^2$. The derivatives hold weakly by the same substitutions in distributions.

Density of the tests gives every $f_l\in H^{k+1}$, and likewise every $g_l$. Thus the induction closes. Projecting onto a suitable sum-mode vector gives a nonzero smooth $e$, impossible. This proves strict improvement. $\square$
