# 14. The center of the strip

The probability density
$$
             w_a(t)=\frac1{2a}\operatorname{sech}\frac{\pi t}{2a}
$$
has characteristic function $\operatorname{sech}(as)$. Indeed, integration of $e^{i u z}/\cosh z$ on a rectangle of height $\pi$ and width tending to infinity gives
$$
 (1+e^{-\pi u})\int_{\mathbb R}\frac{e^{i u x}}{\cosh x}\,dx
                                   =2\pi e^{-\pi u/2}
$$
by the single pole at $i\pi/2$. Rescale with $u=2as/\pi$.

Therefore by Tonelli,
$$
 \begin{aligned}
 V(0,0)
 &=\int_{\mathbb R} |t| w_a(t)\,dt\\
 &=\frac{4a}{\pi^2}\int_0^\infty v\operatorname{sech}v\,dv
   =\frac{8aG}{\pi^2}.
 \end{aligned}
$$
The last equality uses $\operatorname{sech}v=2\sum_{j\ge0}(-1)^j e^{-(2j+1)v}$, absolutely summable after integrating with weight $v$.

Thus $\lambda\le 8abG/\pi^2$, contrary to (3). This excludes (2). If the limsup in (1) were larger than $16G/\pi$, take $\lambda$ strictly between $8G/\pi^2$ and that limsup divided by $2\pi$, and choose inputs satisfying (2) along a subsequence by the definition of the infimum. No optimizer needs to exist.

For completeness we give the matching product construction next. The reverse inequality uses our [earlier cosine pulse](https://github.com/DelicateNorman/chern-flatness-rate/blob/6586ae98a08d26022b16b94c369c04852578feeb/cosine/proof.pdf) and requires no entanglement. The new upper bound above is independent of the pulse and of the earlier positivity argument for product inputs.
