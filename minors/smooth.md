# 4. Localize in frequency

Subdivide the squares of (4) into squares of side at most $1/c$. There are $O_N(rc^2)$ such pieces, and $\|M\|_2\ge1/2$ eventually. One piece carries $L^2$ norm at least a fixed inverse power of $c$. Take its center $(p_0,q_0)$ and translate both frequency coordinates by the same amount so $p_0+q_0=0$. This modulates the physical kernel without changing its modulus, and $|p_0|,|q_0|\le b$.

For a small fixed $\alpha>0$ put
$$
 L_B(p,q)=M(p,q)e^{-\alpha c((p-p_0)^2+(q-q_0)^2)},\qquad
 B=\mathcal F^{-1} L_B,
$$
where $\mathcal F$ is the transform of p. 2. The Gaussian splits into two factors. Thus $R=\operatorname{rank}B\le C_N r$, and
$$
                     c^{-C}\le\|B\|_2\le2                      \tag{5}
$$
eventually, using the chosen piece. The rank and compact support on the frequency side give a finite sum of entire products in physical variables.

Let $A_M$ denote the inverse transform of the translated $M$. We have $\|{\bf1}_{|v-w|>1} A_M\|_2\le C_N' e^{-\lambda c}$. On real arguments $B$ is its convolution with
$$
         \frac{c}{\pi\alpha}
           e^{-c(v^2+w^2)/\alpha}e^{2ic(p_0 v+q_0 w)} .
$$
Write $a_0=(1+a)/2$. Under a translation of Euclidean length less than $(a_0-1)/\sqrt2$, points with $|v-w|\ge a_0$ remain outside the unit band. By the $L^1$ norm of the Gaussian tail and the triangle inequality,
$$
        \|{\bf1}_{|v-w|\ge a_0} B\|_2\le C e^{-\lambda c}        \tag{6}
$$
if $(a_0-1)^2/(2\alpha)>\lambda$.
