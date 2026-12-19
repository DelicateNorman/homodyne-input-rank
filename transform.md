# 13. Uniform Fourier control

First transform the bare sinh factor, writing
$$
 K(z)=\int_{-1}^1\sinh(c\sqrt{1-t^2})e^{-iczt}\,dt
    =\pi\,\frac{I_1(c\sqrt{1-z^2})}{\sqrt{1-z^2}} .           \tag{14}
$$
Here $I_1$ is a modified Bessel function. To check this, insert $\cosh(a\sqrt{1-t^2})/\sqrt{1-t^2}$ instead of the sinh. The integral is $\pi I_0(\sqrt{a^2-c^2z^2})$ by setting $t=\sin\theta$ and integrating over the whole circle with weight $1/2$. Indeed the circle average of $e^{a\cos\theta+b\sin\theta}$ is $I_0(\sqrt{a^2+b^2})$ by rotation for real $a,b$, then by power series for complex arguments. Differentiate in $a$ at $a=c$ with $cz$ held fixed. This gives (14) with removable values at $\pm1$.

For $s\in\mathbb R$ and $|z-s|\le\rho=L/c$, uniformly
$$
     |K(z)|\le \frac{\exp(c\sqrt{(1-s^2)_+}+o(c))}{1+|s|}.
$$
In fact $|I_1(w)|\le e^{|\operatorname{Re} w|}$ by differentiating the circle integral, and $|I_1(w)|\le |w|e^{|\operatorname{Re}w|}$ by integrating its derivative from zero. For $|s|\le2$ use the second bound and
$$
 |\operatorname{Re}\sqrt{1-z^2}|
          \le \sqrt{(1-s^2)_+}+O(\sqrt\rho).
$$
This follows by squaring the real part via $(|v|+\operatorname{Re}v)/2$ for $v=1-z^2$. For $|s|>2$ use the first bound: a local analytic square root has modulus comparable to $|s|$ and bounded derivative on that disk, so its real part is $O(\rho)$.
