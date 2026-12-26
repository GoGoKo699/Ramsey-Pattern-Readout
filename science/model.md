# What counts as reading a Ramsey pattern?

A Ramsey experiment prepares a superposition at each site and lets the two components acquire a relative phase. A fluctuating oscillator can rotate every equatorial spin by an unknown common angle. Imagine a spatial signal that either leaves a spin unchanged or turns it through half a revolution. We want a map of **all** those turns. A common half turn is physically indistinguishable from swapping the two labels.

## Inputs and decision

There are $`n\ge1`$ labelled sites and a fixed word $`x\in\{0,1\}^n`$. In shot $`j`$ the source delivers the product of these single-site states,

```math
|\psi_{ij}\rangle=
\frac{|0\rangle+(-1)^{x_i}e^{i\phi_j}|1\rangle}{\sqrt2}.
```

The $`t`$ offsets are independent and uniform on the circle. Each is shared by the entire row. The receiver has its own stable axes, knows the site and shot labels and receives no record or pilot aligned to the source. It can store the qubits. The promise concerns the supplied states after exposure. Changing the probe, controlling the signal during exposure or requesting additional samples changes the task.

The output is one of the $`2^{n-1}`$ complementary pairs $`[x]=\{x,\bar x\}`$. For instance, 0010 and 1101 describe the same four-site map. Reporting 0011 earns zero. One may name the map by the representative ending in zero. No actual site sign is supplied.

For each word we average over all offsets and measurement randomness. The score is the smallest probability of a correct map over words. The optimum equals the optimum mean under fair independent input bits. Indeed, apply the same uniformly random bit mask in all shots by local Pauli $`Z`$ gates, then undo it on the answer. Every input now sees the old average, and no spatial quantum communication was needed. Without the quotient the two orientations have identical density matrices and absolute-word success for the fair prior is halved.

## Three levels of access

| Receiver | Allowed operations |
|---|---|
| Collective | Any measurement on the $`nt`$ supplied qubits |
| Separated blocks | The decision effects must be separable across a partition fixed in advance, with at most $`b`$ sites per block |
| Individual analyzers | Single-qubit projective measurements, classical computation, feedback and the option to defer a measurement |

Separable effects are sums of positive product operators. This includes arbitrary local quantum processing of the shots within a block and classical communication between blocks without shared entanglement. Even a measurement allowed by separability but difficult to realize locally is subject to the converse. The block bound concerns disjoint groups. A circuit of two-qubit gates on overlapping pairs can connect the entire array and falls outside this restriction.

## Reliability

A fixed shot count suffices when the whole-map success tends to one as $`n\to\infty`$. Hold $`b`$ fixed too. One wrong site can spoil an otherwise excellent estimate. This makes the loss different from a mean Hamming fraction, local Fisher information or uncertainty of one phase difference.

The [collective calculation](collective.md) uses the ideal model. [Separate detectors](separated.md) face a two-shot ceiling. [Adaptive readout](adaptive.md) reaches reliability in three shots. [Independent flips](noise.md) add one specified imperfection to the input. No precision, coherence time or gate fidelity of a particular instrument is assumed.
