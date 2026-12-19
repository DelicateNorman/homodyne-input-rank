# 12. A point with appreciable mass

It remains to relate these vertical estimates to the real size of the kernel. With $a_0$ from p. 4, partition the line into intervals $I_i$ of length $a_0$ and set
$$
        m_{ij}=\|{\bf1}_{I_i\times I_j} B\|_2 .
$$
Here $I_i$ denotes this new partition. By (5) and (6),
$$
        \sum_{|i-j|\le1}m_{ij}^2\ge \tfrac12 c^{-2C}.
$$
On the other hand $\sum_i m_{i,i+d}\le\sqrt R\|B\|_2$ for each fixed $d$. For a unit product this sum is at most one by Cauchy–Schwarz on the separate sequences of interval norms. Add over Schmidt terms and bound the sum of the coefficients by $\sqrt R\|B\|_2$.

Some cell therefore carries at least an inverse power of $c$ in norm. Its part outside $|v-w|\le a_0$ has exponentially small norm. Since its area is bounded, there are real $u$ and $t$ depending on $c$ with $|t|\le a_0$ and
$$
              |B(u+t/2,u-t/2)|\ge c^{-C'} .                   \tag{14}
$$
This localization handles possible escape along the direction of the sum, which is not measured.

Now take the holomorphic function
$$
                   f(z)=B(u+z/2,u-z/2).
$$
Cauchy–Schwarz in the inverse transform and the frequency band give $|f(x+iy)|\le C_\alpha\sqrt c\, e^{cb|y|}$ everywhere. By (13), for any fixed $H,\nu>0$, eventually
$$
         \tfrac1c\log|f(\pm a+iy)|\le-\lambda+b|y|+\nu
                               \qquad (|y|\le H).             \tag{15}
$$
The factor two on p. 11 disappears because the two imaginary displacements are $\pm y/2$.
