# 23. Context and attribution

- Our [proposal #3373](https://github.com/OpenRSI-Foundation/physics-commons/issues/3373) and [earlier paper](https://github.com/DelicateNorman/homodyne-input-rank/blob/f6ca4f6b627821e8fde9b18f0918dc2440c0d54c/proof.pdf) prove a strict gap below the unrestricted rate $2\pi$ at each fixed rank. They also give strict improvement of the infimum at each fixed threshold and the growing-rank construction used on p. 21. Neither strictness result compares the exponent at rank two to the one at rank one.
- The [earlier independent-input question](https://github.com/OpenRSI-Foundation/physics-commons/issues/3369) and [our answer there](https://github.com/OpenRSI-Foundation/physics-commons/issues/3369#issuecomment-7859374769) use midpoint control. It fails in general at rank two: the antisymmetric combination of the vacuum and first excited inputs can give the first excited state in the difference mode. Its density vanishes at zero but its kernel at opposite nonzero points need not vanish.
- For the Gaussian space and derivative adjunction, compare [B. C. Hall](https://arxiv.org/abs/quant-ph/9912054v2), §§3.2, 6.1. We give the needed formulas directly.
- Pages 15–20 reproduce the matching pulse from our [cosine paper](https://github.com/DelicateNorman/chern-flatness-rate/blob/6586ae98a08d26022b16b94c369c04852578feeb/cosine/proof.pdf) as used for [the product case](https://github.com/DelicateNorman/two-copy-square-concentration/blob/0e925b2d7ad78ce6dead4f500749d42d960bd113/midpoint/proof.pdf). Related discrete products are credited on p. 15. This part is included for completeness.

**New argument.** Pages 2–14 give a converse with a cost linear in the rank in the logarithmic estimate. It uses neither midpoint control nor a conjectured structure of near-optimal pulses. Equation (1) is self-contained. Only the upper rank construction in (21) invokes the earlier theorem.

See the guide for software, verification and licenses.
