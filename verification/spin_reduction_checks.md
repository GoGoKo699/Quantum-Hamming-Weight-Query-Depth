# Finite verification of the spin reduction

Run `python verification/check_spin_reduction.py` with NumPy and SciPy installed. The script uses no external data or network calls. It constructs the full query-mask space independently of the reduced spin matrices, rather than assuming the reduction in the numerical check.

## What is tested

- For input sizes 2 through 7, the code constructs highest-weight vectors as nullspaces of the full collective raising operator on fixed mask-weight subspaces. It ladders down and checks orthogonality, completeness, multiplicities, and all three collective operator matrices against explicit spin matrices, including the zero off-block entries.
- For 25 combinations of input size and query budget, it prepares nonuniform symmetric mask amplitudes, including missing interior mask layers, and constructs every unnormalized Hamming-weight ensemble operator by the full Walsh transform. It then reconstructs these operators from the spin blocks and checks the probability of success of an arbitrary seeded full-space projective POVM, its spin and multiplicity compression, the linear semidefinite-program objective, and the inverse construction of a complete POVM. The latter uses the pseudoinverse on the nonzero support.
- It checks the multiplicity telescope on integer and half-integer spin grids and verifies the inclusive window identity in the converse.
- It computes a finite numerical linear-programming relaxation and the score of a feasible Hadamard readout. The relaxation drops positive-semidefinite coupling, retaining two per-label scalar inequalities from the converse; it is not an exact solution of the SDP. The analytical zero-query and full-query optima serve as numerical endpoint checks.

## Reproduced output

The script completed successfully. The Hadamard-readout score uses the uniformly weighted allowed mask set, performs a full Hadamard readout, and reports the weight of the decoded string. Recovering the string itself is a sufficient but not necessary event for correctly reporting its weight.

| Input size | Queries | String recovery | Hamming readout | LP upper relaxation |
|---:|---:|---:|---:|---:|
| 8 | 4 | 0.63671875 | 0.66403760 | 0.77073382 |
| 9 | 5 | 0.74609375 | 0.78012692 | 0.86964960 |
| 16 | 8 | 0.59819031 | 0.61682756 | 0.72290066 |
| 17 | 9 | 0.68547058 | 0.71521208 | 0.82171769 |
| 32 | 16 | 0.56997497 | 0.58184412 | 0.68102443 |
| 33 | 17 | 0.63583376 | 0.65864119 | 0.77342556 |
| 64 | 32 | 0.54967338 | 0.55688069 | 0.64541149 |
| 65 | 33 | 0.59784150 | 0.61371736 | 0.72798880 |

These finite results are floating-point diagnostics, not certified interval bounds or evidence establishing the asymptotic limit. The lower and upper columns need not coincide. The finite SDP equivalence and asymptotic theorem are proved analytically; agreement of finite test routes does not constitute a proof.

## Inverse construction in the verification

Let `D_j` be the diagonal amplitude matrix in the spin block. Compressing a full POVM to that block and taking the normalized partial trace over its multiplicity factor gives complete effects `E_(j,h)` without changing the score. The SDP variables are `B_(j,h)=D_j E_(j,h) D_j`, with their sum equal to `D_j^2`.

Conversely, each feasible positive-semidefinite family with this sum is supported on the range of `D_j`: for any vector in its kernel, each nonnegative quadratic form must vanish because their sum vanishes. The pseudoinverse reconstruction `E_(j,h)=D_j^+ B_(j,h) D_j^+` therefore sums to the range projector. Adding the complementary projector to an effect makes a full POVM without changing the score. This is valid even with vanishing mask layers. Invalid weight labels have zero payoff in that spin and may be assigned to a valid label.

For the LP relaxation, write `d_j` for spin multiplicity and `v_(j,h)` for a normalized spin `J_x` eigenvector reporting label `h`. Use unconditional variables `a_(j,h)=d_j Tr B_(j,h)` and `s_(j,h)=d_j v_(j,h)^* B_(j,h) v_(j,h)`. The support projector for the cutoff gives `s <= c a`, where `c` is the projection mass of `v`. The constraint `B <= D_j^2` gives `s <= d_j v^* D_j^2 v`. For each spin the sum of `a` is `d_j Tr D_j^2`. These constraints are linear in the total mask-layer probabilities, `a`, and `s`. The script solves this necessary relaxation using SciPy's HiGHS interface.
