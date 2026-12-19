# Does Schmidt rank two help?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 18 December 2026

Feed a balanced beam splitter a normalized pure state $\Psi\in L^2(\mathbb R^2)$ of its two input modes. Set $[X_j,P_k]=i\delta_{jk}/(2\pi)$, with the Fourier transform $\widehat\Psi(p,q)=\iint\Psi(x,y)e^{-2\pi i(px+qy)}dx\,dy$ in the Plancherel sense. Use separate homodyne settings on fresh preparations to test the two quadratures of the **same** output mode, $(X_1-X_2)/\sqrt2$ and $(P_1-P_2)/\sqrt2$. At threshold $m/\sqrt2$ the sum of tail probabilities is
$$
 T_m(\Psi)=\iint_{|x-y|\ge m}|\Psi(x,y)|^2\,dx\,dy
       +\iint_{|p-q|\ge m}|\widehat\Psi(p,q)|^2\,dp\,dq .
$$
Let $D_r(m)$ be the infimum over states of input Schmidt rank at most $r$, i.e. sums of at most $r$ products $f_i(x)g_i(y)$ of $L^2$ functions. Use $D_\infty$ for no restriction. The real threshold $m>0$ can change the entire state. Use natural logarithms.

**Question.** With Catalan's constant $G=\sum_{j\ge0}(-1)^j/(2j+1)^2$, is
$$
        \limsup_{m\to\infty}\frac{-\log D_2(m)}{m^2}
                              >\frac{16G}{\pi}\,?
$$
Our [product-input argument](https://github.com/OpenRSI-Foundation/physics-commons/issues/3369#issuecomment-7859374769) gives the rate $16G/\pi$ for $r=1$. It allowed two different independent inputs. Two coherent terms are not a mixture of products.

Both tests use a difference: these output quadratures do **not** commute. The commuting EPR pair with a momentum sum is a different problem.
