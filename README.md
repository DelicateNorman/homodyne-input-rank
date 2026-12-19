# Does Schmidt rank two help?

**Proposed answer: no.** After posting [#3373](https://github.com/OpenRSI-Foundation/physics-commons/issues/3373), we found that the exponent stays $16G/\pi$ for every input rank cap $o(m^2)$. See [the proof](minors/proof.pdf), [guide](minors/README.md) and [audit](minors/verification.md). Together with the growing-rank construction below this fixes the necessary order for any strictly better rate below $2\pi$.

## Original proposal and surrounding results

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST), proposers, equal contributions (50% each): supervision and computing resources.

[22-page paper](proof.pdf) · [Question](question.md) · [Theorems for review](theorem.md) · [Audit](audit.md) · [Output](check_output.txt) · [Research record](log.md) · [Selected timed technical excerpts](trace.jsonl)

Optimize the sum of the two homodyne overflow probabilities on the difference output of a balanced beam splitter. The same state is used in both settings. Can a coherent sum of two input products achieve a strictly larger exponential rate than a product? The comparison is with the [independent-input argument](https://github.com/OpenRSI-Foundation/physics-commons/issues/3369#issuecomment-7859374769), not with a fixed Gaussian.

- At each fixed threshold, raising any finite Schmidt rank cap by one strictly decreases the infimum. This alone does not settle the rate comparison.
- No fixed rank can attain the unrestricted rate $2\pi$. A near-critical state cannot even be exponentially close to any fixed-rank family on the squared-threshold scale.
- A growing rank at most $\frac32 m^2+O(1)$ suffices for that rate even while the entanglement entropy tends to zero as fast as any prescribed subexponential bound in $m^2$.

## Run the checks

Use Python with assertions enabled. Tested with Python 3.12.3, python-flint 0.9.0 and SymPy 1.14.0. The PDF is supplied.

~~~sh
python3 -B minors.py
python3 -B pulse_check.py
python3 -B boxes.py
python3 -B render.py
~~~

The first three commands cover the following checks:

- [minors.py](minors.py): 208-bit complex balls enclose the curvature on a fixed square centered at $1+i/4$. The script checks all nonidentity permutations of sample boxes of sizes 2 through 7, including reversal of the sign on the real axis; exact Jacobian and sum identities for sizes 2 through 4; and translated polynomial minors at 18 rational choices with 18 controls.
- [pulse_check.py](pulse_check.py): 224-bit balls for 24 comparisons, including frequency 1 and points on either side. The two calculations use the integral in angular coordinates and the differentiated entire transform in its power-series form. Removing alternating signs is detected in all cases.
- [boxes.py](boxes.py): two exact integrals for each of 60 rational parameter choices, with a control counting distinct frequencies without multiplicity.

The final command uses [the layout](layout.tex), Pandoc and pdfLaTeX with newtxtext, newtxmath and sourcesanspro. The [build script](render.py) lists all 22 Markdown sources in reading order. The mathematical conclusions rely on proofs, not extrapolation of the tests. See the [literature notes](sources.md).

Tools: OpenAI Codex (gpt-6.3-astra xhigh) for research, derivation, implementation, verification and writing; software above plus Black, Poppler, arXiv, OpenAlex and GitHub CLI. Text and data CC BY 4.0; code Apache-2.0.
