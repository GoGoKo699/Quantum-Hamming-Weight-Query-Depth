# Exact Hamming weight after losing two query ports

How much information survives if two complete oracle outputs disappear before the decoder can touch them? At a budget of three calls per five input bits, the optimal probability of recovering the count tends to **0.7711374639900615…**. Recovering the entire string has a strictly smaller limit, **0.7615668851…**.

For a growing number of losses, the [general loss law](loss-law.md) gives matching orders for both tasks. Its construction uses no protected memory during the calls. The proof below determines sharper constants for two losses using protected checksums. The [port-order transfer](port-order.md) reproduces those branches with the query ports alone, including a 300-bit finite example.

## Model and result

Use the [one-layer bit-oracle model](model.md) with $`n\ge4`$ and $`q=\lfloor 3n/5\rfloor`$. The algorithm prepares an arbitrary joint probe and protected ancillas. Every port simultaneously receives one call to

```math
O_x|i,b\rangle=|i,b\oplus x_i\rangle.
```

Immediately afterwards a pair of ports is traced out, including both addresses and both responses. The decoder learns the two **positions** and must report an integer on every trial. Success means reporting $`|x|`$ exactly.

Let $`P_{\mathrm{wc}}`$ optimize the minimum success over all strings and all pairs. Let $`P_{\mathrm{av}}`$ optimize the average over independent fair bits and an independent uniform pair. At this budget,

```math
\begin{aligned}
V-O(n^{-1}) &\le P_{\mathrm{wc}}\le P_{\mathrm{av}}\\
             &\le V+O(n^{-1/4}),\\
V&=0.7711374639900615\ldots
\end{aligned}
```

On a typical tuple, most queried addresses occur once and the rest occur twice. After two losses, the decoder usually recovers all but two input bits. Each of those two bits $`b`$ is encoded approximately as

```math
|\phi_b\rangle=
\frac{|0\rangle+(-1)^b\sqrt5\,|1\rangle}{\sqrt6}.
```

The constant $`V`$ is the optimal probability of reading the **sum** of two independent fair bits from these states. The other recovered bits tell the decoder how to modify that measurement for a biased string. A matching upper bound must also cover probes that never try to recover individual bits.

## Encoding the mask in the query ports

Write each port in the orthonormal basis of letters $`(i,\pm)`$, using the response states $`|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2`$. Only a minus letter picks up the sign $`(-1)^{x_i}`$. The mask $`S`$ of a tuple consists of the addresses with odd minus multiplicity. Its full oracle phase is $`\chi_S(x)=(-1)^{\sum_{i\in S}x_i}`$.

Start with the [uniform mask construction](parallel-upper.md). Use the following probability law on ordered tuples, preparing the **positive square roots** of the probabilities as amplitudes.

1. Choose a uniform mask $`S`$ among all masks with $`|S|\le q`$. Write $`k=|S|`$. Include one minus letter at every member.
2. Choose $`d=\lfloor(q-k)/2\rfloor`$ distinct addresses uniformly outside the mask. Include two minus letters at each. If a port remains, use a plus letter at a uniformly chosen unused address.
3. Order the multiset uniformly. Query every port at once.

Two minus letters at the same address contribute no net sign. They matter after a loss because a lost minus letter could have been either a single or one of a pair. The ordering gives the same guarantee for every fixed pair of erased positions.

### Reading the lost letters

Protect two sums using the [two-erasure construction for marked sets](https://github.com/GoGoKo699/Quantum-Parallel-Marked-Set/blob/4c802233ef82b979041dd122117d089b85c24605/science/two-flagged-erasures.md). Encode the $`2n`$ letters by distinct elements of a prime field of order $`2n\lt p\lt4n`$. For the ordered tuple $`a`$, store

```math
\sum_{\ell=1}^q a_\ell,\qquad
\sum_{\ell=1}^q \ell a_\ell .
```

Subtract the surviving terms coherently. For missing positions $`r,s`$, the two remaining linear equations have determinant $`s-r\ne0`$ in the field. Compute and read only the lost letters. This preserves coherence within each branch because the partial trace already separates different lost letters. The tuple amplitudes can be prepared directly, so only the two field elements need protection across the query layer.

### The state in a surviving branch

Call the branch good when both letters are minus and their addresses $`i,j`$ are distinct. The probability of a plus loss or a repeated address is $`O(1/n)`$ because there is at most one plus letter and every multiplicity is at most two. Order the two positions by their port numbers. Conditional on a good branch the ordered address pair is uniform by symmetry.

Fix a mask $`S`$ and let $`r=|\{i,j\}\setminus S|`$. Each of these $`r`$ outside addresses must belong to the selected doubles, and each double offers two occurrences. Thus the probability of this particular ordered pair of minus letters is $`h_r(k)/[q(q-1)]`$, where

```math
\begin{aligned}
h_r(k)&=2^r\frac{(d)_r}{(n-k)_r},\\
(a)_r&=\prod_{b=0}^{r-1}(a-b).
\end{aligned}
```

Within the branch, distinct tuples have orthogonal survivors. Each tuple determines its full mask. Hence the normalized superpositions for different masks are orthogonal, and an input-independent isometry maps them to $`|S\rangle`$ without measuring the mask. The amplitudes on $`k\le q`$ are now proportional to $`\chi_S(x)\sqrt{h_r(k)}`$.

For $`k/n\to1/2`$, we have $`h_r(k)\to5^{-r}`$. The squared amplitudes of the two mask bits in order $`00,01,10,11`$ therefore approach the ratio $`1:5:5:25`$. This suggests the two states $`|\phi_{x_i}\rangle|\phi_{x_j}\rangle`$ once the other bits are read.

## Recovering the other bits with finite error

Measure the other $`n-2`$ mask bits in the Walsh basis. For the lower bound, credit only good branches on which the measured string is correct. The decoder cannot test correctness and always gives an answer. The following amplitudes include the probability of the credited events.

Put $`K\sim\mathrm{Bin}(n-2,1/2)`$ and $`p_q=\Pr\{\mathrm{Bin}(n,1/2)\le q\}`$. For a fixed pair of membership bits of weight $`j`$, remove their input signs. On one specified ordered branch, multiply the amplitude of a correct remaining string by $`\sqrt{n(n-1)}`$ to express the total success as an average over address pairs. The result is

```math
\begin{aligned}
a_j&=\frac12\sqrt{\frac{n(n-1)}{q(q-1)p_q}}\\
&\quad{}\times\mathbb E\!\left[
 \mathbf 1_{K+j\le q}\sqrt{h_{2-j}(K+j)}
\right].
\end{aligned}
```

Set the integrand to zero outside the cap. On a correct Walsh outcome the remaining input signs cancel. Each of the $`2^{n-2}`$ remaining masks contributes its original normalization $`(2^np_q)^{-1/2}`$, a Walsh factor $`2^{-(n-2)/2}`$ and the square root of the branch probability. Summing gives the expectation above.

Write $`u=k/n`$. For $`|u-1/2|\le1/20`$, the floor operations and falling factorials give, uniformly,

```math
\begin{aligned}
&\sqrt{h_{2-j}(k)}\\
&\quad=\left(\frac{3/5-u}{1-u}\right)^{(2-j)/2}
+O(n^{-1}).
\end{aligned}
```

The smooth term has bounded second derivative there. For $`k=K+j`$, the mean displacement of $`u`$ from $`1/2`$ is $`O(1/n)`$, and so is its variance. Taylor expansion at $`1/2`$ therefore costs $`O(1/n)`$ in expectation. The tails are exponentially small, the integrand is bounded, and $`1-p_q`$ is exponentially small as well. Substitution yields

```math
\begin{aligned}
&(a_0,a_1,a_1,a_2)\\
&\quad=\tfrac16(1,\sqrt5,\sqrt5,5)+O(n^{-1}).
\end{aligned}
```

The squared norm is $`1-O(1/n)`$. After restoring the two signs, the credited success for any pair measurement differs by $`O(1/n)`$ from its success on the ideal product states, uniformly over inputs. This follows by expanding the quadratic form of the correct effect, whose operator norm is at most one.

## The optimal sum measurement for fair bits

The two equal inputs differ in the sign of their symmetric odd component. The two mixed inputs have their odd component in the orthogonal, antisymmetric direction. Use the unit vectors

```math
\begin{aligned}
F&=(|01\rangle+|10\rangle)/\sqrt2,\\
G&=(|10\rangle-|01\rangle)/\sqrt2,\\
u&=c|00\rangle+s|11\rangle,\\
v&=-s|00\rangle+c|11\rangle.
\end{aligned}
```

Choose $`(c,s)=(1,z)/\sqrt{1+z^2}`$, where $`z`$ is the root in $`(0.871,0.872)`$ of

```math
\begin{aligned}
0&=15(1-z^2)-24z\\
&\quad+\sqrt{10}(5-z)\sqrt{1+z^2}.
\end{aligned}
```

The right side changes sign from positive to negative and has negative derivative throughout the interval. This choice will make the upper-bound matrix Hermitian.

Guess sums zero and two on $`m_0=(u+F)/\sqrt2`$ and $`m_2=(u-F)/\sqrt2`$, respectively. Guess one on the complement spanned by $`v,G`$. Denote these projectors by $`M_0,M_2,M_1`$. Define

```math
\begin{aligned}
A&=c+5s,& B&=5c-s,\\
C&=5c+s,& L&=c-5s,\\
T&=\sqrt{10}.
\end{aligned}
```

The two equal inputs each score $`(A+T)^2/72`$. The mixed inputs each score $`(C^2+10)/36`$. Their fair average gives the exact constant

```math
V=\frac{(A+T)^2+2(C^2+10)}{144}.
```

### A bound for all measurements and all mask amplitudes

Let $`Q_j`$ project onto the span of the Walsh vectors $`H^{\otimes2}|y\rangle`$ with $`|y|=j`$. With $`D_*=\mathrm{diag}(1,\sqrt5,\sqrt5,5)`$, the fair prior-weighted ensemble matrices multiplied by 36 are $`R_j=D_*Q_jD_*`$. Write $`[w]=ww^\dagger`$. In our basis these matrices are

```math
\begin{aligned}
R_{0,2}&=\tfrac14[Au+Bv\pm TF],\\
R_1&=\tfrac12[Lu-Cv]+5[G].
\end{aligned}
```

Form $`Y=\sum_jR_jM_j`$. In the ordered basis $`(u,v,F,G)`$, it is block diagonal with even block

```math
\begin{pmatrix}
A(A+T)/4 & -LC/2\\
B(A+T)/4 & C^2/2
\end{pmatrix}
```

and odd block $`\mathrm{diag}(T(A+T)/4,5)`$. The root equation gives $`B(A+T)=-2LC`$, so $`Y`$ is Hermitian. Subtracting $`R_1`$ leaves the diagonal entries

```math
\tfrac14 A(A+T)-\tfrac12 L^2,\;
0,\; \tfrac14 T(A+T),\; 0 .
```

All are nonnegative by the root bracket. Thus $`Y\succeq R_1\succeq0`$. For $`j=0,2`$ we have $`Ym_j=R_jm_j`$ and $`R_j`$ has rank one. Cauchy–Schwarz for the positive matrix $`Y`$ gives

```math
R_j=\frac{(Ym_j)(Ym_j)^\dagger}{m_j^\dagger Ym_j}
\preceq Y .
```

Every measurement therefore scores at most $`\mathrm{Tr}(Y)/36=V`$.

For the converse, change back to the computational basis and set $`Z=D_*^{-1}YD_*^{-1}`$. Then $`Z\succeq Q_j`$ for every sum. For arbitrary nonnegative mask masses $`p_a`$, let $`D=\mathrm{diag}(\sqrt{p_a})`$. The best score for the ensemble $`DQ_jD`$ is at most

```math
\mathrm{Tr}(DZD)=\sum_a g_a p_a,
\qquad g_a=Z_{aa}.
```

This also holds for unnormalized masses. Substitution gives

```math
\begin{aligned}
g_{00}&\simeq2.81134,\\
g_{01}=g_{10}&\simeq1.06933,\\
g_{11}&\simeq0.57025 .
\end{aligned}
```

The bounds $`0.753\lt c\lt0.755`$ and $`0.656\lt s\lt0.658`$ suffice to check $`g_{00}>g_{01}=g_{10}>1>g_{11}`$. In particular, changing a membership bit from one to zero increases this upper bound.

## Making the measurement work on every string

The fair measurement scores only about $`0.72031`$ on a constant string. The recovered bits supply the missing information about the input bias.

Let $`\hat t`$ be the mean of the signs $`(-1)^{x_\ell}`$ as estimated from the $`n-2`$ measured bits. In $`m_0,m_2`$ replace $`F`$ by the unit vector

```math
f_{\hat t}
=\sqrt{1-\hat t^2/16}\,F+(\hat t/4)v.
```

Guess one on the new complement. Add the guessed sum to the measured weight of the remaining string. On the credited events $`\hat t`$ differs from the true full mean $`t`$ by at most $`4/n`$. All effects have bounded derivative for $`|t|\le1`$, so using $`t`$ in the analysis changes success by $`O(1/n)`$. Replacing the uniform distinct pair by independent draws from the string also costs at most $`1/n`$, the probability of a repeated draw.

Put $`h=\sqrt{1-t^2/16}`$. The equal-bit scores are $`(A+Th\pm Bt/4)^2/72`$ for $`00,11`$, respectively. The mixed score is $`(10+C^2h^2)/36`$. With independent draws of mean sign $`t`$, their average $`P(t)`$ satisfies

```math
\begin{aligned}
36P(t)
&=\tfrac{1+t^2}{4}(A+Th)^2\\
&\quad+\tfrac{1+t^2}{64}B^2t^2\\
&\quad+\tfrac{Bt^2}{4}(A+Th)\\
&\quad+\tfrac{1-t^2}{2}(10+C^2h^2).
\end{aligned}
```

Using $`h\ge1-t^2/16`$ and $`h^2=1-t^2/16`$, we obtain $`36(P(t)-V)\ge t^2 J`$ with

```math
\begin{aligned}
J&=\frac{(A+T)^2}{4}-\frac{(A+T)T}{16}\\
&\quad+\frac{B(A+15T/16)}4\\
&\quad-\frac{10+C^2}{2}-\frac{C^2}{32}.
\end{aligned}
```

The bounds $`4.03\lt A\lt4.05`$, $`B>3.10`$ and $`C\lt4.44`$ give $`J>1`$. Thus the fair case minimizes this decoder's limiting success. Including all finite errors proves $`P_{\mathrm{wc}}\ge V-O(n^{-1})`$.

## Why arbitrary probes obey the same bound

Average over fair strings and a uniform erased pair. Purify the probe and expand it over ordered tuples of port basis labels, allowing arbitrary ancilla vectors. Call a tuple near if its full mask satisfies $`\big||S|-n/2\big|\le n^{3/4}`$ and far otherwise. We bound the two normalized components separately, omitting any zero component. We will account for their interference at the end.

### Far masks have small success even with every port returned

Use the [Fourier mask reduction](converse.md). Before any loss, different full masks occupy orthogonal subspaces. The normalized far output is isometric to

```math
\sum_S\sqrt{p_S}\,\chi_S(x)|S\rangle .
```

Put $`D=\mathrm{diag}(\sqrt{p_S})`$ and $`W=\sum_\ell(I-X_\ell)/2`$, where $`X_\ell,Y_\ell`$ denote single-qubit Pauli operators. The Walsh vector $`H^{\otimes n}|x\rangle`$ has $`W`$ eigenvalue $`|x|`$. Hence the ensemble matrix at weight $`w`$, including its fair-string prior, is $`D\mathbf 1_{W=w}D`$.

For any measurement $`\{E_w\}`$, the operator $`\sum_w e^{-iw\theta}E_w`$ has norm at most one. It is the compression of a diagonal unitary by the isometry $`\psi\mapsto\bigoplus_w\sqrt{E_w}\psi`$. Fourier inversion of the spectral projector and trace-norm duality now give

```math
P_{\mathrm{far}}\le
\frac1{2\pi}\int_0^{2\pi}
\|D e^{i\theta W}D\|_1\,d\theta .
```

Set $`U=e^{i\theta W}`$ and $`b=n^{3/4}|\sin\theta|`$. Measure $`\sum_\ell Y_\ell`$ on $`|S\rangle`$ and on $`U|S\rangle`$. The rotation factors over the qubits, so each measurement sums independent signs. The initial mean is zero. After rotation the mean has magnitude

```math
\big|n-2|S|\big|\,|\sin\theta|\ge2b.
```

Let $`P`$ project onto outcomes in $`[-b,b]`$. Hoeffding's inequality applied to each mask and averaged with weights $`p_S`$ gives

```math
\|(I-P)D\|_2^2,\;\|PUD\|_2^2
\le2e^{-b^2/(2n)},
```

where $`\|\cdot\|_2`$ is the Hilbert–Schmidt norm. Insert $`P+(I-P)`$ between $`D`$ and $`U`$. Since $`\|D\|_2=\|UD\|_2=1`$, Cauchy–Schwarz gives

```math
\begin{aligned}
\|DUD\|_1
&\le\|PUD\|_2+\|(I-P)D\|_2\\
&\le2\sqrt2\,e^{-b^2/(4n)}.
\end{aligned}
```

Its angular mean is $`O(n^{-1/4})`$ by $`\sin\theta\ge2\theta/\pi`$ on $`[0,\pi/2]`$ and symmetry. Returning erased ports can only help, so this bound also holds after erasure.

### A near mask forces one marked port per odd address

Expand the partial trace in the lost port basis. Give their labels to the receiver for an upper bound. When the two letters are minus at distinct addresses $`i,j`$, also reveal all input bits outside these addresses. The unknown bits remain fair and independent since the branch probability is input independent.

Within a fixed branch, different tuples have orthogonal survivors. Group the tuple amplitudes by the four full membership patterns of $`i,j`$ in $`S`$. The known signs from the other bits can be removed. The remaining signs are precisely the two-bit Walsh characters. For each pattern, its mass is the sum of the squared norms of its tuple amplitudes. Taking the square roots of these masses as the diagonal of $`D`$ gives the ensemble $`DQ_wD`$ for the unknown sum $`w`$. The bound assigns each tuple a coefficient $`g_{ab}`$ for its two membership bits $`a,b`$.

Now mark **one minus port per odd address** in each tuple. This produces exactly $`k=|S|`$ marks. For distinct lost minus addresses, the mark of each lost port is bounded by its membership bit. Replacing the membership bits by the marks can therefore only increase the coefficient. For a repeated address or a plus loss, at most one lost port is marked. Its pair coefficient is then at least one, enough to cover even perfect success on that branch.

For any fixed tuple the uniform pair has two, one or zero marks according to sampling without replacement. Its mean coefficient is

```math
\begin{aligned}
&g_{11}\frac{k(k-1)}{q(q-1)}
+g_{01}\frac{2k(q-k)}{q(q-1)}\\
&\qquad{}+g_{00}\frac{(q-k)(q-k-1)}{q(q-1)}.
\end{aligned}
```

Every near tuple has $`k/q=5/6+O(n^{-1/4})`$. The mean coefficient is therefore within $`O(n^{-1/4})`$ of

```math
\frac{25g_{11}+10g_{01}+g_{00}}{36}
=\frac{\mathrm{Tr}(Y)}{36}=V .
```

This proves $`P_{\mathrm{near}}\le V+O(n^{-1/4})`$ uniformly over the probe.

### Combining the two components

Let $`a`$ be the squared norm of the near component. Pull the correct-output effect for each input and pair back to the intact ports. Apply its positive square root to the two components and take the direct sum over inputs and pairs with the square roots of their prior weights. The squared norm of the resulting sum is the actual success probability. The triangle inequality and Cauchy–Schwarz bound it by

```math
\begin{aligned}
&\left(\sqrt{aP_{\mathrm{near}}}
+\sqrt{(1-a)P_{\mathrm{far}}}\right)^2\\
&\qquad\le P_{\mathrm{near}}+P_{\mathrm{far}}\\
&\qquad\le V+O(n^{-1/4}).
\end{aligned}
```

The split thus allows arbitrary coherence between the two parts. This finishes the upper bound on $`P_{\mathrm{av}}`$.

## If the decoder must recover the whole string

The [comparison with whole-string recovery](count-readout-advantage.md) also has a sharp answer under two losses. For four separate outcomes the two-bit Walsh projectors have the form $`rr^\dagger/4`$ for sign vectors $`r`$. Write $`d=(1,\sqrt5,\sqrt5,5)`$. Weighted Cauchy–Schwarz gives a common diagonal upper bound with entries

```math
g'_a=\frac{\sum_b d_b}{4d_a}.
```

Indeed $`|r^\dagger v|^2\le(\sum_b d_b)\sum_a |v_a|^2/d_a`$. The coefficients satisfy $`g'_{00}>g'_{01}=g'_{10}>1>g'_{11}`$, so the same marking argument applies. The far bound holds because a correct string gives a correct count. The resulting limiting upper bound is

```math
\frac{(\sum_a d_a)^2}{144}
=\left(\frac{3+\sqrt5}{6}\right)^2 .
```

Separate Walsh measurements attain it on every input in the limit. Each ideal bit is read correctly with probability $`p=(3+\sqrt5)/6`$. For the count, adding those guesses also succeeds when two errors cancel on mixed bits. With fair bits this gives $`p^2+(1-p)^2/2`$. The joint measurement improves further.

| Task in the limiting two-bit experiment | Success |
|---|---:|
| Both bits correct, optimal | 0.7615668851 |
| Sum of separate Walsh guesses, fair bits | 0.7696723315 |
| Joint sum, fair bits and bias-adjusted worst case | 0.7711374640 |

See the [verification guide](../verification/README.md) for finite checks. The limits above concern two immediate whole-port losses at the stated budget.
