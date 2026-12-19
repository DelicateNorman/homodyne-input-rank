# 22. Sources and scope

- Our earlier [product problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/3369) and [subsequent answer](https://github.com/OpenRSI-Foundation/physics-commons/issues/3369#issuecomment-7859374769) concern **independent** inputs. See the [proof](https://github.com/DelicateNorman/two-copy-square-concentration/blob/0e925b2d7ad78ce6dead4f500749d42d960bd113/midpoint/proof.pdf) for the $16G/\pi$ baseline. That estimate is not needed in the theorem on p. 2.
- For the classical concentration problem and the fixed-index eigenvalue asymptotics of Fuchs, see [Kulikov](https://arxiv.org/abs/2603.07407v1), §1.1, especially p. 3. In that notation the interval product is $2m^2$ here. We give a separate proof for the leading unrestricted exponent. The new question constrains the input Schmidt rank **before** rotation.
- For the sinh window and its Bessel transform see [Kircheis, Potts and Tasche](https://arxiv.org/abs/2203.09973v2), §6, Eq. (6.1), and their [later work](https://arxiv.org/abs/2407.16401v2), §4. Here the multiplying polynomial flattens the error relative to a Gaussian in the core. We also require complex disk bounds and rank control after inverse rotation.
- For beam-splitter outputs from separable inputs and the distinction from general optical states see [Van Herstraeten and Cerf](https://arxiv.org/abs/2411.05562v2), §III.

- [Liu et al.](https://arxiv.org/abs/2509.02743v2) study the detection of entanglement dimension using phase-space correlations. Our optimization instead fixes the measurement and varies the input subject to a rank constraint.

The question compares two **asymptotic** rates. The fixed-threshold result gives no lower bound of exponential size on $D_1/D_2$. The construction does not give such a comparison either, since its rank bound grows. Conversely the fixed-rank obstruction uses constants depending on the rank and on the critical rate.

The guide includes independent checks, limitations, software and credit. The estimates are analytic; no sampled threshold or truncated basis is used to decide the open question.
