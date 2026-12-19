# 20. The matching exponent

For $m\ge1$ put $N=\lfloor m^2\rfloor$, $d=\sqrt N$, and take the same real even pulse in both ports:
$$
       f_m(x)=\frac{g(x/d)}{\sqrt d\,\|g\|_2},\qquad
       \widehat f_m(d\,t)=\frac{\sqrt d}{\|g\|_2}F(t).
$$
Here $g$ is the clipped product on p. 17. The normalization costs at most a polynomial. From (20),
$$
 |f_m(d\,t)|+|\widehat f_m(d\,t)|\lesssim_*
                      \frac{e^{-NV(t)}}{1+t^2}.
$$

If $|d s-d t|\ge m$, then $|s|+|t|\ge1$. Thus $V(s)+V(t)\ge A$ by monotonicity, the reflection identity on p. 16 and constancy after the first maximum. For either density $\rho=|f_m|^2,|\widehat f_m|^2$,
$$
 \begin{aligned}
 \iint_{|x-y|\ge m}\rho(x)\rho(y)\,dx\,dy
       &\lesssim_* N e^{-2AN}
             \left(\int_{\mathbb R}\frac{du}{(1+u^2)^2}\right)^2 .
 \end{aligned}
$$
Indeed substitute $x=d s,y=d t$. As $2A=16G/\pi$ and $N=m^2+O(1)$, this gives
$$
       -\log D_1(m)\ge (16G/\pi)m^2-O(\log m).
$$
Since $D_{r(m)}(m)\le D_1(m)$, this and p. 14 prove (1). $\square$

The construction works for every real $m\ge1$; rounding $m$ before squaring instead would not by itself yield the stated logarithmic remainder.
