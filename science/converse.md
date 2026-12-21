# One-layer converse

This proof allows every joint input state, every reference dimension, and every joint POVM in the [model](model.md). It bounds uniform-input **average** success; the worst-input optimum is therefore no larger.

## 1. Fourier masks

Expand a pure probe (purifying if necessary) in the simultaneous eigenbasis of the phase-bit oracle ports. A branch has eigenvalue $`\chi_S(x)=(-1)^{\sum_{i\in S}x_i}`$, where $`S`$ is the set of active addresses appearing an odd number of times. Different masks belong to orthogonal subspaces, and $`|S|\le q`$. A fixed isometry identifies the post-query state with

```math
|\psi_x\rangle=\sum_{|S|\le q}\sqrt{p_S}\,\chi_S(x)|S\rangle,
\qquad p_S\ge0,\quad \sum_S p_S=1.
```

Only the span of the orthogonal branch vectors matters for measurement. Conversely every such probe is realizable: list the selected addresses into the ports coherently, pad the unused ports with the idle answer sector, call the ports in parallel and unlist.

Uniform input and weight recovery are invariant under coordinate permutations. Randomly permuting coordinates of the preparation and relabeling the decoder preserves average success. Retain the random permutation coherently in an auxiliary register; reading that register realizes the randomized decoder. Its mask probabilities are the permutation averages. Thus it suffices to consider $`p_S=p_{|S|}`$, where $`p_t`$ denotes a probability **per mask**, not a probability of its entire layer. The same symmetrization cannot decrease the worst-input success.

## 2. Spin sectors

Regard the masks as computational-basis strings of an incidence register of $`n`$ qubits. Let $`D=\mathrm{diag}(\sqrt{p_S})`$, and denote by $`J_a=\sum_{i=1}^n\sigma_a^{(i)}/2`$ the total spin component. Since $`H^{\otimes n}|x\rangle=2^{-n/2}\sum_S\chi_S(x)|S\rangle`$, the unnormalized state for the weight output $`k`$ under the uniform input prior is

```math
\tau_k=2^{-n}\sum_{|x|=k}|\psi_x\rangle\langle\psi_x|
      =D\,\Pi^{J_x}_{n/2-k}\,D.
```

Here $`\Pi^{J_x}_m`$ projects onto the indicated eigenvalue of $`J_x`$. All three spin operators decompose into the standard spin-$`j`$ irreducible spaces $`V_j`$ with multiplicities $`d_j`$:

```math
(\mathbb C^2)^{\otimes n}=
\bigoplus_{j=n/2,n/2-1,\ldots}V_j\otimes\mathbb C^{d_j},
\qquad
d_j=\binom n{n/2-j}-\binom n{n/2-j-1}.
```

The spin values stop at zero or one half. A binomial coefficient with negative lower index is zero. To see the multiplicity formula, the dimension of each $`J_z=z`$ subspace is $`\binom n{n/2-z}`$, while every spin $`j\ge |z|`$ supplies one magnetic state per copy of its representation. Subtracting two consecutive magnetic dimensions gives the multiplicity.

By permutation symmetry the diagonal $`D`$ is a function of $`J_z`$. In sector $`j`$, it is $`D_j\otimes I_{d_j}`$. Denote by $`|j,m_x\rangle`$ the $`J_x`$-eigenket of eigenvalue $`m`$ in $`V_j`$. The projected ensemble state is $`D_j|j,m_x\rangle\langle j,m_x|D_j\otimes I_{d_j}`$ when $`m=n/2-k`$ lies in the sector, and zero otherwise. Pinching the measurement into these sectors and tracing out the maximally mixed multiplicity factor is lossless.

For $`q\ge n/2`$, put $`g=q-n/2`$ and $`P_j=\mathbf 1_{J_z\ge-g}`$. The probe obeys $`D_j=P_jD_j`$. Sector $`j`$ has probability $`w_j=d_j\,\mathrm{Tr}D_j^2`$, with $`\sum_jw_j=1`$. For a sector of nonzero probability, define the conditional ensemble vectors (including their prior weights):

```math
v_m=\frac{D_j|j,m_x\rangle}{\sqrt{\mathrm{Tr}D_j^2}},
\qquad -j\le m\le j.
```

Their squared norms sum to one.

## 3. Measurement inequality

Any POVM $`\{E_m\}`$ in this sector has conditional success $`\sum_m s_m`$, where

```math
\begin{aligned}
s_m&=\langle v_m|E_m|v_m\rangle,&
a_m&=\frac{\mathrm{Tr}(E_mD_j^2)}{\mathrm{Tr}D_j^2},\\
b_m&=\|v_m\|^2,&
\lambda_m&=\|P_j|j,m_x\rangle\|^2 .
\end{aligned}
```

Both $`a_m`$ and $`b_m`$ are probability distributions. The matrix $`D_jE_mD_j`$ is positive and supported on $`P_j`$, so its operator norm is at most its trace. Also $`E_m\le I`$. It follows that

```math
s_m\le \lambda_m a_m,\qquad s_m\le b_m.
```

Rotation by $`\pi`$ about the $`x`$ axis leaves $`|j,m_x\rangle`$ invariant up to phase and reverses $`J_z`$. With $`M_z`$ its measurement outcome in that state,

```math
\lambda_m=\frac{1+\Pr_{j,m_x}(|M_z|\le g)}{2}.
```

This interval identity includes both lattice parities and its endpoints.

## 4. Uniform transverse-spin limits

For fixed positive integer $`r`$, in the $`J_z`$ basis $`J_x=(J_++J_-)/2`$. The normalized single-step raising or lowering coefficient is

```math
\frac{\sqrt{j(j+1)-m(m\pm1)}}{j}.
```

In a diagonal element of a fixed power, only paths returning to their starting magnetic label survive. Thus odd moments vanish, and the even power $`2r`$ has $`\binom{2r}{r}`$ balanced raise-lower paths. Along a legal path of this fixed length, each squared step factor differs from $`1-(m/j)^2`$ by $`O_r(1/j)`$ uniformly in the initial $`m`$. Each step therefore differs by $`O_r(j^{-1/2})`$ from its limiting factor; the products have uniform error tending to zero. If a path is illegal, its start is within $`2r`$ of a boundary, where the proposed limiting product is itself tending to zero. Hence

```math
\langle j,m_z|(J_x/j)^{2r}|j,m_z\rangle
=
\frac{\binom{2r}r}{4^r}
\left(1-\frac{m^2}{j^2}\right)^r+o_r(1)
```

uniformly in $`m`$ as $`j\to\infty`$. The same holds with the axes exchanged.

These are the moments of $`\sqrt{1-u^2}\cos\Theta`$, with $`u=m/j`$ and $`\Theta`$ uniform on $`[0,2\pi]`$. All the rescaled variables live on $`[-1,1]`$. By polynomial approximation of continuous functions, along any sequence with $`j\to\infty`$ and $`m/j\to u`$ the transverse measurement distributions converge weakly to this law. The limit is an arcsine density on its nonzero-radius interval, and a point mass at zero if $`|u|=1`$. Compactness of $`[-1,1]`$ upgrades the following statements to uniform bounds by subsequence contradiction.

- For fixed $`\alpha\in(0,1)`$, among labels $`|m|\le\alpha j`$ the limiting radius is at least $`\sqrt{1-\alpha^2}`$. If $`g/j\to0`$, the central-band probability $`\Pr_{j,m_x}(|M_z|\le g)`$ tends uniformly to zero. Every such limiting law has no atom at zero.
- Uniformly over *all* initial $`J_z`$ eigenlabels, the probability $`\Pr_{j,m_z}(|M_x|>\alpha j)`$ has limsup at most $`(2/\pi)\arccos\alpha`$. The limiting radius cannot exceed one, and the two thresholds $`\pm\alpha`$ have no atoms in any limiting law.

Here weak convergence at shrinking bands is used only via containment in a fixed arbitrarily small neighborhood, not by assuming a local limit theorem.

## 5. Conditional success for large spin

Call labels with $`|m|\le\alpha j`$ good. When $`j\to\infty`$ and $`g/j\to0`$ their factors satisfy $`\lambda_m\le\tfrac12+o(1)`$ uniformly. Since $`D_j^2`$ is diagonal in the $`J_z`$ basis, the total bad prior $`\sum_{|m|>\alpha j}b_m`$ is a convex combination of the transverse tail probabilities from Step 4. Its limsup is at most $`B=(2/\pi)\arccos\alpha`$.

In general, if good factors are bounded by $`\lambda`$ and the bad prior by $`B`$, set $`A=\sum_{\mathrm{bad}} a_m`$. Summing the measurement inequalities gives

```math
\sum_m s_m\le\lambda(1-A)+\min(A,B)
            \le\lambda+(1-\lambda)B.
```

The second inequality follows by treating $`A\le B`$ and $`A\ge B`$. Taking the large-spin limit first and then $`\alpha\uparrow1`$, conditional optimal success has limsup at most one half for $`g/j\to0`$. These estimates do not depend on the diagonals of $`D_j`$.

## 6. Small spin cannot carry appreciable probability

For any mask layer with magnetic number $`z=n/2-|S|`$, its fraction in sectors of spin at most $`J`$ is zero if $`|z|>J`$. Otherwise, summing the multiplicities telescopes:

```math
\frac{\sum_{|z|\le j\le J}d_j}{\binom n{n/2-z}}
=1-\frac{\binom n{n/2-J-1}}{\binom n{n/2-z}}
\le 1-\frac{\binom n{n/2-J-1}}{\binom n{\lfloor n/2\rfloor}}.
```

Round $`J`$ to the admissible spin lattice. This uniform bound also controls the small-spin probability for every symmetric probe. If $`J=o(\sqrt n)`$, elementary ratios of consecutive binomial coefficients show that the right side is $`O((J+1)^2/n)`$.

For budgets $`q=\lceil n/2\rceil+o(\sqrt n)`$ at or above $`\lceil n/2\rceil`$, choose a sequence $`J\to\infty`$ with $`g/J\to0`$ and $`J/\sqrt n\to0`$, for example a rounded geometric mean of $`\max(1,g)`$ and $`\sqrt n`$. Sectors of spin at most $`J`$ then have total mass tending to zero; all larger sectors satisfy the uniform large-spin bound of Step 5. This proves

```math
\limsup_{n\to\infty} P_{\mathrm{av}}(n,q)\le\frac12.
```

The [parallel interrogation construction](parallel-upper.md) attains success at least one half minus a vanishing term on every input. Thus both success optima tend to one half in this subcritical overhead regime. In particular, if a fixed success strictly above one half were attainable with overhead ratio $`(q-n/2)/\sqrt n`$ tending to zero along a subsequence, the converse would be contradicted. Monotonicity covers budgets below the half-input threshold by padding them to it.

Together with the inherited one-layer upper bound, this yields the claimed additive square-root order. The [critical-window account](critical-window.md) also gives an explicit positive overhead coefficient for target two thirds.

