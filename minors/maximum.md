# 11. From singular values to scalar estimates

We claim
$$
                       M_1\le \delta^{-(R-1)}.
$$
Indeed if it were larger, (12) would imply successively
$$
          \frac{M_k}{M_{k-1}}\ge\delta^{k-1} M_1>1
                     \qquad (1\le k\le R).
$$
Each step is available because its preceding product exceeds one. This contradicts $M_R\le1$. For $R=1$ the conclusion is immediate.

Evaluation of $U$ at $\xi=\eta=0$ pairs its two factors with unit constant functions. The modulus of this pairing is at most the **first** singular value. Consequently (restoring the letter $B$ for the smoothed kernel) we obtain at $|v-w|=a$, $|y|\le Y_0$
$$
 \begin{aligned}
 \tfrac1c\log|B(v+iy,w-iy)|
   &\le -\lambda+\varepsilon+(2b+\lambda/Y_0)|y|\\
   &\qquad +\beta |y|(Y_0-|y|)
                      +\tfrac{R-1}{c}\log(1/\delta).
 \end{aligned}                                                 \tag{13}
$$
The constants in the estimate are independent of the real centers. The rank cost is $o(1)$ for each fixed choice of parameters.

Here is the useful order of limits. For any fixed $H>0$ and tolerance $\nu>0$, take $\varepsilon<\nu/4$ in (9), then $Y_0>H$ large enough and $\beta>0$ small enough to bound the two extra terms involving them by $\nu/4$ each on $|y|\le H$. Finally take $c$ large. Uniformly on these segments the right side of (13) is at most
$$
                       -\lambda+2b|y|+\nu.
$$
The kernel itself was chosen on p. 4 independently of $K,Y_0,\beta,\varepsilon$.
