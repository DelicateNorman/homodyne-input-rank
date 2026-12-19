# 14. Paying for the polynomial

The factor $t^{2j}$ in the time integral corresponds to $(-1)^j c^{-2j}K^{(2j)}(s)$. By Cauchy's estimate on the disk of p. 13 its cost relative to the disk bound is at most
$$
            \frac{(2j)!}{(c\rho)^{2j}}\le 2^{2L}
                                   \quad(0\le j\le L).
$$
Using the sum of coefficients on p. 12, the normalization, the $2e^{-c}$ factor and the scaled Fourier convention gives
$$
 |(\mathcal F_c\phi)(s)|\le \frac{e^{-c V(s)+o(c)}}{1+|s|},
 \qquad V(s)=1-\sqrt{(1-s^2)_+}.                              \tag{15}
$$
The same bound for $|\phi(s)|$ follows directly from the sinh formula and the coefficient estimate. The $o(c)$ is uniform over the full real line. The singular edges at $\pm1$ are covered by the same estimate; the argument does not differentiate a singular asymptotic formula there.

For either pulse density $\nu=|\phi|^2$ or $|\mathcal F_c\phi|^2$,
$$
 \int_{|s|\ge1}\nu(s)\,ds\le e^{-2c+o(c)} .
$$
We also need a bound for **two independent draws** $s,t$ from the same density. Put $d=\sqrt3/2$. Then
$$
       \Pr\big(|s+t|\ge2d\big)\le e^{-2c+o(c)} .               \tag{16}
$$
Indeed one value outside $[-1,1]$ already costs one in $V$. Otherwise $V$ is convex on that interval, so $V(s)+V(t)\ge2V(d)=1$ on the indicated event. Integrate (15) squared in each variable; the rational weights are integrable. The same holds for $s-t$ by evenness.
