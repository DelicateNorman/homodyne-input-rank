# 21. The rank needed for a rate gain

For a fixed $\sigma$ in $(16G/\pi,2\pi)$ let $r_\sigma(m)$ be the smallest rank allowing some input with $T_m\le e^{-\sigma m^2}$, taking infinity if necessary. Then
$$
               0<\liminf_{m\to\infty}\frac{r_\sigma(m)}{m^2}
        \le \limsup_{m\to\infty}\frac{r_\sigma(m)}{m^2}
        \le\frac32 .                                          \tag{21}
$$
Indeed a zero liminf would supply the sequence excluded on pp. 2–14. The upper bound uses [the construction in the proposal](https://github.com/DelicateNorman/homodyne-input-rank/blob/f6ca4f6b627821e8fde9b18f0918dc2440c0d54c/proof.pdf), pp. 12–17. That family reaches rate $2\pi$ with rank at most $\tfrac32m^2+O(1)$. Thus the order of rank growth is sharp, although the best coefficient is unknown.

**Approximate ranks.** Suppose the unit vectors $\Psi_m$ meet the same target with $\sigma>16G/\pi$. For any $16G/\pi<\sigma'<\sigma$ there is an $\eta>0$ such that eventually their Schmidt probabilities in decreasing order satisfy
$$
                  \sum_{j>\lfloor\eta m^2\rfloor} p_j
                                       \ge e^{-\sigma' m^2}.
$$
Otherwise along a sequence the rank of a truncation with smaller squared error could be taken $o(m^2)$. After normalization its distance from $\Psi_m$ would be at most $2e^{-\sigma' m^2/2}$. The square root of $T_m$ is the norm of a linear map of norm at most $\sqrt2$. Hence the truncated states would have rate at least $\sigma'$, a contradiction.

These bounds do not require the probabilities of all the necessary components to be comparable. Small entropy alone cannot be used as a rank cap.
