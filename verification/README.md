# Reproducing the calculations

Run from the repository root with Python 3.10 or newer and NumPy. The reference run used Python 3.12 and NumPy 2.3.5. No data files, internet access or quantum hardware are needed.

```bash
python3 -m pip install numpy==2.3.5
python3 verification/run_all.py
```

Use Python 3.11 or newer for that specific NumPy release. For Python 3.10 install a compatible NumPy such as 2.2.6. Run each script separately to inspect one part of the calculation.

## Deterministic tests

* [collective.py](collective.py) forms physical pure states on an exact phase grid, mixes them and constructs the square-root measurement on their support. For one and two shots through four sites, the success agrees with [the formulas](../science/collective.md) to within 1e-11. The dual slack matrices have minimum eigenvalues at least −1e-11. The larger sizes below use the counting formula only.
* [scan.py](scan.py) checks all 9,726 supported combinations of weights and XOR through eight sites, with a sparse simulation of the [inverse rotations](../science/decoder.md). The amplitude after clearing the first row agrees with one within 1e-12. In the three-site sector with both counts one, recording the XOR weight prematurely reduces success from 0.991581624 to 0.583333333.
* [separated.py](separated.py) compares actual two-shot Born probabilities with the [conditional posterior and likelihoods](../science/separated.md) on 384 outcomes for three fixed partitions. The summed probabilities and both comparison normalizations agree with one to within 1e-12. The displayed event probabilities are for particular angles and small blocks.
* [noise.py](noise.py) enumerates the two majority errors exactly at four rational rates. It checks 64 signed analyzer settings against the [refinement mean](../science/noise.md) with tolerance 1e-12.

| Sites | One shot | Two shots | Two-shot error times 4n |
|---:|---:|---:|---:|
| 2 | 0.750000 | 0.875000 | 1.00000 |
| 3 | 0.625000 | 0.854640 | 1.74432 |
| 4 | 0.546875 | 0.863936 | 2.17703 |
| 32 | 0.198694 | 0.990800 | 1.17756 |
| 128 | 0.099638 | 0.997984 | 1.03220 |

## Statistical experiment

[calibration.py](calibration.py) samples the four pilot groups, agreement count and last-axis estimate of the [three-shot protocol](../science/adaptive.md). It integrates over the remaining outcomes conditional on those counts. For example, the clean reference run at 1,000 sites estimated success 0.902188 with Monte Carlo standard error 0.000776. At one million sites it gave 0.989683 with standard error 0.000104. The default is 30,000 trials per size and seed 2026. The samples can vary across numerical libraries. To test the tuned noisy protocol, run

```bash
python3 verification/calibration.py --n 1000 10000 --p 0.002 --trials 30000
```

The simulation uses the simpler tuned strategy. The extra refinement in the noise proof is checked at the level of its response identity. These finite tests do not establish the asymptotic limits, test physical gate errors or optimize a finite separable POVM.

## critical-noise

[Proof](../science/critical-noise.md) · [Script](check_critical_noise.py)

Three votes, c=.6, n up to 2^80, illustrative extra conditional error probabilities 1/L, 2/L and 1/n. Enumerate all 27 per-site coupled outcome types and exponentiate the exact bulk success using log1p. At the largest n the ideal exp(-3c squared) limit has a 1e-4 diagnostic band. The extra error sum is below 5.5e-5 and truncation of the bulk fraction below 1e-7.

Run with Python 3.11 or later at the repository root, keeping assertions enabled.

```bash
python3 verification/check_critical_noise.py
```

Expected output follows.

```text
20 bulk success 0.27460048 extra failures bound 0.23402557
40 bulk success 0.33493246 extra failures bound 0.01409417
60 bulk success 0.33929854 extra failures bound 0.00087903
80 bulk success 0.33957689 extra failures bound 5.493e-05
```

Finite vote coupling is illustrative. The adaptive angle tail estimates and orientation are inherited from the pilot argument, with a separate conditional application on earlier outcomes.
