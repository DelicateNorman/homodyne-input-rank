# 16. A rank bound by varying the box

Let $B_0=dm$ and $H={\bf1}_{|x|\le B_0}\Psi$. By (17), its partial Fourier transform in $x$ satisfies
$$
       \int_{|p|>B_0} g(p)\,dp\le e^{-2c+o(c)},\qquad
       g(p)=\|(\mathcal F_x H)(p,\cdot)\|_{L^2(dy)}^2 .
$$
This uses Plancherel and $\|H-\Psi\|_2\le e^{-c+o(c)}$. The vector transform is continuous by bounded support in $x$.

Put $A_+=B_0+1/m$, $N=\lceil2B_0 A_+\rceil$. For $A\in[B_0,A_+]$ project in $x$ on $[-A,A]$ onto the Fourier modes $|j|\le N$, extending by zero. The squared residual for $H$ is
$$
              \sum_{|j|>N}\frac{1}{2A}g(j/(2A)).
$$
The rank is at most $N+1$ since the coefficients at opposite indices coincide by evenness. All frequencies sampled in the residual have modulus greater than $B_0$.

Average uniformly over $A$. For positive $j$ the substitution $p=j/(2A)$ gives weight $m/(2p)$ in the integral. For fixed $p>B_0$ there are at most $2p/m+1$ participating integers, so the total weight is bounded by $1+m/(2B_0)$. Negative indices give the same conclusion on the other half-line. The average squared residual is thus at most $e^{-2c+o(c)}$.

Choose a length with at most this average. Taking account of the initial cutoff and renormalizing gives a unit vector $\Phi$ with
$$
       \|\Phi-\Psi\|_2\le e^{-c+o(c)},\qquad
       \operatorname{rank}\Phi\le N+1=\tfrac32m^2+O(1).
$$
Varying the box **after fixing the cutoff** is what permits this averaging.
