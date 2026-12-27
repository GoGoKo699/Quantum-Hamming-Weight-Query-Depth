# Related work and scope of the comparison

The main theorem in this repository concerns **bounded-error recovery of the entire integer Hamming weight**, not zero-error computation or the value of one preselected symmetric Boolean function. The constraint is one simultaneous batch of standard bit-oracle queries; arbitrary input-independent joint processing is otherwise allowed. The two main comparisons below concern exactly the additive query cost above $`n/2`$.

## Whole-string interrogation

W. van Dam, [Quantum Oracle Interrogation: Getting All Information for Almost Half the Price](https://arxiv.org/abs/quant-ph/9805006v3), FOCS 1998, pp. 362–367, [DOI: 10.1109/SFCS.1998.743486](https://doi.org/10.1109/SFCS.1998.743486).

The algorithm in Sections 3.1–3.3 prepares a uniform ball of computational basis masks, applies each selected input phase, and reads the complete oracle string with a Hadamard transform. Its probability of correct whole-string output is the binomial cumulative probability $`2^{-n}\sum_{s=0}^q\binom ns`$. Obtaining the weight of that output gives an upper bound for the counting task. The [parallel implementation](../science/parallel-upper.md) explicitly packs the selected addresses into a single batch of ordinary bit-oracle ports, including idle ports at full query cost. The upper-bound algorithm and its leading square-root overhead are inherited, not the new result of this project.

E. Farhi, J. Goldstone, S. Gutmann, and M. Sipser, [How many functions can be distinguished with k quantum queries?](https://arxiv.org/abs/quant-ph/9901012v2), Physical Review A 60, 4331 (1999), [DOI: 10.1103/PhysRevA.60.4331](https://doi.org/10.1103/PhysRevA.60.4331).

Their dimension bound supplies a converse for whole-string oracle interrogation. For exact-weight output, there are only $`n+1`$ labels, and many distinct strings share a label; the whole-string dimension converse does not imply the necessary lower bound for this task. The new converse instead uses distinguishability of the ensembles conditional on the weight.

## Unrestricted query order for Hamming weight

Y. Deng, Z. Hao, H. Lin, Q. Liu, V. Mirrokni, J. Shao, and D. P. Woodruff, [Beyond the n/2 Threshold: Quantum Query Complexity for Computing Hamming Weight and Symmetric Functions](https://arxiv.org/abs/2611.09809v1), preprint, 6 November 2026.

Theorem 1.1 (also Theorem 4.1) guarantees, for any fixed $`0\lt\varepsilon\lt1/2`$ and all inputs, exact-valued Hamming-weight output with success at least $`1-\varepsilon`$ using $`n/2+O_{\varepsilon}(n^{1/3})`$ unrestricted queries. Theorems 1.2 and 1.4 establish a matching cube-root additive lower bound at sufficiently small fixed error. This lower bound is not stated for every error in $`(0,1/2)`$.

The oracle access is matched exactly. Section 2.1 uses the phase-bit operation

```math
O_x^{\mathrm{phase\ bit}}|i,a\rangle=(-1)^{a x_i}|i,a\rangle,
```

and Section 3 defines the standard bit oracle $`O_x|i,a\rangle=|i,a\oplus x_i\rangle`$. They are conjugate by one Hadamard on the response register before and after the call:

```math
O_x^{\mathrm{phase\ bit}}=(I\otimes H)O_x(I\otimes H).
```

This conversion consumes one ordinary bit-oracle call, also when the response is in the idle sector. It does not rely on an externally supplied controlled use of an arbitrary phase-only black box.

The unrestricted construction estimates the input density, then uses quantum search or a coherent matching walk, followed by search on the remaining input (Sections 2.1 and 4). Its successive oracle uses are interspersed with known operations and measurement-conditioned stages. The paper does not give a one-batch implementation or a converse about one-batch integer-weight recovery.

The new theorem keeps this same exact-valued counting objective and bit-query model. It proves a square-root additive overhead for a single simultaneous layer even under uniform-input average success, so in particular for worst-case success. Thus the unrestricted cube-root upper and the one-layer square-root law separate the additive costs for every fixed target success strictly between $`1/2`$ and $`1`$. Where the cited unrestricted lower bound applies, both additive orders are sharp. This is a separation in oracle schedule restrictions, not a claim about wall-clock time, a sufficient number of intermediate layers, or a single fixed symmetric Boolean output.

## Other nonadaptive and symmetric-function work

A. Montanaro, [Nonadaptive quantum query complexity](https://arxiv.org/abs/1001.0018v2), Information Processing Letters 110, 1110–1113 (2010), [DOI: 10.1016/j.ipl.2010.09.009](https://doi.org/10.1016/j.ipl.2010.09.009).

The general bounded-error nonadaptive lower bound for total Boolean functions depending on all variables gives linear scaling. It does not determine the excess above $`n/2`$ for integer-weight recovery. The shared nonadaptive Fourier-mask representation is a foundation, not the claimed novelty here.

A. Montanaro, R. Jozsa, and G. Mitchison, [On exact quantum query complexity](https://arxiv.org/abs/1111.0475v2), Algorithmica 71, 775–796 (2015), [DOI: 10.1007/s00453-013-9826-8](https://doi.org/10.1007/s00453-013-9826-8).

Their characterization of nonadaptive exact query complexity for symmetric Boolean functions addresses zero-error computation of a Boolean label. That success regime and output are distinct from bounded-error recovery of the integer weight.

A. Cornelissen, N. S. Mande, M. Ozols, and R. de Wolf, [Exact quantum query complexity of computing Hamming weight modulo powers of two and three](https://arxiv.org/abs/2112.14682v1), preprint, 29 December 2021.

This concerns exact recovery of modular weight, using iterative algorithms and exact lower bounds. Neither modular weight nor a zero-error probability constraint matches the current task.

L. Blanchi, [The Critical Window for Nonadaptive Quantum Query Complexity](https://hexagonmath.org/pdf/2612.03078v1), preprint posted 16 December 2026.

This manuscript reports a square-root critical window for the **worst choice of total Boolean function**, using addressed parities for lower-bound witnesses and separate average and worst-case bias optimization. It also describes the ordinary bit-oracle idle sector and the reduction to Fourier masks. Its claim about the hardest Boolean functions does not establish the corresponding bound for the particular multi-output Hamming-weight task. Conversely, a converse for integer weight does not identify a particular symmetric Boolean function requiring the same overhead. The manuscript explicitly discloses that the mathematics had not received human review; the present proofs do not rely on its results.

## Related marked-set recovery

[Quantum-Parallel-Marked-Set](https://github.com/GoGoKo699/Quantum-Parallel-Marked-Set) (source inspected at [commit 795fbdf](https://github.com/GoGoKo699/Quantum-Parallel-Marked-Set/tree/795fbdfb598437e96a8c301150b376f0a0bc0a39)) studies a different symmetric oracle task. It is supplied the marked-set cardinality, uses a phase-only marked-set oracle, and seeks exact full-set output through a moment design and Schur-based decoder. The present task has unknown cardinality as the requested output, a standard bit oracle with idle eigenvalue, and bounded error over all binary strings. Both use permutation symmetry, but the hard ensemble, query mask freedom and decoding requirement differ; the earlier moment-design results do not imply today's converse.

### What transfers under two flagged losses?

The [two-loss marked-set proof](https://github.com/GoGoKo699/Quantum-Parallel-Marked-Set/blob/4c802233ef82b979041dd122117d089b85c24605/science/two-flagged-erasures.md) expands the trace by hidden addresses and recovers those addresses using two protected field sums. Its fixed-error singleton result permits success tending to one at three calls per five addresses. It assumes a single mark and asks for its position. The [unknown-weight theorem](../science/two-port-loss.md) uses the same conditioning with a larger alphabet of address and response labels. Here an arbitrary input string may have a positive density of ones. The recovered labels leave two uncertain input bits, and even the optimal count measurement has a constant error. The matching converse uses the transverse weight ensemble and accounts for arbitrary repetitions in the erased pair. This fixed-fraction result leaves the intact critical window open.

## Many erasures

The [general loss law](../science/loss-law.md) extends the marking and angular arguments of the [two-port analysis](../science/two-port-loss.md) to a growing number of unknown bits. Hoeffding, [Probability Inequalities for Sums of Bounded Random Variables](https://doi.org/10.1080/01621459.1963.10500830), §6, Theorem 4, supplies the comparison between sampling the port marks with and without replacement. The theorem here also requires a converse under a prior on weight labels when few ports survive. A fair input alone would give an overly generous guessing probability there.

The [known-cardinality erasure thresholds](https://github.com/GoGoKo699/Quantum-Parallel-Marked-Set/blob/f30d0967af27c20abcd1774a47f3b34ac36168e0/science/fixed-loss-threshold.md) concern certainty with a fixed number of marks and losses. The [two-loss finite program](https://github.com/GoGoKo699/Quantum-Parallel-Marked-Set/blob/f30d0967af27c20abcd1774a47f3b34ac36168e0/science/weight-after-loss.md) uses checksums to attain each optimum. Our coherent sampling construction reaches the asymptotic orders without storing protected checksums. It does not claim the same finite optimum.

A. Rosmanis, [Quantum Search with Noisy Oracle](https://arxiv.org/abs/2309.14944), studies finding a marked item with stochastic depolarization or dephasing, including a flag for the noise. Here the layer receives a prescribed number of complete erasures at positions hidden during preparation. The receiver scores an integer count or the entire string on every trial. Neither the noisy-search bound nor the intact interrogation algorithm gives these loss-dependent probabilities.

## Consequential remainder

The contribution beyond these foundations is the all-probe one-layer lower bound for this fixed integer-output task. It reduces the problem to collective-spin sectors and bounds their optimal readout using a central-band and tail estimate for spin eigenstates, plus a uniform multiplicity estimate. Together with the inherited full-string upper bound, this gives a sharp-order separation from unrestricted query schedules. The new count-specific readout and mixed protocol additionally improve on the optimal whole-string benchmark in the square-root window, even for worst-input success. The exact coefficient of the counting critical window and the tradeoff at intermediate numbers of oracle layers remain open.

### Using the order of the ports

The [single-mark search construction](https://github.com/GoGoKo699/Quantum-Parallel-Marked-Set/blob/43f8d9a8b2b87102b98a7d341db0b746bcf5ac07/science/unprotected-search.md) uses word order for one erasure. Its support has the deletion property of [Goyeneche and Życzkowski](https://arxiv.org/abs/1404.3586). The polynomial evaluation method comes from [Cleve, Gottesman and Lo](https://arxiv.org/abs/quant-ph/9901025), Eq. (5). In the [counting transfer](../science/port-order.md), the polynomial symbols occupy rotations of the actual queried letters. Their low coefficients hide the checks even when part of a symbol disappears. At fixed canonical word the erased labels retain their original joint law, and a controlled inverse restores the conditional state for all masks together. This gives a port-only implementation of a specified class of probes. The protected finite optimum for arbitrary probes need not follow.
