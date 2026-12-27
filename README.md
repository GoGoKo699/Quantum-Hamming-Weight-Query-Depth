# Quantum Hamming Weight Query Depth

**Can a single simultaneous layer of quantum oracle calls retain the additive query saving of sequential Hamming-weight recovery?** No, even with arbitrary entangled probes and collective measurements.

Both models use the ordinary bit oracle on an unknown $`n`$-bit string and return its integer Hamming weight with fixed bounded error. Every oracle port counts.

| Query schedule | Queries for fixed sufficiently small error |
|---|---|
| Unrestricted sequential calls | $`\frac n2+\Theta(n^{1/3})`$ ([Deng et al., 2026](https://arxiv.org/abs/2611.09809)) |
| Single simultaneous layer | $`\frac n2+\Theta(\sqrt n)`$ (this work) |

The separation is in the excess above half the input length.

## How many losses can counting tolerate?

Fix $`q=\lfloor\alpha n\rfloor`$ with $`1/2\lt\alpha\lt1`$. The number $`m`$ of lost ports is known before preparation. Their positions are disclosed after the calls. Write $`t=q-m`$ for the number of survivors.

| Task | Optimal success |
| --- | --- |
| Exact count, worst input and loss positions | $`\Theta\!\left(\sqrt{(t+1)/(n(m+1))}\right)`$ |
| Exact count, fair bits and uniform loss positions | $`\Theta((m+1)^{-1/2})`$ |
| Whole string, either criterion, $`m\ge1`$ | $`\exp(-\Theta(m))`$ |

The [loss law](science/loss-law.md) holds uniformly over all loss counts. It gives a quantum gain of order $`\sqrt{n/(m+1)}`$ over classical count success at the same budget. With $`\lfloor\sqrt n\rfloor`$ losses, count success falls as $`n^{-1/4}`$ while string success falls exponentially in $`\sqrt n`$.

The orders require **no protected memory during the calls**. A coherent probe combines many idle labels into one physical response. Its decoder unpacks the survivors without identifying the lost addresses, then corrects for bias in the measured count.

**What survives two lost queries?** At $`\lfloor3n/5\rfloor`$ simultaneous calls the intact layer recovers the whole string with probability tending to one. If any two complete ports disappear before decoding and only their positions are disclosed, the best worst-case success tends to **0.771137464 for the weight** and **0.761566885 for the string**. The [two-loss proof](science/two-port-loss.md) uses the [protected checksums from Quantum Parallel Marked Set](https://github.com/GoGoKo699/Quantum-Parallel-Marked-Set/blob/4c802233ef82b979041dd122117d089b85c24605/science/two-flagged-erasures.md) to recover the missing address and response labels. The [finite optimization](https://github.com/GoGoKo699/Quantum-Parallel-Marked-Set/blob/062cdb31efd4659033553fbef98f85b9d559e3f9/science/weight-after-loss.md) shows that two field elements suffice at every budget with at least two ports.

### Can all the memory face the oracle?

**Yes for these two-loss limits.** The [port-order code](science/port-order.md) stores two checksums in the cyclic order of triples. It recovers the erased letters while preserving the amplitudes of all compatible masks. No protected register crosses the layer.

For 300 bits, [180 calls](science/port-order.md#the-300-bit-receiver) give more than **75.105%** success on every input after any two flagged losses. At the 75% target, classical point access in one round requires 465 calls. The quantum circuit still needs coherent preparation, routing and decoding. The advantage concerns oracle use.

## Main result for an intact layer

Write $`P_{\mathrm{av}}(n,q)`$ and $`P_{\mathrm{wc}}(n,q)`$ for optimal fair-string average and worst-input all-trial success. If $`q=\lceil n/2\rceil+t_n`$ where $`t_n\ge0`$ and $`t_n=o(\sqrt n)`$, then

```math
P_{\mathrm{wc}}(n,q)\longrightarrow\frac12,
\qquad P_{\mathrm{av}}(n,q)\longrightarrow\frac12.
```

A coherent superposition of low-weight Fourier masks cannot reliably distinguish the unknown count ensembles at this budget. In each collective-spin sector the query cap restricts one magnetic coordinate, whereas the count is encoded in the transverse coordinate. An arcsine limit, a support-projection bound and a typical-spin estimate prove the success limit uniformly over probes and measurements.

Every fixed success target $`p\in(1/2,1)`$ requires a positive square-root excess. At success $`2/3`$, the budget eventually exceeds $`\lfloor n/2+\sqrt n/32\rfloor`$. The exact optimal coefficient remains open.

## Run the one-layer protocol

1. Prepare a uniform coherent superposition of parity masks of weight at most $`q`$.
2. Reversibly list the selected addresses into $`q`$ bit-oracle ports, padding with responses in the trivial eigenstate of the bit flip. Every port is charged.
3. Invoke the ports simultaneously, undo the listing, apply Hadamards to the incidence register, and report the number of ones measured.

This explicit adaptation of [van Dam's interrogation procedure](https://arxiv.org/abs/quant-ph/9805006) guarantees worst-input success at least

```math
2^{-n}\sum_{s=0}^q\binom ns.
```

The [circuit resource account](science/parallel-upper.md) prepares the known mask distribution without a loading oracle. It uses $`O(n+q\log n)`$ qubits and $`O(n(q+1)\log n+n\log^2 n)`$ known gates with ideal rotations.

At every fixed positive square-root excess coefficient, a [count-specific mixed protocol](science/count-readout-advantage.md) strictly surpasses optimal whole-string recovery even in worst-input success. It combines ordinary interrogation with a biased-mask strategy and logarithmically many classical sampling calls in the same layer. The improvement does not remove the necessary square-root excess.

## Read the science

- [Model and question](science/model.md): oracle access and success conventions.
- [Converse](science/converse.md): Fourier masks, spin sectors and uniform impossibility proof.
- [Critical-window bounds](science/critical-window.md): quantitative asymptotic lower bounds.
- [One-layer construction](science/parallel-upper.md): explicit achievability and charged circuit.
- [Count-specific readout](science/count-readout-advantage.md): advantages over whole-string interrogation.
- [Finite optimization](science/finite-optimization.md): exact spin-block semidefinite formulations.
- [Many lost query ports](science/loss-law.md) gives the uniform bounds, a probe with no protected memory and a matched classical comparison.
- [Two lost query ports](science/two-port-loss.md) proves the sharp limits for count and whole-string recovery, including a measurement that uses the observed input bias.
- [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib).

## Learn the project

The educational anchor is John Watrous's *The Theory of Quantum Information* (Cambridge University Press, 2018). Use the [Watrous bridge](learning/WATROUS_BRIDGE.md) alongside the [30 milestones](learning/MILESTONES.md). The [LLM reading guide](llms.txt) maps common questions to authoritative proofs.

## Reproduce the finite checks

Follow the [verification guide](verification/README.md). The asymptotic converse is analytical; finite numerical checks do not prove the limiting theorem.

## Scope

The query count does not charge every known gate or establish an end-to-end runtime separation. The average uses fair strings, not a uniform prior on weight labels. The result does not settle the optimal coefficient, the necessary number of intermediate query layers, or the complexity of any particular symmetric Boolean function. Exact integer output with bounded error is not zero-error computation.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
