# 4. A bound on the slit plane

For $a\ge1$, set $\Omega_a=\mathbb C\setminus((-\infty,-a]\cup[a,\infty))$. On every compact $K\subset\Omega_a$,
$$
 \|B(z)\|\le C_{K,a}\sqrt T\,\exp\big(c\operatorname{Re}\sqrt{a^2-z^2}\big),
                  \qquad z\in K,                            \tag{3}
$$
with the square root positive at zero. The constant is independent of $c$ and of the input.

Map the strip $|\operatorname{Re}\zeta|<\pi/2$ onto $\Omega_a$ by $z=a\sin\zeta$. It is one-to-one with inverse the principal arcsine of $z/a$. Apply the Cauchy formula to
$$
     H(\zeta)=\frac{\cos\zeta}{(1+\cos\zeta)^2}
             e^{-ca\cos\zeta} B(a\sin\zeta).
$$
The exponential cancels the growth bound (2) since $|\operatorname{Im}\sin\zeta|\le\operatorname{Re}\cos\zeta$. The prefactor is $O(e^{-|\operatorname{Im}\zeta|})$ at the horizontal ends of the closed strip, so for fixed $c$ their integrals disappear.

On the two edges $\zeta=\pm\pi/2+iy$ the exponential has modulus one, $z=\pm a\cosh y$, and the squared prefactor is
$$
                   \sinh^2 y/\cosh^4 y\le|\sinh y|.
$$
Thus the sum of the two edge integrals of $\|H\|^2$ is at most $8T/a$ by (2), counting both signs of $y$. The Cauchy kernels on the edges have bounded $L^2$ norms uniformly on each interior compact set. This bounds $H$ there by a constant times $\sqrt T$. Divide out the prefactor and use $a\cos\zeta=\sqrt{a^2-z^2}$. The argument works after scalar pairing with any unit vector.
