# 11. Excluding fixed rank

By (9) and p. 10 the diagonal term itself satisfies $\sup_D\|P\|\le e^{-\varepsilon c}$ for some fixed $\varepsilon>0$ and all large $c$. It is bounded on $K$ by $e^{o(c)}$, independently of the center of $U_c$. Propagate from $D$ back to zero. This makes $\|P(0)\|$ exponentially small, contradicting p. 8.

To summarize the quantifiers, the rank, approximation exponent in (5), continuation neighborhood and disk are fixed first. The real segment may depend on the rank and exponent but does not shrink with the sampling intervals. Then fix the grid, then the width of the sum-coordinate interval. Only its center is allowed to move with the state. In particular the proof does not require pointwise lower bounds throughout that interval.

This rules out (5) on any subsequence at the unrestricted rate. By Schmidt truncation the squared best rank-$r$ error is $\sum_{j>r}p_j$, proving assertion 2. Since $S\ge-\log p_1\ge1-p_1$, the entropy conclusion follows even if some entropies are infinite.

If the limsup at a fixed rank were $2\pi$, we could choose a sequence of thresholds and rank-constrained states with $T\le 2D_r(m)$ at that rate. The infima are positive by p. 5. Exact rank at most $r$ is a special case of (5), giving the required contradiction.

The argument still does not compare the best rank-two exponent with the best product exponent. In particular there is no claim of a gap uniform in the rank. Next we attain the unrestricted rate and show that the entropy conclusion cannot be improved to a prescribed subexponential lower bound.
