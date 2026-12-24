# Counting with many lost queries

If one in every thousand ports disappears, can a quantum algorithm still recover the exact count? With any fixed call fraction strictly between half and one, the best probability shrinks like $`n^{-1/2}`$. The chance of recovering the whole input is exponentially small. The number of losses sets the scale, even when their fraction tends to zero.

## The loss law

Fix $`1/2\lt\alpha\lt1`$ and $`q=\lfloor\alpha n\rfloor`$. All $`q`$ ordinary [bit-oracle calls](model.md) act at once. A set of $`m`$ complete output ports is traced out immediately after the layer. The receiver learns their positions. Let $`t=q-m`$ be the number of survivors. The probe may contain unrestricted protected ancillas. The integer output is scored for exact agreement with the Hamming weight on every trial.

**Theorem.** The following bounds hold uniformly for $`0\le m\le q`$. Constants may depend on $`\alpha`$. The minimum in the worst-case criterion ranges over all inputs and all size-$`m`$ sets of positions. The loss count is supplied when designing the probe, and the loss positions are unknown until decoding.

| Output and scoring rule | Optimal probability |
| --- | --- |
| Count, fair independent bits and uniform lost positions | $`\Theta((m+1)^{-1/2})`$ |
| Count, worst input and any fixed set of lost positions | $`\Theta\!\left(\sqrt{(t+1)/(n(m+1))}\right)`$ |
| Entire string, either rule, $`m\ge 1`$ | $`\exp(-\Theta(m))`$ |

All orders are attainable with **no protected memory across the query layer**. Known operations before and after the layer can use workspace. The query comparison charges every call, including idles and erased outputs. It does not establish a gate or runtime advantage.

For example, losing $`\lfloor\sqrt n\rfloor`$ ports reduces the best count success to order $`n^{-1/4}`$, while even the best string success decays exponentially in $`\sqrt n`$. If only one port survives, the fair count prior alone gives order $`n^{-1/2}`$ while worst-case success is of order $`1/n`$. With no losses the [intact strategy](parallel-upper.md) recovers the whole string with success tending to one. At two losses and $`\alpha=3/5`$, the [sharp constants](two-port-loss.md) refine the orders here.

## Why losing ports forces uncertainty

We use two facts about a state on $`d`$ unknown fair bits $`x`$, written in orthogonal mask coordinates as

```math
\sum_{S\subseteq[d]}\sqrt{p_S}(-1)^{x\cdot S}|S\rangle,\qquad
\sum_S p_S=1 .
```

Suppose every occupied mask obeys $`\big|\,|S|-d/2\,\big|\ge b`$. The [angular estimate for far masks](two-port-loss.md#far-masks-have-small-success-even-with-every-port-returned) bounds count success by

```math
\frac1{2\pi}\int_0^{2\pi}
2\sqrt2\,e^{-b^2\sin^2\theta/(4d)}\,d\theta
=O(\sqrt d/b).
```

Indeed, measuring the sum of the Pauli $`Y`$ operators after the transverse rotation by $`\theta`$ shifts the mean of each mask by at least $`2b|\sin\theta|`$ in absolute value. The projection and Hoeffding argument applies at every $`b\gt0`$. For the whole string, the number of occupied masks divided by $`2^d`$ bounds average success by the measurement trace budget. Indeed, each pure state projector is at most the projector onto the common occupied subspace. Summing the effects gives the identity, leaving exactly the dimension of that subspace in the numerator. This gives at most $`2 e^{-2b^2/d}`$ by the binomial tail bound.

Purify an arbitrary probe and expand it over ordered tuples of port letters $`(i,\pm)`$, the address and the bit-flip eigenstate. The mask $`S`$ contains each address with odd minus multiplicity. Different masks are orthogonal before the trace. Fix

```math
\beta=(1+\alpha)/4,\qquad
\gamma=\tfrac12(\beta/\alpha-1/2)\gt0.
```

First take the component with $`|S|\lt\beta n`$. Returning every erased port can only help. With $`b=(1/2-\beta)n`$ the two estimates give $`O(n^{-1/2})`$ for count and $`e^{-\Omega(n)}`$ for string recovery, for the normalized component.

In each other tuple mark one minus port at each address of odd minus multiplicity. These marks are for analysis only. The fraction of marked ports is at least $`\beta/\alpha=1/2+2\gamma`$. For a uniform set of $`m\ge1`$ lost positions, the number of lost marks is hypergeometric. Apply [Hoeffding’s bound for sampling without replacement](../references/RELATED_WORK.md#many-erasures) to the marked indicators. Except with probability at most $`e^{-2\gamma^2m}`$ it is at least $`(1/2+\gamma)m`$. Thus the squared norm of the exceptional component averaged over lost positions is at most that bound, regardless of the probe.

On the remaining component reveal the erased letters by expanding the partial trace in the letter basis. Give the receiver every input bit outside the set $`D`$ of distinct erased minus addresses too. The $`d=|D|\le m`$ unknown bits remain fair because the branch weights are input independent. In any branch, distinct tuples have orthogonal surviving words. Absorbing known signs and grouping by $`S\cap D`$ gives the mask experiment above. Each lost mark identifies a distinct element of $`S\cap D`$, including when a second copy of its address also disappears. Consequently

```math
|S\cap D|\ge(1/2+\gamma)m\ge d/2+\gamma m .
```

The known outside bits contribute a known offset to the desired count. Applying the two mask bounds on this branch, with $`b=\gamma m`$, gives the following estimates. The count bound is $`O(1/\sqrt m)`$, and the string bound is $`e^{-\Omega(m)}`$. Revealing the letters and outside bits is only used in the converse.

The decomposition does not require a measurement separating components. Pull each correct-answer effect back to the full port and ancilla state just after the oracle and apply its positive square root to each component. Squared norms give their separate contributions. The squared norm of their sum is at most three times the sum of squared norms. Averaging proves both upper bounds with constant prefactors, including arbitrary interference.

To make the exponential string bound uniform down to one loss, consider a single missing position on the normalized $`|S|\ge\beta n`$ component. Given a missing minus letter, reveal all bits except its address. If its posterior mark probability is $`u`$, its mask membership probability $`v`$ is at least $`u`$. The two conditional pure states have overlap of magnitude $`|1-2v|`$, so the best bit score is $`1/2+\sqrt{v(1-v)}`$. It is at most $`f(u)`$, with $`f=1`$ on $`[0,1/2]`$ and $`f(u)=1/2+\sqrt{u(1-u)}`$ thereafter. A plus loss has $`u=0`$ and is covered as well. Concavity gives average score at most $`f(\beta/\alpha)\lt1`$. If the two normalized scores are bounded by $`A`$ and $`B`$ and the light component has squared norm $`u_0`$, the total score is at most $`(\sqrt{u_0 A}+\sqrt{(1-u_0)B})^2\le A+B`$. Thus the light component adds only an exponentially small amount. Extra losses cannot help, since the decoder receiving more ports can erase a uniform subset of them. This fixed gap absorbs the prefactor for bounded positive $`m`$.

## A probe with no protected memory

Assume $`0\le m\le(2q-n)/4`$. Use $`n`$ distinct minus letters and $`B=2q-m-n`$ virtual idle labels. Draw an ordered sample of $`q`$ labels without replacement from the $`N=n+B=2q-m`$ labels. Replace **all** virtual idle labels by the same physical plus letter. Prepare a coherent superposition with the positive square roots of the resulting physical word probabilities. For example, a physical word with $`d`$ idle entries and distinct real letters has probability $`(B)_d/(N)_q`$, where $`(a)_d`$ is the falling factorial. This specifies a pure state of the ports alone. The virtual identities are never retained.

Each nonzero term of the partial trace corresponds to a lost word with some set $`R`$ of real addresses and $`m-r`$ idles, where $`r=|R|`$. The surviving $`t`$ letters are a sample from $`a=n-r`$ remaining real addresses and $`b=B-m+r`$ remaining virtual idles. Here $`a+b=2t`$, and both $`a`$ and $`b`$ are of order $`n`$. All realizations of the lost idle entries leave the same numbers of physical letters of each kind. In particular, conditional on a lost word, an unordered subset of $`t`$ of the $`2t`$ remaining virtual labels is uniform. The resulting physical word probabilities are the squared amplitudes in this branch.

For a surviving real mask $`S`$, the normalized uniform superposition of all orderings of that mask and $`t-|S|`$ identical idles depends only on $`S`$ and $`t`$. These states are mutually orthogonal. One common isometry therefore maps them to $`|S\rangle`$ on $`n`$ bits for every lost word, without reading any erased address. Ignoring the common phase from $`R`$, the branch becomes

```math
\sum_{S\subseteq[n]\setminus R}(-1)^{x\cdot S}
\sqrt{\frac{\binom b{t-|S|}}{\binom{2t}t}}\;|S\rangle .
```

Apply Hadamards and measure a string $`y`$. The coordinates of $`R`$ give independent fair bits, independent of the others. The probability that every other coordinate is correct equals

```math
\left(\mathbb E_{J\sim\mathrm{Bin}(a,1/2)}
\sqrt{\frac{2^a\binom b{t-J}}{\binom{2t}t}}\right)^2 .
```

With probability at least $`3/4`$, $`|J-a/2|\le\sqrt a`$. There $`|t-J-b/2|\le\sqrt a=O_\alpha(\sqrt b)`$. Stirling's formula gives $`\binom b{t-J}\ge c_\alpha 2^b/\sqrt b`$, while $`\binom{2t}t\le C2^{2t}/\sqrt t`$. This proves a uniform positive lower bound on the displayed score. It already gives whole-string success at least $`c_\alpha 2^{-m}`$, since $`r\le m`$.

For the count, analyze the ideal experiment replacing the bits of $`R`$ by independent fair guesses and keeping all others correct. For every $`R`$ the actual probability of any event involving the lost labels and measured string is at least the above positive constant times its ideal probability. This follows by crediting only correct recovery outside $`R`$, without trying to detect that event.

Write $`\lambda=m/N`$. Each real address belongs to $`R`$ with probability $`\lambda`$ for any fixed lost positions. The estimate

```math
Z=\frac n2+\frac{|y|-n/2}{1-\lambda}
```

is unbiased for $`|x|`$ in the ideal experiment. To see the variance bound, assign value $`x_i-1/2`$ to each real label and zero to each virtual idle. The erased sum is a sample without replacement of size $`m`$ from these bounded numbers. Its variance is at most $`m/4`$ by the finite-population formula. The added fair guesses have conditional variance $`r/4`$ and zero centered mean. Since $`1-\lambda`$ is bounded below, $`\mathrm{Var}(Z)=O_\alpha(m)`$. In fact $`\lambda\le1/2`$ gives $`\mathrm{Var}(Z)\le 2m`$. Choose $`4\sqrt{m+1}`$ as radius and report a uniform integer in that radius about $`Z`$, clipping to $`[0,n]`$ and using a fixed fallback if empty. Chebyshev's inequality gives success $`\Omega_\alpha(1/\sqrt{m+1})`$ on every input.

### Preparing and decoding the words

The physical input consists of $`q`$ ports of $`\lceil\log_2 n\rceil+1`$ qubits each. Before the layer, generate each letter coherently conditional on its prefix. Give each unused real address unit weight and the common idle letter weight equal to the number of unused virtual idles. Rotate with amplitudes proportional to square roots of the weights. This generates precisely the ordered-word law. The idle letter can use address one and a plus response, orthogonal to every minus letter even at the same address. Temporary counters and availability flags can be computed from each prefix and uncomputed before proceeding. No virtual label register crosses the layer.

After loss, use the disclosed positions to compact the survivors. Compute their active incidence vector into $`n`$ clean qubits. With that vector as control, invert the ordered-word preparation on the $`t`$ survivors using its active set and exactly $`t-|S|`$ idles. This resets the word because the conditional ordering superposition is uniform. The remaining mask register undergoes the Hadamards. The same inverse works on every lost branch.

For a conservative polynomial implementation, scan the prefix for each address to form the availability flags. Prepare a letter by a sequence of binary choices between the next available real address and the remaining weight, leaving the final residual amplitude on the idle. The choices use integer weights of order $`n`$. For each candidate, multiplexing the rotation over all remaining totals takes $`O(n)`$ equality tests and rotations. Convert the chosen letter to binary and erase the choice flags using that binary value. A direct reversible implementation with ideal rotations takes $`O(n^3\log^2 n)`$ known elementary gates and $`O(n\log n)`$ total qubits, including the ports. This loose bound allows repeated prefix scans and uncomputation. No oracle for loading a distribution is assumed. For a finite universal gate set, one sufficient precision rule is to keep the sum of operator-norm errors small compared with the success lower bound. Telescoping the circuit bounds the state error by that sum, and tracing out ports cannot increase trace distance. The string guarantee may require exponentially small errors under this rule.

## When many ports disappear

If $`m\gt(2q-n)/4`$, then $`m=\Theta_\alpha(n)`$. A uniform string guess gives $`2^{-n}=\exp(-O_\alpha(m))`$ success. On a fair input, guessing a central weight gives $`\Theta(n^{-1/2})`$. To get a worst-case count guarantee with $`t\ge1`$, randomly sample $`q`$ distinct real addresses and query their bits in the computational basis. The surviving $`t`$ bits form a uniform sample without replacement. Scale their mean by $`n`$ and guess uniformly within $`2n/\sqrt t`$ of that estimate. The variance is at most $`n^2/(4t)`$, giving success $`\Omega(\sqrt t/n)`$. With $`t=0`$, a uniform weight guess succeeds with probability $`1/(n+1)`$.

The earlier count upper bound matches these orders whenever $`t\ge n/16`$. The next argument explains why very few surviving ports penalize worst-case counting more severely than counting fair strings.

## A converse for few survivors

Fix the erased positions. Local unitaries on traced ports have no effect after the trace. Giving a purification of the surviving probe to the decoder only helps. It therefore suffices to bound a lossless layer with $`t\le n/16`$ calls, with masks of size at most $`t`$ and amplitudes $`\sqrt{\pi_S}`$. Let $`E_k`$ be the effect for weight $`k`$ in these mask coordinates.

Give each integer $`n/4\le k\le3n/4`$ equal prior, and draw a uniform string of weight $`k`$. Let $`\rho_k`$ be the resulting state conditional on $`k`$. We will bound $`\sum_k\mathrm{Tr}(E_k\rho_k)`$ by $`O(1+\sqrt t)`$. Dividing by the number of weights then bounds worst-case success.

For $`p\in[1/4,3/4]`$ and $`\theta\in[-\pi,\pi]`$, set

```math
\begin{aligned}
h&=1-p+pe^{i\theta},\\
z&=\frac{1-p-pe^{i\theta}}h,\\
w&=\frac{2\sqrt{p(1-p)}e^{i\theta/2}}h.
\end{aligned}
```

Put $`A_{ST}=\sqrt{\pi_S\pi_T}\,z^{|S\triangle T|}`$. Under independent Bernoulli bits of bias $`p`$ the oracle output projector weighted by $`e^{i\theta|x|}`$ has expectation $`h^n A`$, entry by entry. This product has a continuous extension at $`h=0`$. Coefficient extraction at $`p=p_k=k/n`$ gives, with $`b_k=\binom nk p_k^k(1-p_k)^{n-k}\ge c/\sqrt n`$ by Stirling’s formula,

```math
b_k\rho_k=\frac1{2\pi}\int_{-\pi}^\pi e^{-ik\theta}h(p_k,\theta)^n A(p_k,\theta)\,d\theta .
```

The key is to control the sum of scores even though the bias $`p_k`$ changes with the output label. Define a matrix $`V`$ with column $`S`$ equal to $`\sqrt{\pi_S}`$ times the tensor product of $`(z,w)`$ at sites in $`S`$ and $`(1,0)`$ elsewhere. Because $`z^2+w^2=1`$, we have $`A=V^{\mathsf T}V`$ with a **transpose**. Thus $`\|A\|_1\le\|V\|_F^2`$ and $`\|\partial_p A\|_1\le2\|V\|_F\|\partial_pV\|_F`$.

Write $`s=\sin^2(\theta/2)`$ and $`\Delta=4p(1-p)s\in[3s/4,s]`$. Direct calculation gives

```math
|h|^2=1-\Delta,\qquad
L=|z|^2+|w|^2=\frac{1+\Delta}{1-\Delta},\qquad
\|V\|_F^2\le L^t.
```

For $`|\theta|\ge\pi/2`$ each integrand has trace norm bounded by

```math
(1-\Delta)^{n/2-t}(1+\Delta)^t
\le e^{-(n/2-2t)\Delta}=e^{-\Omega(n)} .
```

The factor of $`O(n)`$ from summing labels is harmless here.

For $`|\theta|\le\pi/2`$, the bound $`\log L\le3\Delta`$ gives $`L^t\le e^{3ts}`$. Write $`a=(z,w)`$. On this compact rectangle $`\|\partial_p a\|\le C`$ and $`|\langle a,\partial_p a\rangle|\le C|\theta|`$. The latter holds by smoothness since at $`\theta=0`$ this is a real unit vector with orthogonal derivative. For a tensor of $`j\ge1`$ active factors the squared derivative norm equals

```math
j\|\partial_p a\|^2 L^{j-1}
+j(j-1)|\langle a,\partial_p a\rangle|^2 L^{j-2}.
```

After summing with weights $`\pi_S`$, this gives $`\|\partial_p A\|_1\le C(\sqrt t+t|\theta|)e^{3ts}`$. A measurement contracts trace norm into the sum of absolute values, also for non-Hermitian arguments. Indeed, any phase-weighted sum of the effects is a contraction by isometric dilation. At each intermediate bias the sum only includes indices whose integration interval reaches that bias. These effects form a submeasurement, which has the same contraction property. Apply the fundamental theorem of calculus from the common starting bias $`1/4`$ to each $`p_k`$:

```math
\begin{aligned}
&\sum_k|\mathrm{Tr}(E_k A(p_k,\theta))|\\
&\le \|A(1/4,\theta)\|_1+
\int_{1/4}^{3/4}\|\partial_p A(p,\theta)\|_1\,dp\\
&\le C(1+\sqrt t+t|\theta|)e^{3ts}.
\end{aligned}
```

Since $`\max_p |h|^n\le e^{-3ns/8}`$ and $`t\le n/16`$, the combined integrand is bounded by $`C(1+\sqrt t+t|\theta|)e^{-3ns/16}`$. Integrating using $`s\ge\theta^2/\pi^2`$ gives $`O((1+\sqrt t)/\sqrt n+t/n)=O((1+\sqrt t)/\sqrt n)`$. The lower bound on $`b_k`$ proves the desired sum estimate, hence worst-case success $`O(\sqrt{t+1}/n)`$. In this regime $`m=\Theta(n)`$, completing the uniform law.

## Comparison at the same call budget

A classical receiver with the same queries and losses has optimal fair success $`\Theta_\alpha(n^{-1/2})`$ and worst-case success $`\Theta_\alpha(\sqrt{t+1}/n)`$ for the count. Even revealing the classical preparation randomness, at most $`t`$ distinct input bits are observed. Under a fair input the unseen bits are independent fair bits, so the largest conditional point probability for their sum is $`O(1/\sqrt{n-t})=O_\alpha(1/\sqrt n)`$. Guessing a central weight matches this order. The same upper bound suffices for worst-case success when $`t\ge n/16`$. For fewer survivors the quantum converse above applies to classical strategies as well. The classical sample-and-guess procedure attains the stated worst-case order for any $`t`$.

Under either scoring rule the ratio of optimal quantum to classical count success therefore has order

```math
\sqrt{\frac n{m+1}} .
```

Losing a positive fraction of all calls limits this gain to a constant factor. Losing a diverging but sublinear number allows a diverging gain even as quantum success itself tends to zero.

See the [finite checks](../verification/README.md#many-lost-query-ports) for explicit words and fixed-weight ensembles. The loss law concerns a fixed call fraction. It does not determine exact constants for general fixed loss counts or uniform constants as the call fraction tends to either endpoint.
