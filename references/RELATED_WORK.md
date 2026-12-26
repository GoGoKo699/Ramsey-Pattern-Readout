# Which conclusions are inherited?

[Scientific account](../science/README.md) · [Bibliography](references.bib)

## The physical input and the decision

[Hainzer et al., Section II and Appendix C.1](https://arxiv.org/pdf/2203.12656v2) study multi-qubit Ramsey spectroscopy with an unknown common offset for each measurement. Setting their site phases to zero or pi gives the present input. Their decomposition into binomially weighted Dicke sectors and the possibility of measuring total excitation first are prior work. They analyze the precision of relative phases and collective information. A local precision bound does not give the probability of getting every discrete label right. We allow coherent storage and measurements across exposures of the same pattern.

[Sentís et al., Section II](https://arxiv.org/pdf/1903.01391) already score an entire binary partition up to swapping the class names. Their two prototype states are independently Haar distributed. Here, grouping the shots at a site gives two orthogonal templates determined by the same small set of angles. The difference matters. Two known pure templates with fixed nonzero overlap have strictly positive single-label error even at any fixed finite number of repeats. Under independent fair labels the optimal exact-string success multiplies across sites. Tensoring the optimal binary measurements gives the lower bound, and tensoring their positive discrimination duals gives the upper bound. The quotient improves that score by at most a factor of two. This obstruction disappears for orthogonal templates.

## Collective decoding

* [Bartlett, Rudolph and Spekkens, Sections II.B–C and III.A.1](https://arxiv.org/pdf/quant-ph/0610030v3) explain phase averaging and information within invariant sectors. Here the sensor supplies a fixed alphabet. We cannot design an encoding into a protected subspace.
* [Streaming Phase Reference Readout, collective benchmark](https://github.com/GoGoKo699/Streaming-Phase-Reference-Readout/blob/54807b6bb264d87707c65d8783f15dda3bcf00a4/science/exact-width.md#collective-benchmark) gives the one-shot absolute-word optimum when the aligned token has zero span. Multiplying by two gives the present one-shot value. Streaming there concerns answers in arrival order and retained charge. Our restriction partitions space and permits both shots to be held inside each detector.
* [Eldar and Forney, Theorem 4](https://arxiv.org/pdf/quant-ph/0005132v2) and [Zhou et al., Lemma 14 and Proposition 15](https://arxiv.org/pdf/2501.12376) give the square-root measurement principle for pure geometrically uniform ensembles. In [the reduction](../science/collective.md) each weight block gives just such an ensemble. A triangle inequality supplies a direct proof even if several guesses have identical states. A general mixed-state optimality assertion would require other hypotheses.
* [Collevecchio and Griffiths, Proposition 6.2](https://arxiv.org/pdf/2002.09059) give the Krawtchouk orthogonality and symmetric character representation used in the slice calculation. Their mixing results concern random walks. Here the radii are measured and conditioned upon. The relevant loss is one minus the squared affinity on the **conditional parity class**.
* [Raveh and Nepomechie, Section 2 and Appendix A](https://arxiv.org/pdf/2408.04729v2) give sequential Dicke-state preparation. Our [inverse preparation](../science/decoder.md) controls two interleaved sets of sites and their occupation counts coherently. Reading out the size of a set would dephase a required superposition.

## Spatial restrictions

[Li, Wang and Zheng](https://arxiv.org/abs/2609.07233) distinguish local access to individual and collective copies in perfect discrimination of known orthogonal bases. The comparison here is limited to their stated problem and abstract. Already the all-zero excitation sector prevents perfect finite-shot recovery of the phase-averaged words for two or more sites. We ask when the error tends to zero, allowing joint access to all repeats within each fixed block.

[Quantum Clustering Early Readout](https://github.com/GoGoKo699/Quantum-Clustering-Early-Readout/blob/d174cf51f450ef2fb074f8668ff40ac10f4da688/science/model.md) requires preservation of the optimal final partition score when an early classical record is released. Its temporal constraint and prototype distribution differ from our block restriction. [Finite Phase Reference Tradeoff](https://github.com/GoGoKo699/Finite-Phase-Reference-Tradeoff/blob/46451e44f7ed03b2d82b65be36e00e3a4fa01884/science/model.md) supplies copies of one common sign and a reference. Our calibration sites themselves have unknown and individually scored labels.

## Contribution

The [asymptotic error](../science/collective.md) and [explicit decoder](../science/decoder.md) quantify what two independent exposures can do. The [two comparison states](../science/separated.md) bound measurements separable across any fixed finite groups. The [agreement protocol](../science/adaptive.md) uses a third exposure to supply the missing calibration without losing a label. The [noise analysis](../science/noise.md) determines the reliability scales under independent flips. These are the claims to compare, separately from the inherited input, loss and measurement principles.
