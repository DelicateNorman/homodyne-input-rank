# 21. Independent checks

**Complex sign.** For the continuation argument the second derivative of $\operatorname{Re}I$ in a real direction is positive on $(-1,1)$ but negative near $1+i/4$. We enclosed it by balls on $|\operatorname{Re}z-1|,|\operatorname{Im}z-1/4|\le10^{-3}$, obtaining a strict upper bound of $-1$ there. A direct permutation test for sizes 2 through 7 confirms 5,906 positive cost margins on rational sample grids, and the reverse sign at the real center. The proof uses concavity on a neighborhood, not just these grids.

**The rank identity.** Changing all differences by the same $z$ means adding $z/2$ to every first coordinate and subtracting $z/2$ from every second. For real shifts, translated polynomial test kernels $(1+vw)^{k-2}$ give zero $k$-rowed determinants; raising the degree by one gives nonzero determinants. The tests check a local algebraic identity, not square integrability of those polynomials.

**Pulse transform.** An independent form of (14) is
$$
      K(z)=\frac{\pi c}{2}\,{}_0 F_1\big(;2;c^2(1-z^2)/4\big),
$$
from the series for $I_1$. It is entire across $z=\pm1$. We used its Taylor coefficients to evaluate all differentiated terms at 24 choices of degree and frequency. For comparison we integrated the compensated window directly after $t=\sin\theta$. The complex enclosures overlapped with differences below $10^{-22}$; removing the alternating derivative signs gave disjoint enclosures.

**Compression.** The cutoff in (17) is on a single input mode and the sum of two independently drawn scaled output coordinates is divided by two. Omitting this factor changes both the marginal rate estimate and the rank count. Rounding up in the cutoff on Fourier modes leaves at most one extra cosine in addition to the constant.
