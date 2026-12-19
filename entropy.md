# 17. Entropy at the unrestricted rate

The square root of $T_m$ is the norm of a map of operator norm at most $\sqrt2$ into a direct sum. Thus p. 16 gives
$$
            T_m(\Phi)\le e^{-2c+o(c)} .
$$
If desired, first approximate each factor in a Schmidt expansion of $\Phi$ by Schwartz functions to achieve total error at most $e^{-2c}$ after normalization. This does not increase the rank and the preceding norm and tail estimates still hold. The individual energy expectations can then be taken finite, without any uniform bound.

By (18) and p. 16, $\|\Phi-\Psi_G\|_2\le3e^{-L/5}$ eventually. For the largest Schmidt probability $p_1$ of $\Phi$ this implies
$$
                q=1-p_1\le9e^{-2L/5},
$$
by projection onto one product vector. Since the remaining probabilities occupy at most $N$ terms,
$$
             S\le -(1-q)\log(1-q)-q\log q+q\log N
                              \le e^{-L/4}
$$
for large $c$. Use $L\ge\sqrt c$, $N=O(c)$ and the convention $0\log0=0$. The entropy estimate uses the rank bound: norm proximity alone in an infinite-dimensional space does not give this conclusion.

For a prescribed $b(m)\to\infty$ with $b(m)=o(m^2)$ choose
$$
              L=\left\lceil\sqrt c+5b(m)\right\rceil .
$$
Then $L=o(c)$ as needed, and $S\le e^{-b(m)}$. This finishes the proof of assertion 3 and of the theorem. $\square$

There is no conflict with assertion 2. Along the constructed family the tail of Schmidt probabilities beyond each fixed rank tends to zero, but its negative logarithm is $o(m^2)$. Even extremely light Schmidt components can matter for probabilities this small.
