# The rank cost of a better tail exponent

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 18 December 2026 / [Proposal #3373](https://github.com/OpenRSI-Foundation/physics-commons/issues/3373)

Feed a balanced beam splitter a unit input $\Psi\in L^2(\mathbb R^2)$. Write $\widehat\Psi$ for the two-variable Fourier transform with phase $-2\pi i(px+qy)$, in the Plancherel sense. The sum of the two homodyne overflow probabilities on the difference output, in separate runs at threshold $m/\sqrt2$, is
$$
 T_m(\Psi)=\iint_{|x-y|\ge m}|\Psi(x,y)|^2\,dx\,dy+
           \iint_{|p-q|\ge m}|\widehat\Psi(p,q)|^2\,dp\,dq .
$$
Both tests use differences. Let $D_r(m)$ be the infimum under **input** Schmidt rank at most $r$: a sum of at most $r$ products $f_j(x)g_j(y)$ of $L^2$ functions. The input can vary with the real threshold $m$.

**Theorem.** For every positive integer-valued $r(m)=o(m^2)$,
$$
     \lim_{m\to\infty}\frac{-\log D_{r(m)}(m)}{m^2}
            =\frac{16G}{\pi},\qquad G=\sum_{j=0}^\infty
                                 \frac{(-1)^j}{(2j+1)^2}.       \tag{1}
$$
Logarithms are natural. Thus the answer to the strict inequality in the question is **no**, even for growing subquadratic rank. This is compatible with strict improvement at each fixed threshold.

The new step is an estimate along opposite imaginary translations. The kernel is neither holomorphic nor antiholomorphic in the translation parameter. Instead, at a maximum of a product of singular values we show that a large gap to the next one is impossible.
