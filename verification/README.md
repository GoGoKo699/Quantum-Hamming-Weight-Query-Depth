# Verification

Run the deterministic finite checks from the repository root:

```bash
python -m pip install numpy scipy
python verification/check_spin_reduction.py
```

The script checks spin-block Fourier reductions against direct finite mask calculations, verifies the projection bounds and computes a linear-programming relaxation for representative larger instances. See [check notes](spin_reduction_checks.md) for the scope and interpretation.

The floating-point calculations are diagnostics, not a substitute for the analytical proofs in [the converse](../science/converse.md) and [the critical-window bounds](../science/critical-window.md). The [finite optimization](../science/finite-optimization.md) specifies exact semidefinite programs independently of these diagnostics.

## Two lost query ports

Run the [two-loss proof](../science/two-port-loss.md) checks with the same dependencies.

```bash
python verification/check_two_port_loss.py
```

The script forms the four product states and their three sum classes directly. It tests the dual matrix against every outcome, checks the bias-dependent measurement at 2,001 points and verifies the separate bound for whole-string recovery. A negative control shows why a repeated address cannot be treated as two independently sampled bits.

The last calculation minimizes the probability contributed by two distinct active losses and a correct readout of the other bits over all input weights. It includes the probability of those events. The decoder cannot tell whether that readout was correct. The numerical values below are lower estimates for the strategy's full score.

| Input length | Minimum retained success |
|---:|---:|
| 100 | 0.702868 |
| 1,000 | 0.766052 |
| 10,000 | 0.770635 |
| 100,000 | 0.771087 |

These computations test formulas and finite instances. The limiting value and the uniform error bounds follow from the proof.

## Many lost query ports

Run the [loss law](../science/loss-law.md) checks from the repository root using Python 3.10 or newer and NumPy.

```bash
python verification/check_loss_law.py
```

The script enumerates 480 physical words for five input bits, four calls and one loss, then 3,720 for six input bits, five calls and two losses. For every erased position set and every input, it compares the projection onto uniform word orderings and the Walsh probabilities with the conditional mask calculation. These small cases test the branch identities even outside the asymptotic range used for the lower bound. A separate test enumerates the ideal estimator, including a ten-bit case with nine calls and two losses. It checks the mean and variance at every input weight.

The marked-port test enumerates all five-letter words on three active addresses and one idle symbol. It checks the hypergeometric law and the inclusion of marked addresses even under repeated losses at one address. Finally the Fourier coefficient check uses a direct fixed-weight sign average as its reference. It tests eight and 48 bits, including a half-weight input. The complex calculation uses a transpose, preserving the phases.

With double precision the largest discrepancies were below 3 × 10⁻¹⁶ for word amplitudes and probabilities and 2 × 10⁻¹⁵ for the Fourier coefficients. The test uses absolute tolerance 10⁻¹¹ and ends with `PASS`. It does not optimize finite strategies or establish a uniform scaling law.

## Port order

Run [the port-order verifier](check_port_order.py) with Python and NumPy.

```bash
python verification/check_port_order.py
```

It constructs the field with 729 elements and verifies all 15 four-group interpolation choices. For one 180-letter test word with repeated letters and a plus, it recovers the two symbols at every one of 16,110 pairs of erased positions. For every pair of groups the histogram over all 729² low-coefficient choices is exactly uniform. A separate small-field check compares compatible rotation sets and the reduced amplitudes after clearing the rotations.

The [finite witness](../science/port-order.md#the-300-bit-receiver) uses integer square roots and outward rational bounds for the three amplitudes. Its minimum credited probability lies between 0.75105295937 and 0.75105295939. These finite checks do not simulate the 1,800-qubit state. Equality for arbitrary inputs follows from the branch-isometry argument.
