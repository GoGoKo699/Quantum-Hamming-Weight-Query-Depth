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
