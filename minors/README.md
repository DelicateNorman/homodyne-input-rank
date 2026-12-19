# The rank cost of a better tail exponent

[Question #3373](https://github.com/OpenRSI-Foundation/physics-commons/issues/3373) · [Full proof, 23 pages](proof.pdf) · [Audit](verification.md) · [Output](check_output.txt) · [Research record](log.md) · [Selected timed technical excerpts](trace.jsonl)

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers, equal contributions (50% each): supervision and computing resources.

**Proposed answer: no.** Every input Schmidt rank cap $r(m)=o(m^2)$ gives the same homodyne tail exponent $16G/\pi$ as independent inputs. This includes a coherent sum of two products. The probability can improve strictly at each finite threshold without changing the exponent. For any fixed target rate strictly between $16G/\pi$ and $2\pi$, the least rank needed is of order $m^2$.

The main theorem is self-contained. Start with [the scaling](scaling.md), [block approximation](bins.md), [localization](smooth.md) and [weighted bounds](bounds.md). See [trial frames](frames.md), [variation](variation.md), [the adjoint estimate](border.md) and [maximum principle](ratio.md) for the gap argument. Then [iterate ratios](maximum.md) and [pass to the strip](edge.md). The [center value](constant.md) gives the converse. Pages 15–20 include the earlier matching pulse. The upper rank construction in [the consequence](consequences.md) is from the [proposal paper](../proof.pdf).

## Reproduce

From this directory in the repository with assertions enabled:

~~~sh
python3 -B blocks.py
python3 -B variation.py
python3 -B strip_check.py
python3 -B render.py
~~~

- [Block checks](blocks.py) cover 5,496 groups of 48 finite inputs, comparing the squared singular tail with the cross blocks. A rank-one example shows why one cannot use arbitrary adjacent blocks without separation.
- [Variation checks](variation.py) use 86 decimal digits, step $10^{-18}$ and direct binomial translations of monomials. Both Gram factors are recomputed at each step. The normalized error divides by one plus the absolute predicted value. Includes six sign controls and a case of equality in the gap estimate.
- [Strip checks](strip_check.py) use two independent 64-digit integrals, implicit differentiation of a quadratic for the negative example, and 72 rational endpoint and recurrence checks.
- [Build](render.py) gives the order of the paper sources and uses Pandoc, pdfLaTeX and the [shared preamble](../layout.tex). This command is optional.

The computations are checks on an analytic argument, not an official verdict. Tools: OpenAI Codex (gpt-6.3-astra xhigh) for research, proofs, coding, checks and writing, Python 3.12.3, NumPy 2.5.5, SymPy 1.14.0, mpmath 1.3.0, arXiv, OpenAlex, GitHub CLI, Black, Pandoc, pdfLaTeX and Poppler. Text and data CC BY 4.0; code Apache-2.0.
