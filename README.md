# Ramsey Pattern Readout

**Can one extra exposure replace a joint measurement across a sensor array?** Yes, for a fixed binary pattern of phase shifts. Every exposure has a fresh, uniformly random phase shared by every site. The receiver must recover all relative signs, allowing one global reversal.

| Readout | Two exposures | Three exposures |
|---|---|---|
| Joint measurement across the array | Optimal error $`\sim 1/(4n)`$ | Optimal error $`\sim 1/(4n^2)`$ |
| Separate sites with classical communication | Limiting success at most $`1/4`$ | Individual measurements achieve error $`O(n^{-1/3})`$ |

Here $`n`$ is the number of sites. Success with one exposure vanishes even for a joint detector. With two, any fixed partition into groups of at most $`b`$ sites has limiting success at most $`(1-2^{-b})^2`$ for fixed $`b`$, even allowing all separable measurements across groups. These ceilings bound the limit superior. Their attainability is open.

## How the two receivers work

The **joint receiver** measures only two excitation counts, then coherently combines the rows by bitwise XOR. It erases the remaining information about which pair produced each XOR before reading the signs. The [circuit](science/decoder.md) consumes $`2n`$ input qubits and uses $`O(n^3\log(n+1))`$ ideal gates and $`O(\log(n+1))`$ extra qubits with unrestricted connectivity.

The **three-shot receiver** uses some sites to learn the first two measurement axes. Elsewhere it keeps signs on which those measurements agree. These agreements calibrate the third axis. It then reads every unresolved sign, including those at the original calibration sites. The [protocol](science/adaptive.md) requires storage of unread qubits and classical feedback. No known sign is supplied.

With additional independent phase flips of probability $`p`$ per qubit, [reliable recovery](science/noise.md) requires and permits $`np\to0`$ for two joint shots, or $`np^2\to0`$ for three shots even with individual readout.

## Reading and reproduction

* [Scientific account](science/README.md) · [Experiment](science/model.md) · [Collective optimum](science/collective.md) · [Separated measurement bound](science/separated.md)
* [Learning bridge](learning/ANCHOR_BRIDGE.md) · [30 milestones](learning/MILESTONES.md) · [Reading guide](llms.txt)
* [Related work](references/RELATED_WORK.md) · [Bibliography](references/references.bib) · [Verification guide](verification/README.md)

From the repository root with Python 3.10+ and NumPy, run

```bash
python3 verification/run_all.py
```

The checks include direct quantum-state calculations, a reversible scan simulation and a statistical test of the calibration protocol. The asymptotic claims rely on the proofs.

## Exact whole-pattern success at critical noise

For three exposures and independent phase flips with p√n tending to c, individual measurements attain the joint upper limit exp(−3c²) without knowing either the phases or the noise level.

[Proof and scope](science/critical-noise.md) · [Reproduce the calculation](verification/README.md#critical-noise)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
