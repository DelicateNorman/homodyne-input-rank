# 13. On the vertical strip

Consider $|x|\le a$ and
$$
 V(x,y)=\frac2\pi\int_0^\infty
       \left(1-\cos(sy)\frac{\cosh(sx)}{\cosh(sa)}\right)
                                                    \frac{ds}{s^2}.
$$
This is harmonic in the open strip by differentiation, and continuous on its closure by local dominated convergence. For $x=\pm a$ it is $|y|$, by the standard integral of $(1-\cos s)/s^2$. This follows also from Plancherel on a unit interval. Moreover $\big|V(x,y)-|y|\big|$ is uniformly bounded: the difference is bounded in modulus by
$$
                \frac2\pi\int_0^\infty
                        (1-\operatorname{sech}(sa))\frac{ds}{s^2}.
$$
On the real line $V(x,0)\le V(0,0)$ directly from the integrand.

Fix a small $\nu>0$. The function
$$
       h(x,y)=-\lambda+bV(x,y)+\nu+
                \nu\cos(\pi x/(4a))\cosh(\pi y/(4a))
$$
is harmonic. The cosine is bounded below by $1/\sqrt2$ throughout the strip. Choose $H$ sufficiently large depending only on the fixed constants and $\nu$. Then on the two horizontal ends $y=\pm H$, $h$ dominates $c^{-1}\log|f|$ for large $c$, by the global bound of p. 12. On the vertical sides the same holds by (15) with this fixed $H$.

The subharmonic maximum principle on the rectangle and (14) now give
$$
            -C'\frac{\log c}{c}
                  \le -\lambda+bV(0,0)+2\nu .
$$
First take $c\to\infty$ and then $\nu\downarrow0$. In particular no estimate with variable height growing with $c$ is required.
