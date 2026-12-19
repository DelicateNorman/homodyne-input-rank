# 10. A maximum principle with a rank cost

Fix $Y_0>0$ and $\beta>0$. On $0\le y\le Y_0$ set
$$
  \phi(y)=-\lambda+\varepsilon+
              (2b+\lambda/Y_0)y+\beta y(Y_0-y).
$$
For $k=1,\ldots,R$, with $M_0=1$, put
$$
             M_k=\sup_{x,y} L_k(x+iy)e^{-kc\phi(y)}.
$$
Both boundaries give at most one by (9), because each singular value is at most the Hilbert norm. A value $M_k>1$ is attained at an interior point by decay at horizontal infinity.

Let $\delta=\min(1/4,\beta/(4K))>0$. At any such maximizer we must have $s_{k+1}/s_k>\delta$. Otherwise apply (10). The lower support $h-kc\phi$ also has a local maximum there, whereas
$$
 \bar\partial\partial(h-kc\phi)
            \ge -\delta kKc+kc\beta/2>0 ,
$$
a contradiction. In particular $M_R\le1$, since the next singular value is zero.

For $k<R$ with $M_k>1$, evaluating both neighboring products at this same point gives
$$
         M_{k-1}M_{k+1}\ \ge\ \frac{s_{k+1}}{s_k}M_k^2
                              >\delta M_k^2.                 \tag{12}
$$
This is the step that controls accumulation of the losses. We take the supremum of each weighted product separately. There is no requirement that distinct sizes have a common maximizing point.

All arguments also apply to the lower strip by replacing $y$ by $-y$ in the weight. The conjugate shift in the second factor of $U$ is unchanged.
