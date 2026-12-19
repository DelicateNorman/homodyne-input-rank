# 5. The critical scale

Take $a>1$ in (3) and integrate on $[-1,1]$. Since $\|F\|_2=1$, (2) gives $1\le C_a\sqrt T e^{ca}$ for $c\ge1$. Sending $a\downarrow1$ after taking the rate gives an upper bound of $2$ per $c$.

Suppose from now through p. 11 that
$$
                   T\le e^{-2c+o(c)},\qquad c\to\infty .
$$
Write $\Omega=\Omega_1$, $I(z)=1-\sqrt{1-z^2}$, and $b_c(z)=e^{cI(z)}B(z)$. By (3) at $a=1$,
$$
            \sup_{z\in K}\|b_c(z)\|\le e^{o(c)}               \tag{4}
$$
on each compact $K\subset\Omega$. Also $\|{\bf1}_{|t|>\varepsilon} B\|_2\to0$ for every fixed $\varepsilon>0$. For the part between $\varepsilon$ and 1 take $a>1$ so close to 1 that $\sqrt{a^2-\varepsilon^2}<1$; outside use (2).

**Propagation rule.** Suppose analytic Hilbert-valued functions on a connected open set have bound $M$ on a fixed compact neighborhood of a chain joining a real segment of positive length to an interior target disk. If their norm on the segment is at most $m_0\le M$, the bound on the target is $M^{1-\theta}m_0^\theta$ for some $\theta>0$ depending only on the geometry.

Indeed apply the two-constants theorem on an upper half disk with diameter in the segment, taking the harmonic measure of the diameter on a smaller interior disk. Then use finitely many overlapping disks and Hadamard's three-circles theorem, enlarging from a smaller disk at each step. One can also start with a disk or cover a target compact by finitely many chains. Apply scalar bounds after pairing with unit vectors. All chains below stay in fixed compact subsets.
