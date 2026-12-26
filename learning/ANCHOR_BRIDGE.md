# Why a common phase leaves a sign behind

[Milestone map](MILESTONES.md) · [Experiment](../science/model.md) · [Proof route](../science/README.md)

Use one review as the starting point. Stephen D. Bartlett, Terry Rudolph and Robert W. Spekkens, [*Reference frames, superselection rules, and quantum information*](https://arxiv.org/pdf/quant-ph/0610030v3), [Rev. Mod. Phys. 79, 555 (2007)](https://doi.org/10.1103/RevModPhys.79.555). Page numbers below refer to the linked arXiv version 3.

## Start with two spins

Suppose a switch either leaves the second spin alone or rotates it by half a turn. Set the first sign to plus as a naming convention. Before averaging, the two possibilities are

```math
\frac{|00\rangle+e^{i\phi}(|10\rangle\pm |01\rangle)
\pm e^{2i\phi}|11\rangle}{2}.
```

The phase is uniform. Every term connecting two different powers of its exponential averages to zero. The middle two amplitudes carry exactly the same power, so their interference survives. Measuring the total number of excitations gives one with probability one half. In that case, a measurement in the symmetric and antisymmetric basis reads the relative sign perfectly. In the remaining cases one must guess. The resulting success is $`1/2+(1/2)(1/2)=3/4`$.

If the sites had **independent** offsets, the middle amplitudes would also lose their interference. That single change reduces success to one half. The distinction between sharing a phase and knowing it drives the whole problem.

## Translate the review

| Where to read | What to bring across |
|---|---|
| [II.B, pp. 4–5](https://arxiv.org/pdf/quant-ph/0610030v3#page=4), Eqs. (2.7)–(2.9) | Replace total photon number by the number of excited qubits in a shot. Projector $`\Pi_k`$ keeps every string of weight $`k`$. |
| [II.C, p. 6](https://arxiv.org/pdf/quant-ph/0610030v3#page=6), Eq. (2.14) | Group averaging is called twirling. Here the group is a separate circle for each shot, acting jointly on the sites in that shot. |
| [III.A.1, pp. 10–11](https://arxiv.org/pdf/quant-ph/0610030v3#page=10) | Several modes permit information inside one number sector. Here the source supplies all sectors with binomial probabilities. The receiver cannot choose an encoding. |

In the review the communication partners lack a shared phase. In the [Ramsey experiment](../science/model.md) the receiver can set laboratory axes, but the oscillator has introduced an unknown offset. The state average is the same mathematical operation. It imposes no ban on using a local analyzer along a chosen axis.

## From phase sectors to a decision

There are three further steps.

1. **Count alternatives coherently.** A row acquires a sign from each occupied site labelled minus. With two rows, occupying the same site twice cancels that sign. This is why the XOR matters. The [three-site calculation](../science/decoder.md) shows how recording even its weight can lower the score.
2. **Separate inference from access.** A global measurement can combine those alternatives. A detector in one group only sees its own amplitudes. In the [separated proof](../science/separated.md), imagine replacing all pairs by states from their odd parity planes. One phase coordinate is then absent, so no outcome can reveal it. A second probability comparison limits how far the actual detector can evade this restriction.
3. **Spend an extra exposure.** Multiply two individual analyzer outcomes from the same site. Their mean contains the unknown sign squared, which is one. That identity calibrates two axes up to simultaneous reversal. [A third exposure](../science/adaptive.md) lets the receiver use the reliable agreements to answer the difficult sites too.

The review supplies the language of reference frames and invariant sectors. The exact map score, the fixed-block ceiling and the feedback schedule require the additional arguments above.
