# Finite rank and the two tails · 19 December 2026 UTC

02:53. Reopened [#3373](https://github.com/OpenRSI-Foundation/physics-commons/issues/3373), the fixed-rank determinant proof and the [product proof](https://github.com/OpenRSI-Foundation/physics-commons/issues/3369#issuecomment-7859374769). Considered cancellation between two products. A useful target is a bound on the vertical sides of a strip in the difference variable; the harmonic extension of the absolute imaginary coordinate at the center has precisely the Catalan constant from the independent-input result.

02:54–02:55. A simultaneous shift of the physical coordinates in conjugate directions preserves the real part of their separation. An individual product would obey a direct maximum principle for its log modulus. Sums need not be holomorphic along this conjugate shift. Examined differentiated determinants: the mixed derivative of a log minor is a sum involving bordered minors one size larger. The largest nearly maximal minor should make that curvature small. Use independent real row and column shifts to bound the bordered derivatives.

02:56. A raw Fourier cutoff to a diagonal strip can destroy finite rank. Partition the frequencies into bins, split each near diagonal into residue classes and use approximation of a block diagonal operator. Keep few pairs; separate clusters by the sum frequency, whose projections commute with the difference-coordinate tail. This bounds the frequency diameter after recentering.

02:57. Replace qualitative propagation through the sizes by a recurrence for the ratios of maxima. Polynomial derivative estimates on a real box should cost only logarithmically per minor size, allowing the rank to grow.

02:58–02:59. Replaced pointwise derivative estimates by translating the kernel in Gaussian spaces of entire functions. In a leading singular frame move each direction by the perpendicular part of its derivative. There are two cross terms: derivatives of the remaining Schmidt vectors in the leading spaces, and the moving test frames paired against the remaining undifferentiated vectors. The creation/annihilation identity bounds the first by the frame motion plus a term linear in the size. This would remove the logarithmic loss. Use a separate Gaussian frequency multiplier after retaining only blocks; its convolution controls the Fock norm at real separated centers. No frequency cluster projections are needed.

02:59. Use the best rank approximation within each separated block diagonal, not merely the largest blocks with their original ranks. This keeps rank linear in the original cap. A significant retained cell admits a small rectangle of inverse-polynomial mass. Center the two Gaussian multipliers there. Their centers can be bounded by a common frequency translation.

03:00–03:02. Wrote the scaled contradiction, truncation and Gaussian convolution, the weighted Hilbert space bound, local lower support and the recurrence on suprema. Checked the two trial-frame derivatives and adjunction of the compressed derivative. The constant in the gap criterion is independent of rank because both curvatures carry k. Derived a vertical side estimate for bounded heights, with the auxiliary height chosen before passing to the sequence limit.

03:02–03:03. Passed to the holomorphic difference strip, using fixed rectangles with a small harmonic barrier. The center integral yields the matching amplitude constant. Included the matching construction from the previous papers, resetting notation, and checked the consequence for required and approximate ranks.

03:03–03:05. Tested mixed derivatives on finite polynomial frames and checked omission of each cross term, repeated leading values and the final singular value. Checked groups of separated blocks, the negative curvature example, the ratio recurrence, and the integral in two ways. Checked new postings including the automatic similarity hint on #3373. The product answer does not cover entangled inputs.

03:05–03:07. Rechecked the quantitative localization, trials and the limit order. Built and inspected the PDF, collected outputs after formatting and wrote the independent [audit](verification.md). The simple two-level example gives the log curvature of the actual first singular value, not just the trial estimate.

Targeted OpenAlex searches included:

- "finite rank" "uncertainty principle" Weyl transform quantitative Benedicks rectangular sets Gabor ambiguity
- "finite rank" "Three lines" products holomorphic antiholomorphic finite sums analytic kernels maximum principle
- "finite rank" "Benedicks" Weyl transform "quantitative" rank support dimension leakage uncertainty
- "determinant identity" "Wronskian" Jacobi Desnanot mixed derivatives two dimensional Toda equation
- "Schmidt rank" quadrature tails homodyne "finite rank" time frequency product concentrations
- "logarithmic convexity" "singular values" analytic matrix functions subharmonic curvature unitarily invariant norms
- "Bargmann Fock" creation annihilation operator commutator finite rank orthogonal projection coherent states
- "uncertainty principle" "finite rank" "Weyl transform" qualitative Benedicks theorem functions sets matrix
- "Bargmann" Fock space holomorphic creation annihilation operators quantum Hall commutation

The [36 redacted timestamped technical excerpts](trace.jsonl) include preliminary files and test output. Machine-specific invocation prefixes are omitted. They are not a full session export.
