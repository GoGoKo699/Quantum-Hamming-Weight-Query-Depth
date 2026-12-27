# Carrying the checksums in the query order

[Overview](../README.md) · [Two-loss experiment](two-port-loss.md) · [Finite checks](../verification/README.md#port-order)

For a 300-bit string, **180 simultaneous calls suffice for success above 75.105% with no protected memory**. The receiver must return the exact weight after any two whole ports disappear. It sees their positions. It has no record of their contents and cannot touch the outputs before the loss. Every input and every pair of lost positions has the guarantee.

The point is to change the order of the calls coherently. A cyclic shift of three query letters has no effect on their combined phase. It can carry a ternary digit. The difficult part is hiding the new order information from the lost ports themselves. Otherwise the environment would distinguish masks and spoil the readout.

## A transfer theorem

Use the [ordinary bit oracle](model.md) in its response eigenbasis. A letter is an address together with a plus or minus sign. For a word of $`q`$ letters, suppose the amplitudes are constant under permutations of the slots. No letter occurs more than twice. Let $`t\ge1`$ and put

```math
s=\lceil\log_3\max(2n,q)\rceil,\qquad q\ge 9st .
```

**Claim.** A probe on the ports alone can reproduce the output of this probe with a protected computational-basis copy of its word, after any fixed set of at most $`t`$ flagged erasures. Reproduction means an input-independent decoder produces the same density operator, including the probabilities and coherences of all branches. The oracle is used once per port. Fresh scratch is allowed before and after the layer.

This includes the [singles and doubles probe](two-port-loss.md#encoding-the-mask-in-the-query-ports). A protected copy can generate the older checksums and then be cleared using the known lost letters and survivors. At $`q=\lfloor 3n/5\rfloor`$ the size condition eventually holds for two losses. Thus **both** sharp limits, $`0.771137464`$ for the weight and $`0.761566885`$ for the whole string, hold with no protection. The previous converse already allows protected memory. The transfer makes no assertion for an arbitrary probe optimized by the finite semidefinite program.

## Writing inside a permutation

Partition the first $`9st`$ letters into $`3t`$ groups, each consisting of $`s`$ triples. Leave any remaining letters in place. Give the alphabet a fixed order. Rotate each designated triple to the lexicographically least of its three cyclic shifts. This produces a canonical word $`b`$. Record how far to rotate each triple to restore the original word. No triple is constant, so these trits are unique, even for a triple with two equal letters.

At fixed $`b`$ the orientation register is a uniform superposition of all trit strings, independent of the input. The oracle phase depends only on $`b`$. Identify each group of $`s`$ trits with one element of the field $`K=\mathbb F_{3^s}`$ in a fixed basis. Label the letters injectively in $`K`$. Also choose distinct field elements $`a_j`$ for the $`q`$ positions. The two label sets may overlap.

Compute the following checks on the **canonical** word, including the unchanged tail.

```math
h_i=\sum_{j=1}^{q} a_j^i b_j,\qquad 0\le i\lt t.
```

Here $`a_j^0=1`$ also at zero. Replace the uniform orientations by a uniform superposition over the $`3t`$ evaluations, at distinct known points, of

```math
P(X)=\sum_{i=0}^{t-1} r_i X^i
       +\sum_{i=0}^{t-1} h_i X^{t+i},
\qquad r\in K^t.
```

This is a reversible preparation. At fixed $`b`$ first undo the uniform trit state. Prepare the $`t`$ low coefficients uniformly, compute the evaluations and clear the low coefficients by interpolation. Clear the checks from $`b`$ and convert the canonical triples and evaluations back to physical letters. All temporary registers return to zero. In particular, no copy of $`r`$ survives the call layer. This is the polynomial encoding idea of [Cleve, Gottesman and Lo, Eq. (5)](https://arxiv.org/pdf/quant-ph/9901025#page=3) applied to the orientations.

## Reading without measuring the mask

Call a group touched if any of its letters disappeared. At least $`2t`$ groups are intact. The receiver recovers their rotations from their letters, interpolates $`P`$ and computes **every** rotation, including those of damaged triples. Hence it knows which canonical positions correspond to the missing slots. There is no attempt to canonicalize a partial triple.

For $`d\le t`$ erased letters, subtract the contributions of the surviving canonical positions from the first $`d`$ checks. The remaining matrix has columns $`(1,a_j,\ldots,a_j^{d-1})^{\mathsf T}`$ for the missing positions. Its determinant is a product of nonzero differences. Invert it and restore the physical order of the erased letters. All this computation is coherent. Copy out just the erased string $`y`$, in increasing slot order, and reverse the computation. The survivors therefore distinguish different $`y`$ without any measurement within a branch. This remains true if two slots of one triple disappear.

**Why the branch weights agree.** Fix $`b`$ and let $`u\le t`$ groups be touched. Evaluation on their points has rank $`u`$ on the low coefficients by the same Vandermonde argument. Adding the fixed high powers translates a uniform law. Thus the touched rotations have exactly their original joint distribution. The lost string is a function only of these rotations, the fixed loss positions and $`b`$. It follows that the conditional probability $`p_b(y)`$ is unchanged. This statement includes repeated symbols and erasures in the tail.

**Why the amplitudes agree.** Write $`A_b`$ for the original coefficient of the normalized uniform orientation state at $`b`$, and $`\chi_b(x)`$ for its phase. Tracing the lost slots gives one subnormalized vector per $`y`$. With $`y`$ recovered, insert its letters into fresh registers and expose the canonical word and rotations. The vector has the form

```math
\sum_{b:p_b(y)>0} A_b\,\chi_b(x)\sqrt{p_b(y)}
       |b\rangle\,|R_{b,y}\rangle .
```

The last factor is the uniform state on compatible encoded rotations. The recovered full word is unique for each survivor word at fixed $`y`$, so this change of basis preserves inner products. For the original probe with a protected copy, the same expression holds with the uniform state on all compatible rotations. The protected copy can be cleared once the full word is present.

Here is an explicit controlled change between the two rotation states.

1. At fixed $`b,y`$, each touched triple permits the subset of its three shifts that put the required letters at the lost positions. These restrictions factor across triples. The compatible evaluations in the touched groups are therefore a product of uniform states on these trit subsets.
2. Given those evaluations, the last $`t-u`$ low coefficients are free. The first $`u`$ are uniquely determined by interpolation after subtracting the known terms. Thus the encoded state can be prepared from the compatible trits and $`t-u`$ uniform field symbols. The map is injective and its scratch is erased by the inverse linear map.
3. Run that preparation backward. Prepare all compatible rotations independently, leaving every unrestricted trit uniform. Restore the physical word, copy it if desired and drop the reconstructed erased slots, which are fixed at $`y`$. The label $`y`$ is already classical from the trace.

There is no residual register depending on the mask. This proves equality of the branch vectors and hence of the outputs. Merely recovering a label with high probability would not establish this claim.

## The 300-bit receiver

Take $`t=2`$, $`s=6`$, $`K=\mathbb F_{729}`$. Six groups of 18 ports carry evaluations of a cubic. The other 72 ports enter the two checks as ordinary letters. Four intact groups always suffice.

Use the uniform mask and uniform ordering in the [two-loss construction](two-port-loss.md), followed by the orientation change. After recovery, credit only branches with two distinct minus addresses and a correct Walsh readout on the other 298 bits. The receiver cannot detect this latter event and returns a count on every trial. The branch amplitudes $`a_j`$ of [the finite reduction](two-port-loss.md#recovering-the-other-bits-with-finite-error) already include the probability of credited events. For clarity, writing $`W=\sum_{k=0}^q\binom nk`$ and $`d_k=\lfloor(q-k)/2\rfloor`$ gives

```math
\begin{aligned}
a_j&=\sqrt{\frac{n(n-1)}{q(q-1)W\,2^{n-2}}}\\
&\quad{}\times\sum_{k=j}^{q}\binom{n-2}{k-j}
\sqrt{\frac{2^{2-j}\binom{d_k}{2-j}}
{\binom{n-k}{2-j}}},\qquad j=0,1,2.
\end{aligned}
```

There is no renormalization. Write $`a=a_0,e=a_1,d=a_2`$. For the signs $`X,Y`$ of the two bits, the vector is $`(a,Ye,Xe,XYd)`$. In the even subspace on $`00,11`$ take orthogonal axes $`u=(c,s'),v=(-s',c)`$ where $`(c,s')=(10,9)/\sqrt{181}`$. In the odd subspace put $`F=(|01\rangle+|10\rangle)/\sqrt2`$. Choose a uniform one of the other 298 reported signs $`Z`$. With $`\beta=1/12`$ and $`h=\sqrt{1-\beta^2}`$, assign sums zero and two to projections on

```math
\frac{u\pm(hF+\beta Z v)}{\sqrt2}.
```

Assign one to the orthogonal complement. Add the reported weight on the other addresses. On discarded branches a fixed fallback count suffices. Define

```math
\begin{aligned}
A&=ac+ds', & B&=dc-as',\\
C&=as'+dc, & T&=\sqrt2 e,\\
R&=((A+Th)^2+B^2\beta^2)/2,\\
L&=(A+Th)B\beta, & S&=T^2+C^2h^2 .
\end{aligned}
```

For equal signs the correct projection has squared norm $`R+XZL`$, and for unequal signs the complement contributes $`S`$. On the credited terms the three addresses are uniformly distinct, so every pair product has expectation $`\kappa=((n-2w)^2-n)/(n(n-1))`$ at weight $`w`$. Using $`X\mathbf1_{X=Y}=(X+Y)/2`$ gives the credited score

```math
(R+S)/2+\kappa\big((R-S)/2+L\big).
```

The [integer interval check](../verification/check_port_order.py) proves that the slope is positive and the minimum, at $`w=150`$, lies between $`0.75105295937`$ and $`0.75105295939`$. An end-to-end total variation error at most $`0.001`$ still leaves the success above three quarters.

## Cost and comparison

The direct binary encoding uses 1,800 port qubits at the oracle layer. The protected construction adds two ten-qubit checks over a field of size 601. Here those 20 protected qubits disappear. Computing the canonical word, evaluating polynomials, controlled rotations and reversible clearing still cost gates and temporary space. For example, one can keep copies of the word and position maps, scan all positions per check and use dense elimination. This costs $`O(qt+t^3)`$ field operations and $`O(q+t^2)`$ field registers in addition to the original sampler, allowing recomputation and reversible elimination. Each field operation costs polynomial work in $`s`$. Coherent scans can implement position selection without a memory oracle. The loss flag must arrive before decoding. Temporary registers, routing, resets and approximation errors count in any device comparison. No time or power advantage follows.

For the original sampler, prepare the next mask bit in proportion to the binomial count of allowed completions. Choose the doubles without replacement and the optional plus uniformly. Draw each letter coherently in proportion to its remaining multiplicity. The word determines all these sets and permits clearing them. After recovering the lost labels and undoing the orientation code, compute the mask. Given it and two distinct lost minus addresses, each outside lost address must be doubled. The remaining doubles and plus are uniformly chosen among the remaining options, since the number of ways to draw the two lost letters is now fixed. Uniformly order the remaining multiset. Reverse this conditional preparation to clear the survivor word before Walsh readout.

For comparison, randomized classical point queries in the same single layer require **465 calls** at 75%. Against fair bits and a uniform lost pair, any missing bit bounds conditional success by one half. To retain every bit, a schedule of $`m=n+r`$ calls covering every address must lose two slots among repeated addresses without deleting both copies of a double. The number of safe pairs is $`\binom v2-d`$ for $`v`$ repeated-address slots and $`d`$ double addresses. Moving a copy from a triple or larger group to a singleton raises $`v`$ by one and raises $`d`$ by at most two. Thus for $`m\le2n`$ doubling $`r`$ distinct addresses is optimal. Omitting an address initially cannot beat one half on that prior. The resulting upper bound is

```math
\frac12\left(1+\frac{4r(r-1)}{m(m-1)}\right).
```

It is below the target at 464 calls. At 465, uniformly permute addresses and slots. Write $`p_i`$ for the probability of missing $`i`$ addresses. Here $`p_1\ge p_2`$, as the counts of ordered losses are $`4r(n-r)+2r`$ and $`(n-r)(n-r-1)`$. Guess one when two are missing. For one missing bit, copy a uniform distinct seen bit with probability $`p_2/p_1`$ and otherwise guess fairly. The probability of disagreement between two random distinct addresses is exactly the success probability of the two-missing guess and the failure probability of copying. These terms cancel the dependence on weight and attain the displayed bound for every input and erased pair.
