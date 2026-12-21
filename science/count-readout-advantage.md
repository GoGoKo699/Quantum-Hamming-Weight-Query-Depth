# Count recovery can beat whole-string recovery

The whole-string interrogation protocol provides a lower bound for **exact Hamming-weight recovery**, but its probability of recovering the full string is not an upper bound on its probability of recovering the weight. The difference persists in the square-root critical window for the uniform prior. A mixture with a separate readout for near-extreme weights also gives a strict worst-input improvement over whole-string recovery.

## Exact whole-string benchmark

The exact optimal whole-string probability is already established by [Copeland and Pommersheim, *Quantum query complexity of symmetric oracle problems*](https://doi.org/10.22331/q-2021-03-07-403), Section 7.3. The short direct argument below specializes that benchmark to the present one-layer model; the benchmark itself is not a new claim.

Write $`B_{n,q}=\sum_{s=0}^{q}\binom ns`$ and $`P_{n,q}=2^{-n}B_{n,q}`$, with $`0\le q\le n`$. By the mask reduction, any one-layer probe is equivalent to

```math
|\psi_x\rangle=\sum_{|S|\le q}\sqrt{p_S}(-1)^{x\cdot S}|S\rangle.
```

Here $`x`$ is uniform and the sum is on the accessible masks. Consider decoding the **entire string** $`x`$. By averaging a candidate POVM over translations $`x\mapsto x\oplus a`$ and relabelling outcomes, we may assume $`M_x=U_x M_0 U_x^\dagger`$, with $`U_x|S\rangle=(-1)^{x\cdot S}|S\rangle`$. Completeness and character orthogonality imply that every diagonal entry of $`M_0`$ in the mask basis is $`2^{-n}`$. Positivity bounds the absolute value of each off-diagonal entry by $`2^{-n}`$. Thus average full-string success satisfies

```math
\langle\psi_0|M_0|\psi_0\rangle
\le 2^{-n}\left(\sum_S\sqrt{p_S}\right)^2
\le P_{n,q}.
```

Van Dam's uniform-mask probe and Walsh–Hadamard readout attain $`P_{n,q}`$ for every input. Consequently $`P_{n,q}`$ is also the optimal worst-input full-string success. This establishes the benchmark directly in the charged one-layer bit-oracle model.

## Exact count-readout formula

Use that same probe, but report the weight of the measured string $`y`$. Let $`f(s)=\mathbf 1_{|s|\le q}`$, and use the normalized Boolean Fourier transform

```math
\widehat f(e)=2^{-n}\sum_s f(s)(-1)^{e\cdot s}.
```

The distribution of $`e=x\oplus y`$ is independent of $`x`$ and satisfies $`\Pr(e)=\widehat f(e)^2/P_{n,q}`$. This follows by applying the final Walsh–Hadamard transform to the uniform superposition of the accessible masks. Conditional on any error of Hamming weight $`d`$, the weight of a uniformly distributed $`x`$ is preserved precisely when half of those $`d`$ bits were ones. The conditional success probability is therefore

```math
h_d=\begin{cases}
\binom d{d/2}2^{-d},&d\text{ even},\\
0,&d\text{ odd}.
\end{cases}
```

Define $`W_d=\sum_{|e|=d}\widehat f(e)^2/P_{n,q}`$. Parseval implies $`\sum_dW_d=1`$, and $`W_0=P_{n,q}`$. The exact uniform-input count success of this decoder is

```math
A_{n,q}=\sum_{d=0}^n W_d h_d.
```

## Critical-window limit

Suppose $`q=n/2+c\sqrt n+o(\sqrt n)`$ with fixed $`c\ge0`$, and put $`a=2c`$, $`P=\Phi(a)`$, where $`\Phi`$ is the standard normal CDF. Then $`P_{n,q}\to P`$. The finite formula above has a convenient continuous limit:

```math
\lim_{n\to\infty}A_{n,q}
=\frac{1}{2\pi P}\int_0^{2\pi}\Phi_2(a,a;\cos\theta)\,d\theta,
```

where $`\Phi_2(u,v;\rho)`$ is the CDF of a pair of standard normals with correlation $`\rho`$.

To prove this, use the identity $`h_d=(2\pi)^{-1}\int_0^{2\pi}(\cos\theta)^d\,d\theta`$. For a fixed $`\rho\in[-1,1]`$, let $`(s_i,t_i)`$ be independent across coordinates, with both bits uniform and $`\mathbb E[(-1)^{s_i+t_i}]=\rho`$. Character orthogonality gives

```math
\mathbb E[f(s)f(t)]=\sum_e \widehat f(e)^2\rho^{|e|}.
```

Consequently $`A_{n,q}=\mathbb E_\Theta\mathbb E[f(s)f(t)]/P_{n,q}`$ when $`\rho=\cos\Theta`$ and $`\Theta`$ is uniform on $`[0,2\pi]`$. The bivariate central limit theorem applies at each fixed $`\theta`$ with $`|\cos\theta|\lt1`$; the two exceptional correlation values have zero angular measure. Dominated convergence gives the integral.

The limit has a simple geometric interpretation. Take $`G,H`$ independent standard normals and $`R=\sqrt{G^2+H^2}`$, so $`R`$ has density $`r e^{-r^2/2}`$ for $`r\ge0`$. The two projections $`G`$ and $`G\cos\Theta+H\sin\Theta`$ have independent uniform angles conditional on $`R`$. The fraction of angles for which a projection is at most $`a`$ is

```math
u_a(r)=\begin{cases}
1,&0\le r\le a,\\
1-\pi^{-1}\arccos(a/r),&r\gt a.
\end{cases}
```

In particular $`\mathbb E[u_a(R)]=P`$. The limit is equivalently

```math
A(c)=\frac{\mathbb E[u_a(R)^2]}{\mathbb E[u_a(R)]}
=P+\frac{\mathrm{Var}(u_a(R))}{P}.
```

At $`c=0`$, $`u_0(r)=1/2`$ almost surely, and $`A(0)=1/2`$. For every fixed finite $`c\gt0`$, $`u_a(R)`$ is nonconstant, so **$`A(c)\gt\Phi(2c)`$**. Thus exact count recovery with the uniform prior can strictly exceed the optimal whole-string recovery probability at the same query count, even though both exhibit the square-root threshold.

## Explicit contribution from two-bit errors

Let $`X\sim\mathrm{Bin}(n-2,1/2)`$. By splitting the mask into the two marked coordinates and the rest, every weight-two Fourier coefficient satisfies

```math
\widehat f(e)=\frac14[\Pr(X=q)-\Pr(X=q-1)],\qquad |e|=2.
```

In the critical window, the local central limit theorem and the exact adjacent binomial ratio $`\Pr(X=q-1)/\Pr(X=q)=q/(n-1-q)`$ give

```math
\widehat f(e)=-\frac{2c\phi(2c)}{n}+o(n^{-1}),
```

where $`\phi`$ is the standard normal density. Since $`h_2=1/2`$, these two-bit errors alone prove the lower bound

```math
A(c)\ge\Phi(2c)+\frac{c^2\phi(2c)^2}{\Phi(2c)}.
```

This makes the positive difference explicit without evaluating the full angular integral.

As an illustration, numerical quadrature of the proven integral gives $`A(c)=2/3`$ near $`c=0.18605`$, whereas the whole-string limiting curve reaches $`2/3`$ at $`c=\Phi^{-1}(2/3)/2\approx0.21536`$. These are numerical evaluations of **achievable** coefficients; the first value is not claimed to be the optimal count coefficient. The strict improvement itself is analytical: continuity and $`A(\Phi^{-1}(p)/2)\gt p`$ imply an achievable coefficient strictly smaller than $`\Phi^{-1}(p)/2`$ for each fixed $`p\in(1/2,1)`$.

## A strictly improved worst-input coefficient

The single uniform-mask decoder has success exactly $`P_{n,q}`$ for $`x=0^n`$ and $`x=1^n`$, so $`A(c)`$ does not by itself improve the worst-input coefficient. However, a mixture of two one-layer strategies gives a **strict** worst-input improvement for every fixed $`c\gt0`$.

### Interior weights

For a fixed input of weight $`k`$, the locations of a weight-two string error are uniform over unordered pairs. The weight is preserved when one flipped site was a one and the other a zero. The uniform-mask decoder therefore succeeds with probability at least

```math
P_{n,q}+W_2\frac{2k(n-k)}{n(n-1)},
\qquad
W_2\longrightarrow w=\frac{2c^2\phi(2c)^2}{P}\gt0.
```

For fixed $`\epsilon\in(0,1/2)`$ the success has uniform limiting lower bound $`P+\delta`$ on the interior region $`\epsilon\le k/n\le1-\epsilon`$, where $`\delta=2\epsilon(1-\epsilon)w`$.

### Near either extreme

Choose a constant $`b\gt0`$ and let $`r_n=1/2-b/\sqrt n`$ for sufficiently large $`n`$. Use $`m=\lceil\log n\rceil`$ query ports to sample independent uniform random addresses, with replacement, by ordinary bit queries. Use the remaining $`q'=q-m`$ ports to query a coherent mask prepared with Bernoulli-product squared amplitudes of parameter $`r_n`$, restricted to $`|S|\le q'`$. All $`q`$ ports are queried simultaneously, including any padding; the coherent preparation does not depend on the sample results.

The biased preparation uses the same conditional rotations as in [parallel preparation](parallel-upper.md#explicit-preparation-without-a-loading-oracle). For $`\ell`$ remaining bits and capacity $`h`$, replace the counting recurrence by $`G(\ell,h)=(1-r_n)G(\ell-1,h)+r_n G(\ell-1,h-1)`$, where $`G(0,h)=1`$ for $`h\ge0`$ and $`G(\ell,h)=0`$ for $`h\lt0`$. The two squared rotation amplitudes are the two summands divided by $`G(\ell,h)`$, which telescope to the normalized truncated Bernoulli probability. Use the same reversible listing and unlisting on $`q'`$ coherent ports. No oracle call occurs after this layer.

The normalized mask state after the query is the truncation of the product

```math
\bigotimes_{i=1}^n |u_{x_i}\rangle,\qquad
|u_a\rangle=\sqrt{1-r_n}|0\rangle+(-1)^a\sqrt{r_n}|1\rangle.
```

The retained probability before normalization is $`T_n=\Pr[\mathrm{Bin}(n,r_n)\le q']`$, independent of $`x`$. The trace distance (half the trace norm of the density-operator difference) from the untruncated product state is $`\sqrt{1-T_n}`$. Because $`m=o(\sqrt n)`$, the binomial central limit theorem gives

```math
\sqrt{1-T_n}\longrightarrow\sqrt{1-\Phi(2(c+b))}.
```

For $`k/n\le\epsilon`$ or $`k/n\ge1-\epsilon`$, the sample majority identifies the true majority bit value $`a`$ with probability $`1-o(1)`$ uniformly by Chebyshev's inequality and the fixed margin from $`1/2`$. Measure each mask qubit in the basis consisting of $`|u_a\rangle`$ and its orthogonal complement. This readout choice is made **after** the simultaneous oracle layer. Regard the orthogonal outcome as a minority bit and report the inferred weight.

In the untruncated product model with correct majority choice, no majority bit is falsely declared a minority, and each actual minority bit is detected with probability

```math
1-|\langle u_0|u_1\rangle|^2=1-(1-2r_n)^2=1-4b^2/n.
```

Thus all minority bits are detected with probability at least $`1-4b^2\epsilon`$ by a union bound. The actual success differs from its untruncated value by at most the trace distance; the classical sample state is independent of the mask state at fixed $`x`$. Uniformly in the extreme regions the strategy has limiting lower bound

```math
L=1-4b^2\epsilon-\sqrt{1-\Phi(2(c+b))}.
```

Choose $`b`$ sufficiently large that the square-root term is less than $`(1-P)/4`$, and then choose fixed $`\epsilon`$ sufficiently small that $`4b^2\epsilon\lt(1-P)/4`$ and $`\epsilon\lt1/2`$. We obtain $`L\gt P`$ and preserve $`\delta\gt0`$.

### Mixture and consequence

Before the parallel queries, use the extreme-region strategy with probability $`\eta=\delta/(L+\delta)`$ and the original uniform-mask count strategy otherwise, retaining the choice for decoding. The limiting lower bound on extremes is $`P+\eta(L-P)`$, and on interior weights is $`(1-\eta)(P+\delta)`$, even if the extreme-region strategy there never succeeds. With this choice of $`\eta`$, both bounds equal

```math
P+\frac{\delta(L-P)}{L+\delta}\gt P.
```

The uniformity of the separate bounds proves that the liminf of worst-input exact count success is strictly above the optimal whole-string limit $`\Phi(2c)`$ for every fixed $`c\gt0`$.

For any target $`p\in(1/2,1)`$ choose $`c_0=\Phi^{-1}(p)/2`$. Hold the selected $`b,\epsilon`$ fixed in a neighborhood of $`c_0`$, where the limiting lower bounds are continuous and $`L\gt P`$. Their uniform worst-input bound strictly exceeds $`p`$ at $`c_0`$, so there exists a smaller coefficient $`c\in(0,c_0)`$ attaining success above $`p`$ for all sufficiently large $`n`$. This is an analytical strict improvement, not the optimal worst-input coefficient or a closed worst-input limiting curve. The subcritical converse is unchanged: the positive interior gap depends on $`c\gt0`$ and vanishes at $`c=0`$.

The underlying interrogation construction is due to Wim van Dam, [Quantum Oracle Interrogation: Getting All Information for Almost Half the Price](https://arxiv.org/abs/quant-ph/9805006) (1998). All results here concern the distinct count-output criterion, with the same charged oracle and one-layer access.
