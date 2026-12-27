# Project understanding map: 30 milestones

This map organizes the scientific story of Hamming-weight query depth into exactly **30 milestones**. It is defined by the project's evidence and proof structure and is common to every reader, including an LLM. It does not depend on a particular learner's prior knowledge.

The allocation is **12 background/preliminaries milestones** and **18 narrative/innovation milestones**. The background must connect bit-oracle access, Fourier phase interference, quantum-state discrimination and spin symmetry into a complete operational problem. The narrative has more room because the mask and sector reductions, uniform transverse-spin asymptotics, measurement converse, quantitative window and count readout explain the query-depth separation. The final milestones reuse the masks and discrimination tools to ask what survives any number of erased ports at a fixed call fraction.

The single anchor is John Watrous's *The Theory of Quantum Information* (2018). The [Watrous bridge](WATROUS_BRIDGE.md) identifies its exact manuscript version and section map and supplies the query-specific connections. Canonical project pages remain authoritative for exact statements, proofs and resource restrictions.

## Route through the project

| Phase | Milestones | Connection established |
|---|---|---|
| Background/preliminaries | [M01](#m01-the-unknown-count)–[M06](#m06-the-walsh-basis) | Unknown bits, oracle rounds, parity masks and the Walsh transform |
| Background/preliminaries | [M07](#m07-positive-operators-and-ensembles)–[M12](#m12-the-complete-one-layer-problem) | Quantum ensembles, collective readout, permutation symmetry and spin variables assemble the full counting problem |
| Narrative/innovation | [M13](#m13-the-complete-mask-reduction)–[M17](#m17-sector-probabilities-and-conditional-ensembles) | The mask and spin reductions give an exact block discrimination model |
| Narrative/innovation | [M18](#m18-bounding-a-single-measurement-contribution)–[M23](#m23-balancing-the-per-effect-and-prior-bounds) | Measurement bounds, reflection symmetry and uniform spin moments constrain conditional success |
| Narrative/innovation | [M24](#m24-why-tiny-spin-sectors-cannot-dominate)–[M26](#m26-the-square-root-critical-window) | Multiplicity and critical-window estimates establish the converse |
| Narrative/innovation | [M27](#m27-the-parallel-upper-bound-algorithm)–[M30](#m30-the-complete-depth-separation) | Interrogation, count readout, proof checks and separate guarantees for intact and damaged layers |

## Phase I: background/preliminaries

### M01 The unknown count

**Central question.** What does exact-valued counting ask the algorithm to return?

**Understanding target.** Interpret the count as one integer from zero through n rather than a copy of the input, an approximate real number, or one Boolean property. Distinguish giving the right integer with bounded error from computing without error.

**Prerequisites.** None within this map.

**Conceptual connection.** Two distinct input strings may share a count. This smaller output creates the possibility of a query saving, and stops us importing whole-string lower bounds uncritically.

**Canonical sources.** [Model](../science/model.md); [Watrous §1.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf).

### M02 The bit oracle

**Central question.** What is supplied by one charged call?

**Understanding target.** Read the standard address–response unitary: for each address it conditionally flips the response bit, while leaving the address unchanged.

**Prerequisites.** [M01](#m01-the-unknown-count).

**Conceptual connection.** Classical access to a bit is embedded coherently in a unitary. A known gate acting on a register is not an additional unknown-input query.

**Canonical sources.** [Oracle model](../science/model.md#oracle-depth-and-charged-resource); [Watrous §§1.1.1–1.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf).

### M03 Parallel registers and sequential rounds

**Central question.** How may a simultaneous layer be prepared and read?

**Understanding target.** Describe a joint state of all address–response pairs and arbitrary references. Distinguish the count of oracle ports from the count of sequential layers; identify processing permitted before and after the batch.

**Prerequisites.** [M02](#m02-the-bit-oracle).

**Conceptual connection.** Allowing arbitrary entangled preparation does not allow the result of one oracle call to choose another port. The proof must still cover entanglement and joint readout.

**Canonical sources.** [One-layer resource](../science/model.md#oracle-depth-and-charged-resource); [Watrous §§2.1.1–2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M04 Phase kickback and idle ports

**Central question.** How does a bit flip become a binary phase without changing the query model?

**Understanding target.** Use a Hadamard basis change on the response bit to identify active and inactive eigenstates. Inactive ports have no input-dependent sign but are counted when invoked.

**Prerequisites.** [M02](#m02-the-bit-oracle), [M03](#m03-parallel-registers-and-sequential-rounds).

**Conceptual connection.** A phase-bit oracle here includes an idle sector, unlike a phase-only oracle that multiplies every address by its sign.

**Canonical sources.** [Oracle model](../science/model.md#oracle-depth-and-charged-resource); [Two-address example](WATROUS_BRIDGE.md#worked-example-one-query-to-two-bits).

### M05 Parity signs and Fourier masks

**Central question.** Why can repeated active addresses cancel?

**Understanding target.** Associate each branch of oracle eigenstates with the subset of addresses occurring an odd number of times. Its phase is the product of the sign at those addresses; its size is at most the number of charged ports.

**Prerequisites.** [M03](#m03-parallel-registers-and-sequential-rounds), [M04](#m04-phase-kickback-and-idle-ports).

**Conceptual connection.** The subset is an incidence vector, not a measured input string or an additional oracle. It records the input-dependence of one branch.

**Canonical sources.** [Fourier masks](../science/converse.md#1-fourier-masks); [Watrous §1.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf).

### M06 The Walsh basis

**Central question.** How do parity phases become information after a Hadamard transform?

**Understanding target.** Recognize that parity characters on the Boolean cube are orthogonal and identify the matrix entries of the tensor product of Hadamards. Understand why interference of these characters can distinguish strings.

**Prerequisites.** [M04](#m04-phase-kickback-and-idle-ports), [M05](#m05-parity-signs-and-fourier-masks).

**Conceptual connection.** A superposition of masks gives only the accessible frequency support. A final Fourier measurement can use that support to guess an input, rather than needing every address classically.

**Canonical sources.** [Two-address example](WATROUS_BRIDGE.md#worked-example-one-query-to-two-bits); [Upper-bound construction](../science/parallel-upper.md).

### M07 Positive operators and ensembles

**Central question.** How can labels and quantum states be represented together?

**Understanding target.** Represent a pure vector by its density operator; define an unnormalized positive ensemble element whose trace is its prior. Understand why the sum of the traces is one, and why purification preserves the allowed preparations. Trace out a register in a chosen basis and identify the resulting sum of unnormalized branch states.

**Prerequisites.** [M03](#m03-parallel-registers-and-sequential-rounds), [M06](#m06-the-walsh-basis).

**Conceptual connection.** The unknown input induces an ensemble of post-oracle states. Because the answer groups many inputs, the ensemble element for a count combines their weighted density operators.

**Canonical sources.** [Watrous §1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf); [Watrous §§2.1.2–2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf); [Count ensemble](WATROUS_BRIDGE.md#from-a-phase-pattern-to-a-count-ensemble).

### M08 Collective POVMs and discrimination

**Central question.** What does optimal count readout maximize?

**Understanding target.** Interpret positive measurement effects summing to identity and the Born-rule probability. For unnormalized ensemble members use the sum of effect–state traces as discrimination success, without inserting priors again.

**Prerequisites.** [M07](#m07-positive-operators-and-ensembles).

**Conceptual connection.** The allowed joint measurement is not restricted to computational basis readout. The converse has to control the optimum over the entire positive-operator measurement family.

**Canonical sources.** [Watrous §2.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf); [Watrous §3.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf); [Converse](../science/converse.md#3-measurement-inequality).

### M09 Coordinate permutations

**Central question.** What symmetries leave the count problem unchanged?

**Understanding target.** Describe permutations of address coordinates and their induced unitary on mask vectors. Understand the difference between a permutation-invariant state, an invariant operator and an invariant vector.

**Prerequisites.** [M05](#m05-parity-signs-and-fourier-masks), [M07](#m07-positive-operators-and-ensembles), [M08](#m08-collective-povms-and-discrimination).

**Conceptual connection.** The uniform-input task is permutation invariant. A symmetry reduction may average strategies, but must retain the same score and query budget rather than merely assume a symmetric probe.

**Canonical sources.** [Watrous §§7.1.1–7.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf); [Fourier-mask reduction](../science/converse.md#1-fourier-masks).

### M10 Two collective spin bases

**Central question.** How do mask weight and Fourier-transformed input weight become magnetic coordinates?

**Understanding target.** Interpret the eigenvalues of the collective Z- and X-spin components defined as half the sum of individual Pauli operators. A computational weight t corresponds to magnetic coordinate n/2−t, and all Hadamards exchange the components.

**Prerequisites.** [M06](#m06-the-walsh-basis), [M07](#m07-positive-operators-and-ensembles), [M09](#m09-coordinate-permutations).

**Conceptual connection.** The available query frequencies restrict one magnetic coordinate; the desired count is encoded in the other. The fact that the two observables do not commute makes their overlap relevant.

**Canonical sources.** [Spin sectors](../science/converse.md#2-spin-sectors); [Watrous §§1.1.2–1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf).

### M11 Spin sectors and multiplicities

**Central question.** Why is the magnetic coordinate not the total spin?

**Understanding target.** Distinguish total-spin label j, magnetic label z within a spin-j space, and the number of equivalent copies of that space. Use the two-spin triplet/singlet example to see why more than the fully symmetric sector must be retained.

**Prerequisites.** [M09](#m09-coordinate-permutations), [M10](#m10-two-collective-spin-bases).

**Conceptual connection.** A weight shell can intersect many total-spin sectors; the multiplicities follow by subtracting adjacent binomial shell dimensions. The identity factors in the sector decomposition matter for the proof's probability accounting.

**Canonical sources.** [Two-spin example](WATROUS_BRIDGE.md#why-spin-enters-a-query-problem); [Spin sectors](../science/converse.md#2-spin-sectors); [Watrous §7.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf).

### M12 The complete one-layer problem

**Central question.** Which guarantees and resources will the theorem compare?

**Understanding target.** Combine the query contract, mask phases, allowed preparations, count labels and measurement score. Distinguish uniform-input average success from worst-input success and identify the fixed-success regime above one half. In the loss variant, specify when two complete ports are erased and what their position flags reveal.

**Prerequisites.** [M01](#m01-the-unknown-count), [M03](#m03-parallel-registers-and-sequential-rounds), [M05](#m05-parity-signs-and-fourier-masks), [M08](#m08-collective-povms-and-discrimination), [M09](#m09-coordinate-permutations), [M10](#m10-two-collective-spin-bases), [M11](#m11-spin-sectors-and-multiplicities).

**Conceptual connection.** A uniform-input converse also bounds worst-input performance. A matching worst-input construction is stronger than an average-only construction. Together they can prove a sharp additive query order without establishing a circuit-time bound.

**Canonical sources.** [Two success conventions](../science/model.md#two-success-conventions); [Main consequence](../science/model.md#main-consequence) · [Two erased ports](../science/two-port-loss.md).

## Phase II: narrative/innovation

### M13 The complete mask reduction

**Central question.** How can every input-independent preparation be reduced without weakening its powers?

**Understanding target.** Purify a mixed input, expand it in the joint query-eigenbasis, collect all branches of the same parity mask and use orthogonal branch spaces to define a fixed isometry. Interpret the resulting per-mask norm probabilities.

**Prerequisites.** [M03](#m03-parallel-registers-and-sequential-rounds), [M04](#m04-phase-kickback-and-idle-ports), [M05](#m05-parity-signs-and-fourier-masks), [M07](#m07-positive-operators-and-ensembles), [M12](#m12-the-complete-one-layer-problem).

**Conceptual connection.** The reduction is an equivalence on the occupied span, even with arbitrary ancillas. Conversely, any allowed mask can be listed into the ports and padded by idle ones. After erasure, apply the reduction separately for each fixed pair of lost basis labels. Different ways to pad the same mask can change those branch probabilities.

**Canonical sources.** [Fourier masks](../science/converse.md#1-fourier-masks); [Watrous §2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) · [Masks after loss](../science/two-port-loss.md).

### M14 Symmetrizing the actual procedure

**Central question.** Why are equal per-mask norms within each weight shell sufficient for the average converse?

**Understanding target.** Average the preparation and decoder over known coordinate permutations, retaining the permutation coherently if needed. Check that the average score, port budget and allowed span remain unchanged.

**Prerequisites.** [M09](#m09-coordinate-permutations), [M12](#m12-the-complete-one-layer-problem), [M13](#m13-the-complete-mask-reduction).

**Conceptual connection.** The resulting probabilities are constant per mask on a shell, but distinct shells may have different total probability. No restricted ansatz for the input state has been imposed.

**Canonical sources.** [Fourier masks](../science/converse.md#1-fourier-masks); [Watrous §§7.1.1–7.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf).

### M15 The count ensemble identity

**Central question.** How do all strings with the same answer become one discrimination label?

**Understanding target.** Form the unnormalized conditional ensemble by summing post-query density operators over every string of the given weight, under the uniform-input prior. Use the Walsh matrix to express it as the diagonal mask-amplitude matrix on both sides of a rotated weight projector.

**Prerequisites.** [M06](#m06-the-walsh-basis), [M07](#m07-positive-operators-and-ensembles), [M08](#m08-collective-povms-and-discrimination), [M13](#m13-the-complete-mask-reduction), [M14](#m14-symmetrizing-the-actual-procedure).

**Conceptual connection.** This identity uses the exact integer output; a promise about the supplied weight or an objective of recovering the entire string would lead to a different discrimination problem.

**Canonical sources.** [Count ensemble](WATROUS_BRIDGE.md#from-a-phase-pattern-to-a-count-ensemble); [Spin sectors](../science/converse.md#2-spin-sectors); [Watrous §3.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf).

### M16 Spin-block discrimination

**Central question.** Why can the measurement be separated into spin sectors without a loss?

**Understanding target.** Treat the symmetrized amplitude matrix as a function of the collective Z-spin. Decompose the rotated weight projector and the amplitude matrix into spin spaces tensored with multiplicity identities.

**Prerequisites.** [M10](#m10-two-collective-spin-bases), [M11](#m11-spin-sectors-and-multiplicities), [M14](#m14-symmetrizing-the-actual-procedure), [M15](#m15-the-count-ensemble-identity).

**Conceptual connection.** Since the ensemble is block diagonal, cross-sector measurement blocks cannot affect the score. The identity factor permits an equivalent measurement on each spin space.

**Canonical sources.** [Spin sectors](../science/converse.md#2-spin-sectors); [Watrous §1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf).

### M17 Sector probabilities and conditional ensembles

**Central question.** How do we charge every spin sector exactly once?

**Understanding target.** Write the probability of a spin sector as its multiplicity times the squared-amplitude trace of its spin block. Normalize a nonzero sector's vectors so their squared norms sum to one; these norms are its conditional count priors.

**Prerequisites.** [M07](#m07-positive-operators-and-ensembles), [M11](#m11-spin-sectors-and-multiplicities), [M15](#m15-the-count-ensemble-identity), [M16](#m16-spin-block-discrimination).

**Conceptual connection.** An arbitrarily chosen mask weight profile produces an arbitrary mixture of sectors with constrained probabilities. A sector converse must be averaged over this mixture, not over sectors uniformly.

**Canonical sources.** [Spin sectors](../science/converse.md#2-spin-sectors); [Watrous §2.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M18 Bounding a single measurement contribution

**Central question.** How does the inaccessible mask subspace constrain joint readout?

**Understanding target.** Identify the allowed magnetic subspace in one spin block and its projection of an X-spin basis vector. Understand the two probability distributions obtained from traces of the effects and norms of the ensemble vectors, and the two bounds on per-label success.

**Prerequisites.** [M08](#m08-collective-povms-and-discrimination), [M10](#m10-two-collective-spin-bases), [M16](#m16-spin-block-discrimination), [M17](#m17-sector-probabilities-and-conditional-ensembles).

**Conceptual connection.** The positivity trace bound and the fact that every effect is bounded by identity give complementary limitations. A bound on the geometric projection factor alone would not control all labels.

**Canonical sources.** [Measurement inequality](../science/converse.md#3-measurement-inequality); [Watrous §1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf).

### M19 Reflection and the central strip

**Central question.** Why does the projection factor contain one half?

**Understanding target.** Use a rotation by π about the X axis to reverse the sign of the Z component while preserving the X eigenstate up to phase. Convert the probability above the allowed magnetic cutoff into half plus half of the symmetric central-band probability, respecting integer and half-integer grids.

**Prerequisites.** [M10](#m10-two-collective-spin-bases), [M18](#m18-bounding-a-single-measurement-contribution).

**Conceptual connection.** At a subcritical cutoff, the only excess over half comes from the probability in a narrow central strip. This is the point at which a query budget becomes a spin probability question.

**Canonical sources.** [Measurement inequality](../science/converse.md#3-measurement-inequality); [Converse](../science/converse.md).

### M20 Spin ladders and closed paths

**Central question.** How can spin matrix elements give a uniform moment estimate?

**Understanding target.** Expand an even power of the normalized transverse-spin component as paths of raises and lowers. Explain why only balanced paths return to the initial magnetic label, why odd moments vanish, and why fixed path lengths admit a uniform estimate even near the edge.

**Prerequisites.** [M10](#m10-two-collective-spin-bases), [M11](#m11-spin-sectors-and-multiplicities), [M19](#m19-reflection-and-the-central-strip).

**Conceptual connection.** Counting the balanced paths supplies the central binomial coefficient; their limiting amplitudes depend on the normalized starting label. It is essential that the estimate is uniform rather than pointwise at a fixed label.

**Canonical sources.** [Uniform transverse-spin limits](../science/converse.md#4-uniform-transverse-spin-limits).

### M21 The limiting arcsine law

**Central question.** What does the balanced-path moment formula mean probabilistically?

**Understanding target.** Recognize the limiting transverse-spin law as a cosine of a uniformly random angle scaled by the transverse radius. Connect bounded support and polynomial approximation to convergence against continuous tests; allow the radius to vanish at extreme spin labels.

**Prerequisites.** [M07](#m07-positive-operators-and-ensembles), [M19](#m19-reflection-and-the-central-strip), [M20](#m20-spin-ladders-and-closed-paths).

**Conceptual connection.** The central-band probability is small when its interval narrows around a point with no atom. The point-mass endpoint means that this inference is not uniform over all magnetic labels without a separate argument.

**Canonical sources.** [Uniform transverse-spin limits](../science/converse.md#4-uniform-transverse-spin-limits); [Watrous §1.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf).

### M22 Good labels and extreme-label mass

**Central question.** How can the exceptional spin directions be controlled?

**Understanding target.** Fix an inner range of normalized magnetic labels. Over this range, use the nonzero transverse radius to bound a shrinking central strip uniformly. Use the tail estimate in the conjugate basis and then average against the Z-diagonal amplitude profile to bound the conditional prior mass of extreme labels.

**Prerequisites.** [M17](#m17-sector-probabilities-and-conditional-ensembles), [M18](#m18-bounding-a-single-measurement-contribution), [M19](#m19-reflection-and-the-central-strip), [M21](#m21-the-limiting-arcsine-law).

**Conceptual connection.** A large projection factor near a boundary is allowed; the proof limits how much prior probability a permitted diagonal amplitude profile can assign there. This avoids treating every label as typical.

**Canonical sources.** [Uniform transverse-spin limits](../science/converse.md#4-uniform-transverse-spin-limits); [Conditional bound](../science/converse.md#5-conditional-success-for-large-spin).

### M23 Balancing the per-effect and prior bounds

**Central question.** How are good-label and exceptional-label contributions combined?

**Understanding target.** Split the discrimination score between the two sets of labels. Use effect-trace mass on the good set and both trace mass and ensemble prior on the bad set to derive the conditional two-parameter bound.

**Prerequisites.** [M17](#m17-sector-probabilities-and-conditional-ensembles), [M18](#m18-bounding-a-single-measurement-contribution), [M22](#m22-good-labels-and-extreme-label-mass).

**Conceptual connection.** Varying the bad-set trace mass cannot evade the prior constraint. In large spins with cutoff small relative to j, the good-label factor approaches one half; the exceptional prior mass can be made arbitrarily small afterward.

**Canonical sources.** [Conditional bound](../science/converse.md#5-conditional-success-for-large-spin).

### M24 Why tiny spin sectors cannot dominate

**Central question.** Can a clever mask profile put almost all its mass on small spins?

**Understanding target.** Compute the spin distribution inside a single computational weight shell from multiplicities. Telescope the binomial differences and bound the probability of total spin below a cutoff uniformly over all allowed shells.

**Prerequisites.** [M11](#m11-spin-sectors-and-multiplicities), [M14](#m14-symmetrizing-the-actual-procedure), [M17](#m17-sector-probabilities-and-conditional-ensembles), [M23](#m23-balancing-the-per-effect-and-prior-bounds).

**Conceptual connection.** The multiplicity bound is independent of the chosen shell weights. A scale much smaller than the square root of n has vanishing probability, preventing small-spin discrimination from bypassing the large-spin bound.

**Canonical sources.** [Small-spin bound](../science/converse.md#6-small-spin-cannot-carry-appreciable-probability).

### M25 The sub-square-root ceiling

**Central question.** How do the conditional measurement limit and the multiplicity bound give the full converse?

**Understanding target.** Choose an intermediate spin threshold larger than the query overhead but smaller than the square-root input scale. Bound below-threshold mass and use uniform large-spin success above it. Explain why the conclusion holds for arbitrary permitted preparations and measurements.

**Prerequisites.** [M12](#m12-the-complete-one-layer-problem), [M22](#m22-good-labels-and-extreme-label-mass), [M23](#m23-balancing-the-per-effect-and-prior-bounds), [M24](#m24-why-tiny-spin-sectors-cannot-dominate).

**Conceptual connection.** At the half-input query threshold with sub-square-root overhead, total average success cannot asymptotically exceed one half. Because worst-input success never exceeds average success, the same upper restriction applies there.

**Canonical sources.** [Converse](../science/converse.md); [Main consequence](../science/model.md#main-consequence).

### M26 The square-root critical window

**Central question.** How does an order-square-root overhead alter the lower-bound calculation?

**Understanding target.** Keep the central strip width proportional to the spin threshold instead of forcing it to vanish. Interpret the arcsine band probability and the binomial small-spin mass, and combine them with the extreme-label estimate to obtain a quantitative window bound.

**Prerequisites.** [M21](#m21-the-limiting-arcsine-law), [M22](#m22-good-labels-and-extreme-label-mass), [M23](#m23-balancing-the-per-effect-and-prior-bounds), [M24](#m24-why-tiny-spin-sectors-cannot-dominate), [M25](#m25-the-sub-square-root-ceiling).

**Conceptual connection.** Positive constants in the lower bound at a fixed success target demonstrate a genuine square-root overhead. They do not identify the optimal constant or exact critical-window success curve.

**Canonical sources.** [Critical-window bounds](../science/critical-window.md).

### M27 The parallel upper-bound algorithm

**Central question.** How can one simultaneous batch reach the matching additive order?

**Understanding target.** Prepare uniform amplitudes over the allowed mask ball, reversibly list each subset into the ports, use the simultaneous oracle, unlist, and apply all Hadamards. Compute the probability of guessing the complete string using the fraction of included masks. For two losses at $`q=\lfloor 3n/5\rfloor`$, explain why paired active calls preserve the phase and why a lost minus label at a distinct address can come from either a mask member or a padding pair. For a growing loss count, derive the probabilities of physical words when all virtual idles share a single plus letter. Explain why a single inverse ordering circuit works on every erased branch.

**Prerequisites.** [M05](#m05-parity-signs-and-fourier-masks), [M06](#m06-the-walsh-basis), [M12](#m12-the-complete-one-layer-problem), [M13](#m13-the-complete-mask-reduction), [M25](#m25-the-sub-square-root-ceiling), [M26](#m26-the-square-root-critical-window).

**Conceptual connection.** A binomial central-limit estimate puts whole-string success strictly above one half at order-square-root overhead, uniformly in the input. Reporting its weight never reduces success. The leading half-input term and additive order are distinct.

**Canonical sources.** [Parallel upper bound](../science/parallel-upper.md); [van Dam, oracle interrogation](https://arxiv.org/abs/quant-ph/9805006) · [Padding for two losses](../science/two-port-loss.md) · [Virtual idles](../science/loss-law.md#a-probe-with-no-protected-memory).

### M28 Why count-specific readout can do better

**Central question.** Can a smaller requested output improve average and worst-input success at fixed query count?

**Understanding target.** Track the displacement between the true input and the measured Walsh string. Conditional on an even number of differing positions, some displacements preserve the true count. Relate the resulting finite success formula to the critical-window count advantage. Understand why extreme inputs need separate treatment, and how logarithmically many sampling calls and a biased-mask probe in the same layer improve their readout.

**Prerequisites.** [M01](#m01-the-unknown-count), [M06](#m06-the-walsh-basis), [M08](#m08-collective-povms-and-discrimination), [M26](#m26-the-square-root-critical-window), [M27](#m27-the-parallel-upper-bound-algorithm).

**Conceptual connection.** Whole-string success is an inherited lower benchmark, not an upper bound on the count task. The uniform-mask decoder alone gives no gain on the all-zero or all-one input. Mixing it with a near-extreme strategy strictly improves even worst-input success at every fixed positive square-root excess coefficient. Both tasks still have the same square-root threshold. After two losses at the larger budget, the recovered bits also guide the joint measurement of the uncertain pair’s sum. Adjusting for their bias protects the guarantee on constant strings. In the general loss construction, rescale the measured displacement from half the input size and relate its variance to the number of erasures.

**Canonical sources.** [Count-readout advantage](../science/count-readout-advantage.md); [Worst-input mixture](../science/count-readout-advantage.md#mixture-and-consequence) · [Two-address example](WATROUS_BRIDGE.md#worked-example-one-query-to-two-bits) · [Joint readout after loss](../science/two-port-loss.md) · [Bias correction](WATROUS_BRIDGE.md#counting-without-the-lost-addresses).

### M29 Finite optimization and proof checks

**Central question.** What do finite certificates establish, and what remains analytical?

**Understanding target.** Explain how absorbing the amplitude matrix into each measurement effect makes the finite optimization a linear semidefinite program jointly over the per-mask probabilities and spin-sector decoder matrices. Distinguish these exact intact-layer programs from the simpler upper certificate and its numerical evaluation. Reconstruct the lost letters from four intact groups in the 180-port example. Prove that uniformity on the touched groups preserves conditional branch amplitudes. For two losses, explain how a dual bound linear in the four mask membership probabilities can be averaged over hidden branches.

**Prerequisites.** [M16](#m16-spin-block-discrimination), [M18](#m18-bounding-a-single-measurement-contribution), [M23](#m23-balancing-the-per-effect-and-prior-bounds), [M24](#m24-why-tiny-spin-sectors-cannot-dominate), [M26](#m26-the-square-root-critical-window), [M28](#m28-why-count-specific-readout-can-do-better).

**Conceptual connection.** The inverse on each occupied amplitude support reconstructs a physical POVM, including when some mask probabilities vanish. Uniform moments and multiplicities control the intact limit. The loss proof bounds masks far from half weight separately and retains interference when it combines them with the central masks. For many losses, mark one port per address of odd minus multiplicity and explain why the erased minus addresses force the surviving count ensemble away from the middle mask weights. Reconstruct the few-survivor Fourier coefficient and distinguish a transpose from an adjoint. Finite checks test these identities but cannot prove the limits.

**Canonical sources.** [Orientation exercise](WATROUS_BRIDGE.md#why-randomize-the-order) · [Port-order proof](../science/port-order.md) · [Finite optimization](../science/finite-optimization.md) · [Two-bit certificate and converse](../science/two-port-loss.md) · [Verification](../verification/README.md); [Watrous §1.2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf); [Watrous §3.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) · [Few survivors](../science/loss-law.md#a-converse-for-few-survivors).

### M30 The complete depth separation

**Central question.** How do depth and the number of lost ports affect the counting advantage?

**Understanding target.** Combine the exact-valued bounded-error model, all-measurement one-batch converse and matching-order construction. Distinguish strict count-specific coefficient improvements from the unresolved optimal coefficients. Compare the proven square-root excess with the sequential cube-root excess of Deng et al. and distinguish the error regimes for their matching sequential converse. Explain how the joint readout and its dual bound settle a different question at a fixed budget after two losses. Compare the count and string guarantees when the number of erasures grows. Derive the ratio to classical count success for worst-case and fair inputs and explain what changes when only one port survives.

**Prerequisites.** [M12](#m12-the-complete-one-layer-problem), [M25](#m25-the-sub-square-root-ceiling), [M26](#m26-the-square-root-critical-window), [M27](#m27-the-parallel-upper-bound-algorithm), [M28](#m28-why-count-specific-readout-can-do-better), [M29](#m29-finite-optimization-and-proof-checks).

**Conceptual connection.** The depth separation compares additive query costs for the full integer count with intact layers. A separate theorem fixes $`q=\lfloor 3n/5\rfloor`$ and erases two ports immediately after the calls. The construction and converse give the same limiting count success $`0.77113746\ldots`$ for a fair string and uniform erased pair as for the worst string and pair. With many losses, counting can retain a growing advantage over classical sampling even when both strategies are unlikely to succeed. The [300-bit comparison](../science/port-order.md#cost-and-comparison) counts 180 quantum versus 465 classical calls for 75% success. Explain how to eliminate protected storage and which resources remain. These results leave intermediate rounds, runtime and optimal critical-window constants open.

**Canonical sources.** [Model and exact claims](../science/model.md); [Converse](../science/converse.md); [Parallel upper bound](../science/parallel-upper.md) · [Two-port loss](../science/two-port-loss.md) · [Deng et al.](https://arxiv.org/abs/2611.09809) · [Classical comparison](../science/loss-law.md#comparison-at-the-same-call-budget).
