# A one-layer construction from oracle interrogation

The upper bound is inherited from [van Dam's quantum oracle interrogation](../references/RELATED_WORK.md#whole-string-interrogation). It is included here to give a complete, resource-matched construction using the standard bit oracle. No efficient loading of unknown data or free controlled version of the oracle is assumed.

## Uniform mask ball

Let the unknown input be $`x\in\{0,1\}^n`$ and the query budget be an integer $`0\le q\le n`$. Define the mask ball and its size by

```math
\mathcal B_q=\{S\subseteq[n]: |S|\le q\},\qquad
B_{n,q}=\sum_{s=0}^q\binom ns.
```

Use $`n`$ incidence qubits for the mask $`S`$. Prepare the data-independent state

```math
|\mathcal B_q\rangle=\frac1{\sqrt{B_{n,q}}}\sum_{S\in\mathcal B_q}|S\rangle.
```

Here $`|S\rangle`$ is a computational-basis string with a one at each site of $`S`$. An explicit reversible preparation is given below.

## Arrange all queries before calling the oracle

Create $`q`$ ordinary query ports. Port $`j`$ has a binary address register and a one-qubit response register. Coherently list the members of $`S`$ in increasing order into the first $`|S|`$ addresses and set the corresponding response flags to one; fill the remaining ports with one fixed valid address and response flags zero. The flags are stored in the response registers themselves. This is a reversible operation computed from the incidence string.

Apply $`H`$ to each response register, so that active ports have response $`|-\rangle`$ and idle ports have response $`|+\rangle`$. Then call the ordinary bit oracle

```math
O_x|i,b\rangle=|i,b\oplus x_i\rangle
```

once on every port, simultaneously. The active response is an eigenvector with eigenvalue $`(-1)^{x_i}`$; the idle response is an eigenvector with eigenvalue $`1`$. Thus the joint phase is precisely

```math
\chi_S(x)=(-1)^{\sum_{i\in S}x_i}.
```

Apply $`H`$ again to the response flags and undo the listing operation. All query ports and temporary scratch registers return to their initial states. The incidence register now contains

```math
|\phi_x\rangle=\frac1{\sqrt{B_{n,q}}}\sum_{S\in\mathcal B_q}\chi_S(x)|S\rangle.
```

This schedule uses exactly $`q`$ calls to $`O_x`$, including the idle ports, in one simultaneous layer. There are no queries during state preparation, listing, unlisting, or subsequent readout. In particular, an idle response supplies the trivial eigenvalue of the actual bit-flip operation, not an uncharged conditional omission of the oracle.

## Readout and guarantee

Apply $`H^{\otimes n}`$ to the incidence register and measure it as an $`n`$-bit string $`y`$. For any input $`x`$ the amplitude of $`y=x`$ is

```math
\langle x|H^{\otimes n}|\phi_x\rangle
=\frac{B_{n,q}}{\sqrt{2^nB_{n,q}}}.
```

Output the integer $`|y|`$. The event $`y=x`$ is sufficient, not necessary, for correct Hamming-weight output, hence

```math
\mathrm{Pr}_x[\text{correct weight}]
\ge \mathrm{Pr}_x[y=x]
=\frac{B_{n,q}}{2^n}
=\mathrm{Pr}[\mathrm{Bin}(n,1/2)\le q].
```

This lower bound is the same for every input. Each wrong string of correct weight is an additional success for the count task; no equality of the count and whole-string success probabilities is asserted.

For $`q=n/2+c\sqrt n+O(1)`$ with fixed $`c\ge0`$, the binomial central limit theorem gives $`B_{n,q}/2^n\to\Phi(2c)`$, where $`\Phi`$ is the standard normal cumulative distribution function. For a fixed desired success $`p\in(1/2,1)`$, choosing $`c`$ strictly greater than $`\Phi^{-1}(p)/2`$ yields worst-case success at least $`p`$ for all sufficiently large $`n`$. At $`q=\lceil n/2\rceil+o(\sqrt n)`$ with $`q\ge\lceil n/2\rceil`$, the same whole-string guarantee converges to $`1/2`$.

## Explicit preparation without a loading oracle

Let $`F(r,k)`$ count the binary strings of length $`r`$ containing at most $`k`$ ones. Use $`F(r,k)=0`$ for $`k\lt0`$, $`F(0,k)=1`$ for $`k\ge0`$, and the recurrence

```math
F(r,k)=F(r-1,k)+F(r-1,k-1)
```

for $`r\ge1`$. These are known integers with at most $`n+1`$ bits, which can be tabulated with $`O(n(q+1))`$ additions; the table depends only on $`n,q`$, not the unknown input.

Initialize the incidence qubits to zero and a counter $`c`$ to zero. At step $`i`$ ($`1\le i\le n`$), let $`r=n-i+1`$ and $`k=q-c`$. Conditional on the current counter value, rotate the fresh incidence qubit as

```math
|0\rangle\longmapsto
\frac{\sqrt{F(r-1,k)}}{\sqrt{F(r,k)}}|0\rangle
+\frac{\sqrt{F(r-1,k-1)}}{\sqrt{F(r,k)}}|1\rangle.
```

This is needed only on the reachable counter values with $`F(r,k)\gt0`$; extend it arbitrarily to a unitary on unreachable values. Increment the counter controlled by the new bit. This computes the number of chosen ones so far without measuring it. For a complete valid incidence string, the product of the squared transition amplitudes telescopes to $`F(0,k_{\mathrm{final}})/F(n,q)=1/B_{n,q}`$. Invalid strings have zero amplitude. Reverse just the counter increments, using the chosen bits as controls, to clear the counter and leave the desired uniform superposition.

A simple circuit can hardwire every rotation angle for each step and each reachable counter value. Use controlled rotations conditioned on equality of the counter with a specified constant. This gives a polynomial-size gate description; no quantum access to a pre-existing amplitude table is required. The table is generated classically by the stated recurrence. At finite precision, the angles may be approximated classically to any prescribed accuracy.

## Explicit port listing and uncomputation

Encode valid addresses $`1,\ldots,n`$ as the integers $`0,\ldots,n-1`$. Thus the all-zero address is valid and can be used for padding even when $`n`$ is not a power of two. Start all ports and the counter at zero. Scan $`i=1,\ldots,n`$ in order. For an incidence bit equal to one, if the current counter is $`c`$, XOR the binary word for address $`i`$ into port $`c+1`$ and flip its response flag. Then increment the counter controlled by the incidence bit. All branches in the mask-ball support have enough ports. This operation is reversible: the port updates are XORs controlled by the untouched incidence register and counter. The counter can be cleared by a reverse scan of the incidence bits. For a simple implementation, loop over all $`q`$ possible ports at each site; activate the XORs only when the current counter equals the loop's constant and the incidence bit is one. A direct gate circuit, rather than a quantum RAM call, implements this multiplexer.

After the simultaneous oracle layer and the second layer of response Hadamards, reverse the entire listing circuit. The oracle acted only by a phase on each mask branch, so this reverse circuit restores the ports and scratch to zero without affecting the acquired phase.

## Charged resources

For $`n\ge2`$, use $`L=\lceil\log_2(n+1)\rceil`$ counter bits and $`\ell=\lceil\log_2 n\rceil`$ address bits. In an all-to-all circuit model with arbitrary known one-qubit rotations, CNOTs and Toffolis, a direct implementation uses:

| Resource | Conservative upper bound |
|---|---:|
| Calls to the unknown bit oracle | $`q`$ exactly |
| Simultaneous oracle layers | $`1`$ for $`q\gt0`$ |
| Query-port qubits | $`q(\ell+1)`$ |
| Other qubits before readout | $`n+O(L)`$ |
| Known elementary gates | $`O(n(q+1)L+nL^2)`$ |
| Known-gate depth | At most the known-gate count |

The gate count follows by implementing each equality-select operation with $`O(L)`$ elementary gates and $`O(L)`$ reusable clean scratch. Such an operation computes an AND of the appropriately complemented counter bits, performs a controlled rotation or address XOR, and uncomputes the AND. A controlled binary increment can be implemented with a high-to-low cascade of at most $`L`$ multiply-controlled NOTs, costing conservatively $`O(L^2)`$ gates using the same scratch. The preparation has $`O(n(q+1))`$ conditioned rotations and $`O(n)`$ increments/decrements; each scan of the ports has $`nq`$ equality-select operations, with $`O(\ell)`$ address/flag XORs per selection. Both inverse scans are included in the bound. The response and incidence Hadamards add $`O(q+n)`$ gates. A classical popcount of the measured $`y`$ uses $`O(n)`$ ordinary additions; if a coherent integer-label register is desired, the same reversible counter construction implements it in $`O(nL^2)`$ known gates and $`O(L)`$ additional qubits. No known-gate optimization is claimed.

The stated gate count uses arbitrary real rotation angles as primitives; it is not an exact finite Clifford+T count. One-qubit rotation approximation and the standard decompositions of controlled rotations may be used if a discrete gate set is prescribed. For example, if each of the $`G=O(n(q+1)L+nL^2)`$ known gates is approximated to operator-norm error at most $`\eta/G`$, the telescoping unitary error is at most $`\eta`$. For a fixed input this changes the final success probability by at most $`\eta`$, using trace-distance contractivity through the measurement. The exact reversible Boolean circuitry and oracle calls do not need to be approximated. Choosing a strictly positive margin between the ideal success bound and the target success accommodates this synthesis error. No native fault-tolerant gate-count or runtime advantage over the unrestricted algorithm is inferred from the query comparison.

The case $`q=0`$ needs no query layer; the preparation is $`|\varnothing\rangle`$. The trivial $`n=1`$ case can be implemented directly with a single response qubit and one valid address.
