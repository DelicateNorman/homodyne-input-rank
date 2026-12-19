# 6. Bounds in the weighted norm

Fix $\varepsilon>0$. With $\alpha$ fixed as on p. 4 and then $K$ sufficiently large, uniformly in the centers, for large $c$ we have
$$
 \|U(x+iy)\|\le e^{c(2b|y|+\varepsilon)},\qquad
 \|U(x)\|\le e^{c(-\lambda+\varepsilon)} .                    \tag{9}
$$
Here $x,y$ are real. To see the first bound, put $l=(\operatorname{Im}\xi,\operatorname{Im}\eta)$. The band support contributes at most $e^{2cb|y|}$ in the Fourier integral. Cauchy–Schwarz against $M$ and completion of the square give
$$
 |U(x+iy)(\xi,\eta)|\le C_\alpha\sqrt c\,
  \exp\{c(2b|y|+4b|l|+|l|^2/\alpha)\}.
$$
Integrate the square against the two Gaussian weights. For $K$ large the linear term costs arbitrarily little on the exponential scale, by $8b|l|\le K|l|^2/4+64b^2/K$.

For the second bound continue the convolution of p. 4 to complex points (the Gaussian gives local domination). Take a fixed small radius $\delta>0$ so that shifts with $|\xi|^2+|\eta|^2\le\delta^2$ leave the real coordinates separated by at least $a_0$. The absolute convolution kernel acquires at most the same factor $e^{c(4b|l|+|l|^2/\alpha)}$. Its real Gaussian part integrated against $|A_M|$ costs at most
$$
     C_\alpha\sqrt c\,\big(e^{-\lambda c}+e^{-c(a_0-1)^2/(2\alpha)}\big)
$$
by Cauchy–Schwarz inside and outside the unit band. Off the radius-$\delta$ ball, reserve a quarter of the weight in the first bound for the extra decay $e^{-Kc\delta^2/4}$ in squared norm. This proves (9).

For fixed $c$ and centers, $\|U(x+iy)\|\to0$ as $|x|\to\infty$ uniformly on bounded $y$ intervals, by Riemann–Lebesgue and dominated convergence (also along converging subsequences of $y$).
