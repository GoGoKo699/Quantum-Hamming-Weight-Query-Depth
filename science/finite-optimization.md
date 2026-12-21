# Exact finite optimizations

For given integers $`n\ge1`$ and $`q\ge0`$, the one-layer optimum can be expressed as a finite semidefinite program (SDP). This section is independent of asymptotics, and optimizes both the probe and its decoder.

## A polynomial-size spin SDP

Use the [mask normalization and spin decomposition](converse.md). Introduce a probability per mask $`p_t\ge0`$ for each weight $`t=0,\ldots,n`$, and for each spin $`j`$ introduce positive semidefinite matrices $`B_{j,k}`$ on $`V_j`$ for the possible output labels $`k`$ with $`|n/2-k|\le j`$. Require

```math
\begin{aligned}
p_t&=0 \quad (t>q),&
\sum_{t=0}^{n}\binom nt p_t&=1,\\
B_{j,k}&\succeq0,&
\sum_{k:\,|n/2-k|\le j}B_{j,k}
&=\mathrm{diag}_{z=-j,\ldots,j}\bigl(p_{n/2-z}\bigr).
\end{aligned}
```

Here $`z`$ denotes magnetic numbers in the $`J_z`$ basis of the indicated spin sector, and the index $`n/2-z`$ is always an integer. Write $`m_k=n/2-k`$. For each integer output label define the linear functional

```math
L_k(B)=\sum_{j\ge |m_k|}d_j\,
\langle j,m_k;x|B_{j,k}|j,m_k;x\rangle,
```

where $`|j,m_k;x\rangle`$ is the normalized $`J_x`$-eigenket used in the converse and all irrelevant spin-output pairs are omitted. The notation $`x`$ after the semicolon here designates a spin axis, not an unknown string.

The average optimum is exactly the program

```math
P_{\mathrm{av}}(n,q)=
\max_{p,B}\sum_{k=0}^{n}L_k(B).
```

The worst-input optimum is exactly the program

```math
\begin{aligned}
P_{\mathrm{wc}}(n,q)&=\max_{p,B,\eta}\eta,\\
2^n L_k(B)&\ge \eta\binom nk,\quad k=0,\ldots,n,\\
0\le\eta&\le1.
\end{aligned}
```

Both programs use the preceding common constraints. There are $`O(n)`$ spin sectors, each with at most $`n+1`$ matrices of dimension at most $`n+1`$. In the spin basis $`J_x`$ is real tridiagonal; its eigenkets can be taken real, so real symmetric PSD variables suffice by averaging each complex feasible matrix with its conjugate. Both objectives and all constraints survive that averaging.

## Why these are exact

For any one-layer algorithm, symmetrize over coordinate permutations as in the converse. Its weights are the nonnegative $`p_t`$ of that derivation. Within sector $`j`$ let

```math
D_j=\mathrm{diag}_{z=-j,\ldots,j}\sqrt{p_{n/2-z}} .
```

Because the ensembles are block diagonal in the spin sectors and identity on each multiplicity space, one may pinch the POVM and average its multiplicity degrees of freedom to obtain effects $`E_{j,k}`$ acting only on $`V_j`$ and tensored with the identity on the multiplicity space. Effects for output labels with $`|m_k|>j`$ give no correct-output contribution in this sector; assigning such effects instead to any valid label cannot reduce any correct-output probability. Set

```math
B_{j,k}=D_j E_{j,k}D_j.
```

These are feasible variables, and $`L_k(B)`$ is exactly the joint probability that the uniform input has weight $`k`$ and the decoder outputs $`k`$. Its sum is therefore the uniform-average probability of success. The input prior mass at weight $`k`$ is $`2^{-n}\binom nk`$, which gives the worst-input constraints after symmetrization: they bound the conditional success for each weight.

Conversely, every feasible $`p,B`$ defines a realizable one-layer probe with mask amplitudes $`\sqrt{p_{|S|}}`$. In each sector, positivity and $`\sum_k B_{j,k}=D_j^2`$ imply that every $`B_{j,k}`$ vanishes on the kernel of $`D_j`$. In fact the positive matrices have zero expectation there, which forces zero action there. Let $`D_j^+`$ denote the inverse on its support and zero on its kernel. Then

```math
E_{j,k}=D_j^+ B_{j,k}D_j^+
```

gives a positive family summing to the support projector. Allocate its orthogonal complement to any valid output label to obtain a full POVM. This works even when an entire sector has zero probe probability. Taking the direct sum across spins and tensoring the effects with multiplicity identities gives an admissible joint measurement. Those effects commute with coordinate permutations, and the symmetric probe transforms covariantly, so every input of a fixed Hamming weight has the same success. The conditional success constraints are therefore sufficient for true worst-input success, not merely average over each class without an implementable symmetry. The constructed decoder achieves the objective of either program.

These matching directions prove exactness. No approximation to preparation or measurement gates is asserted by the SDP itself.

## A simpler finite upper certificate

The sector quantities $`s_m,a_m,b_m,\lambda_m`$ from the converse give a useful upper certificate without optimizing a joint POVM. For arbitrary fixed $`\theta\in[0,1]`$,

```math
s_m\le \theta a_m + (1-\theta/\lambda_m)_+ b_m,
```

with the second term zero when $`\lambda_m=0`$. If $`\theta\ge\lambda_m`$, use $`s_m\le\lambda_m a_m`$; otherwise use $`a_m\ge s_m/\lambda_m`$ and $`s_m\le b_m`$ to obtain the inequality. Denote the change-of-basis matrix by $`U_{zm}=\langle j,z_z|j,m_x\rangle`$. For $`q\ge n/2`$, $`g=q-n/2`$, define the computable bound

```math
C_j(\theta)=\theta+
\max_{z\ge-g}\sum_m|U_{zm}|^2
\left(1-\frac{\theta}{\lambda_m}\right)_+,\qquad
\lambda_m=\sum_{z\ge-g}|U_{zm}|^2.
```

The maximum ranges over the magnetic values of the given spin. The conditional success is at most $`C_j(\theta)`$ for every permitted symmetric probe: summing the measurement inequality bounds it by a linear function of the normalized diagonal of $`D_j^2`$, hence by the largest displayed sum. Finally, taking the allowed best $`\theta`$ separately for every spin and using the multiplicity fractions within one mask layer gives the finite upper certificate

```math
P_{\mathrm{av}}(n,q)
\le \max_{z\ge-g}
\sum_{j\ge |z|}
\frac{d_j}{\binom n{n/2-z}}\,
\min_{\theta\in[0,1]} C_j(\theta),
```

where the outer maximum runs over the permitted $`n`$-qubit magnetic values. The exact finite SDP optimizes the actual success; the certificate is only an upper bound. Ordinary floating-point calculations of either formula are informative but are not substitutes for exact interval certificates or the proof of the asymptotic theorem.

