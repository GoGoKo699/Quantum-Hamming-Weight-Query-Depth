# Verification

Run the deterministic finite checks from the repository root:

```bash
python -m pip install numpy scipy
python verification/check_spin_reduction.py
```

The script checks spin-block Fourier reductions against direct finite mask calculations, verifies the projection bounds and computes a linear-programming relaxation for representative larger instances. See [check notes](spin_reduction_checks.md) for the scope and interpretation.

The floating-point calculations are diagnostics, not a substitute for the analytical proofs in [the converse](../science/converse.md) and [the critical-window bounds](../science/critical-window.md). The [finite optimization](../science/finite-optimization.md) specifies exact semidefinite programs independently of these diagnostics.
