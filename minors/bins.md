# 3. A band approximation with controlled rank

A hard cutoff at $|p-q|=1$ may destroy finite rank. Instead partition the line into half-open intervals $I_i=[i/N,(i+1)/N)$ for $i\in\mathbb Z$. Treat $L$ as a Hilbert–Schmidt kernel with row variable $p$. Retain block diagonals $(i,i+d)$ with $|d|\le J=N+1$. All omitted blocks lie in $|p-q|>1$ up to endpoints, and the retained ones lie in $|p-q|\le b$.

Fix one $d$ and one residue class of $i$ modulo $2J+2$. Let $D$ be the direct sum of its blocks $I_i\times I_{i+d}$. Restrict $L$ to the union of these row intervals times the union of these column intervals. This restriction has rank at most $r$. Its difference from $D$ has norm at most $e^{-\lambda c}$: each cross block has index distance at least $2J+2-J>J$.

Therefore $D$ has a rank-at-most-$r$ approximation of this accuracy obtained by keeping its first $r$ singular terms. Choose these within individual blocks, possible because both row and column spaces are orthogonal between blocks. This is the elementary Schmidt truncation principle: any rank-$r$ approximation leaves at least the squared mass outside its range projection, which captures at most the sum of the first $r$ squared singular values.

Add the approximations over all $d$ and residue classes. The resulting kernel $M$ satisfies
$$
 \|L-M\|_2\le C_N e^{-\lambda c},\qquad
 \operatorname{rank}M\le C_N r,\qquad
 \operatorname{supp}M\subset\{|p-q|\le b\}.                    \tag{4}
$$
It is supported on at most $C_Nr$ squares of side $1/N$, hence has compact support for each $c$. No uniform bound on their locations is required. Keeping entire blocks instead of individual singular terms could cost an extra factor $r$.
