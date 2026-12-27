# From Watrous to parallel Hamming-weight queries

Imagine access to a row of unknown bits, through an oracle that flips a response bit at a chosen address. One can prepare several address registers jointly, use all their oracle ports once and make one joint readout. The aim is the integer number of ones, not the entire row. The project asks whether this smaller output can retain the additive saving available to sequential quantum counting.

**Educational anchor.** John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018. The section numbers refer to the author's [January 2018 prepublication manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf). The [author's book page](https://cs.uwaterloo.ca/~watrous/TQI/) confirms the April 2018 publication and supplies individual chapters for personal use. The manuscript is linked, not reproduced.

Watrous develops operator algebra, state ensembles, measurements, state discrimination and permutation symmetry. These are the load-bearing information-theoretic tools of the proof. The book does not itself teach query complexity or establish the project's angular-momentum estimates. We supply the bit-oracle and Fourier connections here, develop the qubit-spin reduction and arcsine estimates in the [converse](../science/converse.md), and credit the inherited interrogation algorithm and sequential counting result to their original papers. The [30-milestone map](MILESTONES.md) identifies the project-specific understanding targets.

## Targeted reading from one anchor

Read the indicated parts as mathematical tools, not as a prerequisite assignment to finish the textbook.

| Project use | Anchor section and manuscript pages | What to carry into the proof |
|---|---|---|
| Vectors, basis states, tensor products and operators (M02–M06, M10–M11) | [Sections 1.1.1–1.1.2, pp. 1–24](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | A query preparation is a vector or density operator on compound registers; joint operators act linearly; orthogonal projectors isolate spectral branches. |
| Spectral decomposition and positivity (M07, M10, M16, M18–M19) | [Section 1.1.3, pp. 24–34](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | Spectral projectors and the trace bound on a positive operator's largest eigenvalue. |
| Convexity and probability (M01, M07, M12, M14, M21–M27) | [Sections 1.2.1–1.2.2, pp. 35–53](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | Averaging a strategy, expectations, probability distributions and the distinction between an average score and a guarantee on every input. The binomial asymptotics and arcsine limit are supplied in the project. |
| Registers, ensembles, purification and partial trace (M03, M07, M13, M27) | [Sections 2.1.1–2.1.3 and 2.2.1–2.2.2, pp. 58–91](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Purify the probe and absorb known final channels into the readout. For lost ports, expand the partial trace in the address and response eigenbasis. |
| POVMs and discrimination (M08, M15–M19, M28–M30) | [Sections 2.3.1–2.3.2, pp. 100–113](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) and [Section 3.1.2, pp. 132–138](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | The effects form one positive operator-valued measure; the project uses unnormalized states that already include each output label's prior. |
| Exact finite optimization (M29) | [Section 1.2.3, pp. 53–56](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | Linear objectives over positive matrices with linear constraints. The project derives a joint probe-and-decoder program for each finite query budget. |
| Permutations and invariant operators (M09, M11, M14–M16) | [Sections 7.1.1–7.1.2, pp. 391–407](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) | Permutations act on tensor coordinates, and invariant operators commute with that action. The particular spin decomposition and multiplicity formulas are derived for the project's qubit mask space. |

## Notation translation

Watrous writes vectors and adjoints as columns and conjugate transposes; the project uses Dirac notation wherever phases are helpful.

| Anchor notation | Project notation | Role |
|---|---|---|
| A compound register with space $`\mathcal X\otimes\mathcal Y`$ | $`q`$ address–response pairs and a reference | The physical oracle inputs and any ancillary storage before their simultaneous calls. |
| $`u, u^*, uu^*`$ | $`\lvert\psi\rangle,\langle\psi\rvert,\lvert\psi\rangle\langle\psi\rvert`$ | Pure state, its adjoint, and its density operator. |
| Ensemble $`\eta(a)`$ | $`\tau_k`$ | The positive semidefinite state of the post-query system weighted by the probability of integer answer $`k`$. |
| Measurement effects $`\mu(a)`$ | $`E_k`$ or $`E_m`$ | The operator that assigns a count label; $`m=n/2-k`$ labels the same outcome in spin notation. |
| Permutation operator $`W_\pi`$ | Permutation of the $`n`$ mask coordinates | Relabeling addresses preserves the answer and the uniform input distribution. |
| Identity $`1_\mathcal X`$ | $`I`$ on the indicated space | Measurement normalization and inactive action. |

## Worked example: one query to two bits

Let the input be $`x=(x_1,x_2)`$. For each address $`i`$, the standard bit oracle maps

```math
O_x\lvert i,b\rangle=\lvert i,b\oplus x_i\rangle.
```

Prepare the response in the eigenbasis of the bit flip. Conjugating the response register with Hadamards gives a representation $`\lvert i,a\rangle\mapsto(-1)^{a x_i}\lvert i,a\rangle`$. If $`a=0`$, that port is inactive; it still counts as a query.

Use a separate two-bit *incidence* register $`\lvert s\rangle`$ whose basis label is a subset of addresses. Prepare

```math
\lvert\xi\rangle=
\frac{\lvert 00\rangle+\lvert 10\rangle+\lvert 01\rangle}{\sqrt 3}.
```

Coherently associate the empty subset with a valid inactive port, $`10`$ with active address 1, and $`01`$ with active address 2. Invoke the sole oracle port once and uncompute the address and response. The incidence register is now

```math
\lvert\psi_x\rangle=
\frac{\lvert 00\rangle+(-1)^{x_1}\lvert10\rangle+
(-1)^{x_2}\lvert01\rangle}{\sqrt 3}.
```

No input bit was measured and no second oracle call was used. Apply two Hadamards to the incidence register and measure the resulting two-bit output $`y`$. Its amplitude is

```math
\langle y\rvert H^{\otimes2}\lvert\psi_x\rangle
=\frac{1+(-1)^{x_1+y_1}+(-1)^{x_2+y_2}}{2\sqrt3}.
```

The reported count is $`k=|y|`$. At $`y=x`$ the probability is $`3/4`$, and at each other $`y`$ it is $`1/12`$. When the unknown input has weight one, the other weight-one string also reports the correct count. The count success is then $`5/6`$. For weights zero and two, it remains $`3/4`$, so uniform-input average count success is $`19/24`$. These are the probabilities of this particular readout, not assertions of optimality.

The upper-bound strategy is the same construction on the mask ball of all subsets of size at most $`q`$. In the project the inverse task is to bound *every* permitted probe and joint count readout, not just this strategy.

## From a phase pattern to a count ensemble

For an arbitrary one-layer $`q`$-port preparation, each common oracle-eigenbasis branch carries a parity sign belonging to a subset $`S`$ of odd-multiplicity active addresses. Distinct subsets define orthogonal branches. Their squared prepared norms give probabilities $`p_S`$, and a fixed isometry identifies each occupied branch with one mask vector. This is why the abstract mask-space reduction neither assumes product probes nor discards an advantage from an ancilla.

Write $`D=\mathrm{diag}(\sqrt{p_S})`$ on the mask register and let $`\Pi_k`$ project onto computational strings of weight $`k`$. The uniform input ensemble for count $`k`$ is

```math
\tau_k=D H^{\otimes n}\Pi_k H^{\otimes n} D,
\qquad \sum_k\mathrm{Tr}(\tau_k)=1.
```

The normalization is important: the prior probability of each count is already inside $`\tau_k`$. An arbitrary measurement of the type discussed in Watrous Section 3.1.2 has count success

```math
P_{\mathrm{av}}=\sum_k\mathrm{Tr}(E_k\tau_k),
\qquad E_k\geq0,\quad\sum_k E_k=I.
```

For the uniform prior, symmetrizing the original procedure over address permutations does not change this score. A coherent record of that choice preserves the preparation's mask norm reduction. Hence one may take $`p_S=p_{|S|}`$, constant *per mask* on a fixed shell, not necessarily uniform across different shell weights.

## Why spin enters a query problem

On the incidence register, let $`J_z=\sum_i Z_i/2`$ and $`J_x=\sum_i X_i/2`$. A computational mask of weight $`t`$ has magnetic coordinate $`z=n/2-t`$. Applying all Hadamards exchanges the two operators: the weight label $`k`$ of the input becomes a projector onto the $`J_x`$ coordinate $`m=n/2-k`$. Now the search for a count decoder is an ensemble-discrimination problem involving two spin bases.

The two-bit mask register already shows the difference between a weight shell and a total-spin sector. The three triplet vectors occur in spin $`j=1`$:

```math
\lvert00\rangle,\quad
\frac{\lvert01\rangle+\lvert10\rangle}{\sqrt2},\quad
\lvert11\rangle.
```

The singlet $`(\lvert01\rangle-\lvert10\rangle)/\sqrt2`$ has spin $`j=0`$. Both the middle triplet and singlet belong to the computational weight-one shell. Restricting a permutation-invariant **operator** does not mean using only permutation-invariant **vectors**. Each allowed shell can occupy many spin sectors. The project proof uses their full multiplicities.

In spin $`j`$ the state labeled by $`m`$ in the $`x`$ basis contributes the vector $`D_j\lvert j,m_x\rangle`$. If $`q=n/2+g`$, masks allowed by the query budget satisfy $`z\geq-g`$. The available magnetic subspace is described by the projector $`P_j=\mathbf1_{J_z\geq-g}`$. The spin-dependent quantity

```math
\lambda_m=\lVert P_j\lvert j,m_x\rangle\rVert^2
```

is the fraction of that basis state lying in the allowed subspace. It is not itself the optimal count success. It bounds a contribution to an arbitrary positive measurement effect.

Spin rotation gives equal probabilities for $`z`$ and $`-z`$. The allowed fraction is therefore one half plus one half of the probability in the central band $`|z|\leq g`$. In large spins this band has little mass away from the extreme $`x`$-basis labels if $`g/j\to0`$. The project controls those extreme labels separately instead of incorrectly applying the same bound to all labels. The full proof combines the two estimates, then uses a binomial multiplicity calculation to exclude a strategy that concentrates its probability on unusually small spins.

## What remains after two ports disappear?

Keep the bit oracle and set $`q=\lfloor 3n/5\rfloor`$. Immediately after the layer, two ports lose both their address and response registers. The receiver learns their positions. By the partial trace in Watrous §2.1.3, erasing these registers gives a sum over their possible basis labels. Two protected checksums let the receiver recover those labels from the survivors while preserving superpositions within each branch.

Why can a lost address still carry information? Take a typical mask with about $`n/2`$ members. Use one active (minus) port per member and fill about $`n/10`$ more ports with pairs of active calls outside the mask. Each pair contributes phase $`+1`$. Shuffle the ports coherently. A lost active label could come from either group, with odds approaching five to one in favor of membership. The two possibilities can still interfere. In the limit, each of two distinct lost active addresses contributes a mask qubit of the form

```math
\frac{\lvert 0\rangle+(-1)^b\sqrt{5}\,\lvert 1\rangle}{\sqrt{6}},
```

where $`b`$ is the input bit there. The square root converts probability odds to amplitudes. A Walsh measurement on the other mask qubits recovers the other $`n-2`$ bits with probability tending to one.

Watrous §3.1.2 now gives two different discrimination problems. Guessing both bits uses four labels. Guessing their sum uses three because $`01`$ and $`10`$ share an answer. If the true pair is $`01`$ and both guesses are wrong, the reported pair $`10`$ still gives the right sum. For fair bits, separate Walsh guesses recover both bits with probability about $`0.76157`$ and their sum with probability about $`0.76967`$. A joint sum measurement does better still. Its fair-input optimum is about $`0.77114`$, yet that measurement scores only about $`0.72031`$ on equal bits. The receiver uses the fraction of ones among the recovered bits to adjust the measurement, then adds the guessed sum to their count. Every trial contributes, including those with a wrong first readout.

The [two-port loss proof](../science/two-port-loss.md) shows why this adjustment reaches the fair optimum even in the worst case asymptotically. It also derives a bound linear in the four mask probabilities, so the same discrimination certificate applies across branches of arbitrary probes.

## Why randomize the order?

Apply the partial trace from Watrous Chapter 2 to a superposition of query words. Two words retain their cross term precisely when they have the same ordered string in the erased slots. Recovering that string from the survivors is useful. Revealing additional features of the word can destroy interference.

Consider two triples with canonical representatives AAB and ACD. In the first triple, erasing the first letter gives A on two of the three rotations. For ACD, A appears first with probability one third. The code must preserve both probabilities conditional on the respective representative. It need not make different representatives equally likely given A.

Here is a miniature calculation of the hiding step. Over the three-element field, take a random trit $`r`$ in uniform superposition and use $`P(X)=r+hX`$ with one check $`h`$. Each evaluation is uniform for every check. Any two evaluations at distinct points recover the check. If the constant term were fixed to zero, the evaluation at one would expose the check. A lost first letter of a triple with three different letters could then reveal it. For two losses the [construction](../science/port-order.md#writing-inside-a-permutation) uses two uniform coefficients and a larger field.

**Exercise.** Erase the first letter of AAB and condition on A in the environment. What state should the inverse preparation clear? The compatible shifts are AAB and ABA, so it must clear their normalized equal superposition after reinserting A. Measuring which shift occurred would leave an extra record. The same logic explains why two losses in a single triple require recovering its orientation from the other groups.

## Counting without the lost addresses

Take five input bits, four calls and one lost position. Imagine drawing four labels in order from five real addresses and two idle labels without replacement. The two idle labels both mean the same physical plus state at address one. Use the square roots of the resulting word probabilities as amplitudes. The two ways to supply a single idle contribute to the probability of that physical word. No label recording which idle was used survives into the query.

A partial trace as in Watrous §2.1.3 gives branches indexed by the erased letter. With probability $`2/7`$ the missing letter is idle. The three remaining positions sample half of the six labels left. If a real letter disappears instead, the six labels comprise four real and two idle labels. There are $`\binom63=20`$ equally likely unordered triples. A specified surviving pair of real addresses then has two possible idle partners, giving that pair a mask probability of $`2/20`$. A specified real singleton needs both idles, giving it probability $`1/20`$.

In either branch the orderings of a given mask are in the same uniform superposition. Map this superposition to the mask itself. A lost real address has a zero in every surviving mask, so its Hadamard readout is a fair coin. This explains why the decoder can work without learning which branch occurred. When an input has more ones than zeros, random replacements pull the measured weight down. The [bias correction](../science/loss-law.md#a-probe-with-no-protected-memory) rescales the displacement from half the input length.

The [few-survivor converse](../science/loss-law.md#a-converse-for-few-survivors) uses Watrous §§1.1.3 and 3.1.2 in a different way. To bound worst-case success, give equal prior to central **counts** and average uniformly inside each count. A Fourier coefficient isolates each such ensemble from independent bits of a suitable bias. Its complex integrand need not be a state, so use the trace norm to bound its contribution to the measurement. The tensor factorization uses the ordinary transpose to preserve complex phases. The conjugate transpose is needed when taking norms. This distinction is tested in the [verification guide](../verification/README.md#many-lost-query-ports).

## The depth separation and what the anchor does not provide

For an intact layer the theorem proves a one-batch success ceiling approaching one half when the overhead beyond half the input size is sub-square-root. The matching order of the required positive overhead follows by using [van Dam's oracle interrogation](https://arxiv.org/abs/quant-ph/9805006), which guesses the **entire** input and therefore also its weight. His construction supplies the probability of recovering the entire string given by the fraction of masks in the query ball. This is a lower bound on the achievable count success, whereas a lower bound on the number of queries for full-string recovery would not automatically apply to the count task. In fact, the [count-readout analysis](../science/count-readout-advantage.md) demonstrates a strict advantage over optimal full-string recovery under the uniform prior in the positive square-root window. The [mixed strategy](../science/count-readout-advantage.md#a-strictly-improved-worst-input-coefficient) also improves worst-input success: same-layer samples select a readout for a biased-mask probe on near-extreme weights, and mixing this strategy with ordinary interrogation preserves a strict interior gain. Neither strategy determines the optimal count coefficient.

The comparison is with the sequential exact-valued, bounded-error counting result of [Deng et al., arXiv:2611.09809](https://arxiv.org/abs/2611.09809), not a comparison with zero-error counting or a different marking oracle. The sequential algorithm achieves an additive cube-root overhead at any fixed positive error. The new lower bound applies to arbitrary entangled preparation and readout with exactly one oracle layer and implies a square-root additive overhead for any fixed success threshold strictly above one half. No claim about the optimal intermediate number of rounds, native circuit runtime, or the exact coefficient in the one-layer critical window follows from the order separation.

For finite intact layers, [the joint semidefinite programs](../science/finite-optimization.md) apply the positive-operator framework of Watrous Sections 1.2.3 and 3.1.2: absorbing the diagonal amplitude matrix into each effect makes the objective and the completeness equations linear in positive variables. The reconstruction on the support of the amplitude matrix supplies the physical decoder; it proves exactness instead of merely offering a relaxed bound. The separate upper certificate can be evaluated without joint measurement optimization.

The [converse](../science/converse.md) and the [critical-window bounds](../science/critical-window.md) contain the research-level reasoning, including uniform spin moments and treatment of lattice/parity effects. The [parallel upper bound](../science/parallel-upper.md) describes the matching-order strategy. See the final milestones for the full resource comparison and the difference between a mathematical proof and finite numerical diagnostics.
