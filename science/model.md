# Model and question

The input is an unknown bit string $`x\in\{0,1\}^n`$. Recover its complete integer Hamming weight $`|x|=\sum_i x_i`$. This is exact-valued output with **bounded probability of error**, not zero-error computation and not a promise that the input is sparse.

## Oracle depth and charged resource

The standard bit oracle and its conjugate in the response basis are

```math
O_x|i,b\rangle=|i,b\oplus x_i\rangle,\qquad
\widetilde O_x|i,a\rangle=(-1)^{a x_i}|i,a\rangle.
```

Here $`i\in\{1,\ldots,n\}`$ and $`a,b\in\{0,1\}`$. The answer-register Hadamards converting the two oracles require no queries. The $`a=0`$ sector is idle even for an unknown address value.

A **one-layer** algorithm prepares an arbitrary joint state (possibly entangled with arbitrary ancillary systems), applies at most $`q`$ copies of the oracle in parallel, then performs arbitrary input-independent processing and a joint measurement. No output of one oracle port becomes the input of another. Charge all used oracle ports, including padding ports. The sequential comparison permits arbitrary processing, including classical decisions and further coherent operations, between queries. The total number of calls is charged in both models; known local gates, precision, workspace, and synthesis are not charged in the lower bound. Thus a query saving is not automatically an end-to-end time saving.

## Two success conventions

For a fixed algorithm, write $`s_x=\Pr[\widehat k=|x|\mid x]`$. Define the optimal average and worst-input success probabilities at budget $`q`$:

```math
P_{\mathrm{av}}(n,q)=\sup_{\mathcal A}2^{-n}\sum_{x\in\{0,1\}^n}s_x,\qquad
P_{\mathrm{wc}}(n,q)=\sup_{\mathcal A}\min_x s_x .
```

The average uses an independently fair bit at every address; it is not uniform over weight labels. All algorithms always return an integer label. In particular, postselection cannot replace the all-trial success probability. Always $`P_{\mathrm{wc}}\le P_{\mathrm{av}}`$. Both are nondecreasing in the allowed budget.

## Erased outputs

For the [loss law](loss-law.md) charge exactly $`q`$ ports, including any padding. Before preparation the algorithm knows $`m`$, the number of ports to be lost. Immediately after the parallel calls, trace out the entire address and response at each of the $`m`$ positions in a fixed set $`E`$. The decoder learns $`E`$ before touching the survivors. No protected ancilla is lost. A worst-case score minimizes over both $`x`$ and $`E`$. The average draws $`x`$ and $`E`$ independently and uniformly from all strings and all size-$`m`$ sets. The positions may be adversarially fixed, but there is no input-dependent measurement selecting which registers to erase. The [two-loss result](two-port-loss.md) gives sharp constants for one budget.

## Main consequence

For every nonnegative integer sequence $`t_n=o(\sqrt n)`$, both optimal success probabilities at $`q=\lceil n/2\rceil+t_n`$ tend to one half. Consequently, at every fixed success target $`p\in(1/2,1)`$, each one-layer query complexity is

```math
Q_p^{\mathrm{layer}}(n)=\frac n2+\Theta_p(\sqrt n).
```

The additive order changes when sequential queries are permitted. Deng et al. ([arXiv:2611.09809](https://arxiv.org/abs/2611.09809), Theorems 4.1 and 1.4) give worst-input query complexity at error $`\varepsilon`$ at most $`n/2+O_\varepsilon(n^{1/3})`$ for every fixed $`\varepsilon\in(0,1/2)`$; their matching additive lower bound holds for fixed sufficiently small error.

The distinction is the additive cost, not the leading term $`n/2`$. The [converse](converse.md), a [constructive upper bound](parallel-upper.md), [quantitative critical-window bounds](critical-window.md), and [finite optimization](finite-optimization.md) make the separation precise. No exact optimal success curve throughout the square-root window, or bound on a particular known single-bit symmetric function, is inferred from this result.

