# Bounds in the square-root query window

The [subcritical converse](converse.md) gives an order law. The same spin argument bounds success when $`g=q-n/2`$ is of order $`\sqrt n`$ and yields explicit constants, without claiming the optimal critical-window curve.

## A window upper bound

Fix $`c\ge0`$, and suppose $`q=n/2+c\sqrt n+o(\sqrt n)`$ with $`g\ge0`$. Fix a positive $`\delta`$ and $`\alpha\in(0,1)`$, independent of $`n`$. Define

```math
\lambda=\frac12+\frac1\pi
\arcsin\min\left\{1,\frac{c}{\delta\sqrt{1-\alpha^2}}\right\},
\qquad
B=\frac2\pi\arccos\alpha.
```

Then

```math
\limsup_{n\to\infty}P_{\mathrm{av}}(n,q)
\le 1-e^{-2\delta^2}(1-\lambda)(1-B).
```

The same upper bound applies to $`P_{\mathrm{wc}}`$. One may minimize the right side over any fixed choices of $`\delta`$ and $`\alpha`$; no optimizing choice is needed for validity.

**Proof.** Choose $`J`$ by rounding $`\delta\sqrt n`$ to the admissible spin lattice. In the small-spin estimate from the converse, the binomial ratio tends to $`e^{-2\delta^2}`$. In detail, let $`r=\lfloor n/2\rfloor`$ and $`\ell=r-(n/2-J-1)`$; then $`\ell=\delta\sqrt n+O(1)`$. The ratio is

```math
\frac{\binom n{r-\ell}}{\binom n r}
=\prod_{i=1}^{\ell}\frac{r-i+1}{n-r+i}.
```

Expanding the logarithms uniformly for $`\ell=O(\sqrt n)`$ gives $`-2\ell^2/n+O(\ell/n+\ell^3/n^2)`$. The leading log of the $`i`$-th factor is minus $`2(2i-1+n-2r)/n`$, and the sum of the remaining terms is $`O(\ell^3/n^2+\ell/n^2)`$. The total small-spin probability is therefore at most $`1-e^{-2\delta^2}+o(1)`$.

For larger spins $`j\ge J`$, the normalized central-band half-width satisfies $`g/j\le c/\delta+o(1)`$. By the uniform transverse-spin weak limits, for good labels $`|m|\le\alpha j`$ the normalized transverse component has limiting arcsine radius at least $`\sqrt{1-\alpha^2}`$. Its central-band mass has limsup at most

```math
\frac2\pi\arcsin\min\left\{1,\frac{c}{\delta\sqrt{1-\alpha^2}}\right\}.
```

For any subsequence, extract a further subsequence of $`m/j`$ converging in the good-label interval; the limiting radius is positive and the law has no atoms at band endpoints. This proves the bound uniformly, including a band width equal to the radius, or zero. The projection factors are at most $`\lambda+o(1)`$. The total bad prior is at most $`B+o(1)`$ as in the converse; its tail thresholds are nonzero. Hence the conditional success on all larger sectors is at most $`\lambda+(1-\lambda)B+o(1)`$. Giving the small sectors success one proves the stated upper bound.

## Sharper Gaussian upper envelope

Keep the spin average rather than discarding all small-spin sectors. For any fixed $`\beta\in(0,1)`$ write $`B=(2/\pi)\arcsin\beta`$. Under the same square-root-window assumption,

```math
\limsup_{n\to\infty}P_{\mathrm{av}}(n,q)
\le \inf_{0\lt\beta\lt1}\left\{
B+(1-B)\Phi(2c/\beta)\right\}.
```

**Proof.** Set $`\alpha=\sqrt{1-\beta^2}`$ and use the good and bad output labels from the preceding argument. For all spins $`j\ge\delta\sqrt n`$, uniformly in the allowed mask amplitudes, the projection mass of a good label is at most

```math
\lambda_j=\frac12+\frac1\pi\arcsin\min\left\{1,\frac{g}{j\beta}\right\}
```

up to a term tending to zero. Indeed any countersequence has a subsequence along which both the magnetic number divided by $`j`$ and the central half-width $`g/j`$ converge. Its limiting transverse law is arcsine with radius at least $`\beta`$ and has no atoms at the interval endpoints. A second application of this subsequence argument gives total bad-label prior at most $`B+o(1)`$ uniformly: a possibly degenerate arcsine law has an atom only at zero, not at the nonzero tail thresholds $`\pm\alpha`$. As in the preceding proof, the good contribution is at most $`\lambda_j(1-a_{\rm bad})+o(1)`$, while the bad contribution is at most the smaller of $`a_{\rm bad}`$ and $`B+o(1)`$, where $`a_{\rm bad}`$ is the total trace weight of bad labels. Maximizing over that trace weight gives $`B+(1-B)\lambda_j+o(1)`$.

Conditioned on a mask size $`t`$, the spin variable $`J`$ has probabilities $`d_j/\binom nt`$ for $`j\ge |n/2-t|`$, and zero otherwise. For a cutoff $`J_0`$ on the spin lattice, the multiplicity telescope gives

```math
\Pr(J\ge J_0\mid t)=\begin{cases}
1,&J_0\le |n/2-t|,\\
\displaystyle\frac{\binom n{n/2-J_0}}{\binom nt},&J_0\gt|n/2-t|.
\end{cases}
```

The central mask size $`t_*=\lfloor n/2\rfloor`$ maximizes the denominator, so the conditional spin law at every other size stochastically dominates the central-mask law (its upper-tail probabilities are at least as large). This also holds for any mixture over mask sizes. Since $`\lambda_j`$ decreases with $`j`$ (define its value at zero to be one), its average is no larger than under the central-mask law. Spins below $`\delta\sqrt n`$ have probability at most $`1-e^{-2\delta^2}+o(1)`$, and may be bounded by success one at a cost vanishing as $`\delta\downarrow0`$.

By the binomial-ratio estimate above, the central-mask law of $`J/\sqrt n`$ tends to a Rayleigh variable $`R`$ with tail $`\Pr(R\ge r)=e^{-2r^2}`$. The bounded central-band function then gives

```math
\frac12+\frac1\pi\mathbb E\arcsin\min\left\{1,\frac{c}{\beta R}\right\}=\Phi(2c/\beta).
```

For the identity, let an independent polar angle be uniform on a full circle. The horizontal component of a vector of radius $`R`$ and that angle is a centered normal with variance $`1/4`$. Conditional on the radius, the probability that its magnitude is at most $`c/\beta`$ is $`(2/\pi)\arcsin\min\{1,c/(\beta R)\}`$. Averaging gives the displayed Gaussian identity. Taking $`\delta\downarrow0`$ and optimizing over fixed $`\beta`$ proves the envelope, not an equality or an optimizer characterization. At $`c=0`$ it tends to one half as $`\beta\downarrow0`$.

In particular choose $`c=1/32`$ and $`\beta=1/4`$. Here $`B\lt1/6`$ since $`1/4\lt\sin(\pi/12)`$, and $`\Phi(1/4)\lt3/5`$ since the standard normal density is everywhere at most $`1/\sqrt{2\pi}\lt2/5`$. Thus the upper envelope is strictly less than $`1/6+(5/6)(3/5)=2/3`$. Eventual success at least two thirds, even on uniform input, requires more than $`\lfloor n/2+\sqrt n/32\rfloor`$ queries. This is an explicit asymptotic coefficient, with no finite-size threshold asserted. The [whole-string upper bound](parallel-upper.md) yields the coefficient $`\Phi^{-1}(2/3)/2\approx0.21536`$; the [count-specific strategy](count-readout-advantage.md) improves it strictly.

## Consequence at small fixed error

For every fixed $`p\in(1/2,1)`$, the subcritical theorem forces a positive lower coefficient: otherwise budgets attaining $`p`$ would have a subsequence with overhead $`o(\sqrt n)`$, contrary to convergence to one half. Padding covers any budgets below half. The binomial achievability gives a finite upper coefficient. Hence both one-layer average and worst-input query complexities are exactly of additive square-root order.

At any fixed sufficiently small error $`\varepsilon`$ covered by Deng et al., the worst-input sequential quantum query complexity is $`n/2+\Theta_\varepsilon(n^{1/3})`$. For example one may fix any $`0\lt\varepsilon\le\min(\varepsilon_0,1/3)`$, with $`\varepsilon_0`$ the constant in their Theorem 1.4. One-layer success at least $`1-\varepsilon`$ then requires an additive overhead greater than the explicit $`\sqrt n/32`$ budget above, up to the stated integer rounding. The sequential overhead is only of order $`n^{1/3}`$. This separates the two access modes for the same exact-valued output and same fixed bounded-error target.

The exact optimal success curve in the square-root window, its leading coefficient for any chosen target, and extension to a known single-bit symmetric output are not determined here. The [finite SDP](finite-optimization.md) offers a way to investigate, not a proof of an asymptotic curve.

