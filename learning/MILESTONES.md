# Thirty milestones for Ramsey pattern readout

The first twelve questions build the physical and statistical model from one spin. The remaining eighteen follow the three proof paths and reunite them at the choice of measurement. The [bridge](ANCHOR_BRIDGE.md) uses Bartlett, Rudolph and Spekkens, Sections II.B–C and III.A.1. Dependencies refer to earlier questions. The linked pages contain the specialist details.

## Background and preliminaries

### M01 · What is one Ramsey sign?

Read the sign as a half turn of an equatorial Bloch vector. Predict the analyzer mean from the angle between two axes. This connects a binary label to a physical measurement.

Entry point · [Model](../science/model.md) · [Calibration](../science/adaptive.md)

### M02 · What does a fluctuating oscillator erase?

Integrate a phase factor around the circle. Show why a single spin loses its direction while several spins can retain relative phases.

Builds on M01 · [Review bridge](ANCHOR_BRIDGE.md) · [Model](../science/model.md)

### M03 · Where does the relative sign live?

Resolve two spins into zero, one and two excitations. Identify the distinguishable pair in the middle sector and recover the three-quarter score.

Builds on M02 · [Review bridge](ANCHOR_BRIDGE.md) · [Synthesis](../science/README.md)

### M04 · Which coherences survive in a longer row?

Translate the review’s number projections into Hamming-weight projections. Distinguish measuring total weight from recording every occupation.

Builds on M02, M03 · [Review bridge](ANCHOR_BRIDGE.md) · [Collective proof](../science/collective.md)

### M05 · Why does each exposure need its own count?

Compare a common unknown offset across all shots with independent offsets between shots. Derive the vector of sector labels that leaves the conditional state pure.

Builds on M04 · [Collective proof](../science/collective.md)

### M06 · What is a correct map?

Partition words into complementary pairs. Explain why fixing the last bit is a convention and supplies no known site to the analyzer.

Builds on M01, M03 · [Model](../science/model.md)

### M07 · Why can we use a uniform prior?

Randomize by local sign flips and reverse the mask in the output. Connect the mean performance to the worst pattern without altering the detector partition.

Builds on M06 · [Model](../science/model.md)

### M08 · What can a separated apparatus measure?

Distinguish positive product effects, sums of such effects and arbitrary joint effects. Explain how a classical transcript can select a local basis.

Builds on M07 · [Model](../science/model.md) · [Block bound](../science/separated.md)

### M09 · How does a sign pattern appear in an amplitude?

Multiply signs over occupied sites to obtain a binary character. Predict which factors cancel when strings are added modulo two.

Builds on M04, M06 · [Collective proof](../science/collective.md)

### M10 · Why do complementary masks count once?

On a fixed parity class, relate a character to its complement and show orthogonality by flipping two coordinates. This gives the right Fourier dimension.

Builds on M09 · [Collective proof](../science/collective.md)

### M11 · How do we score a guessed pattern?

Contrast the probability of zero mistakes with a small average fraction wrong. Recognize a posterior concentrated on two opposite strings as a possible correct decision.

Builds on M06, M07, M08 · [Model](../science/model.md) · [Block bound](../science/separated.md)

### M12 · Which resources are being compared?

Reconstruct the entire experiment from preparation through delayed output. Keep the number of shots, sites per group and ability to exchange quantum systems separate.

Builds on M05, M08, M10, M11 · [Synthesis](../science/README.md) · [Model](../science/model.md)

## Narrative and innovation

### M13 · Why is one exposure insufficient?

Count the support in each weight sector and average with binomial probabilities. Recover the central binomial coefficient and explain why a larger array makes the whole word harder.

Builds on M12 · [Collective proof](../science/collective.md)

### M14 · What changes on the second exposure?

Group row tuples by XOR. Explain why a common sign on a whole group permits one normalized vector per label and why multiplicities enter as square roots.

Builds on M09, M13 · [Collective proof](../science/collective.md) · [Circuit](../science/decoder.md)

### M15 · Which measurement is optimal?

Remove the redundant parity bit, apply a Walsh transform and bound any competing measurement using the direct-sum triangle inequality. Connect success to squared affinity.

Builds on M10, M14 · [Collective proof](../science/collective.md)

### M16 · How close to uniform are the XORs?

Compute the squared mean of one character on a random slice. Combine independent shots and sum over complementary pairs to expose the singleton contribution.

Builds on M14, M15 · [Collective proof](../science/collective.md)

### M17 · Where does the factor one quarter come from?

Separate the singleton term from higher levels. Use a moment bound and the two-region estimate to justify the square-root expansion even at zero conditional probability.

Builds on M16 · [Collective proof](../science/collective.md)

### M18 · What must the circuit erase?

Count ones inside and outside the XOR support from the two measured weights. Use the three-site example to show why measuring one more count damages the result.

Builds on M14, M15 · [Circuit](../science/decoder.md) · [Scan test](../verification/scan.py)

### M19 · How can erasure be reversible?

Run the fixed-weight scan forward on blank qubits, then reverse it on the supplied uniform state. Explain why the inverse restores counters before undoing each rotation.

Builds on M18 · [Circuit](../science/decoder.md) · [Scan test](../verification/scan.py)

### M20 · What does the circuit cost?

Account for the two classes, counter equality tests and precision. Explain why logarithmic scratch space still permits a cubic number of rotation cases.

Builds on M19 · [Circuit](../science/decoder.md)

### M21 · Which variables expose the spatial constraint?

Write the phases as a sum and a difference. Split each pair into even and odd planes. Identify which unknown angle drops out of each plane.

Builds on M08, M12 · [Block bound](../science/separated.md)

### M22 · How does one measurement outcome constrain the signs?

Refine a separable decision into product terms. At fixed phases derive the block posterior and bound the second orientation in the global score.

Builds on M11, M21 · [Block bound](../science/separated.md)

### M23 · How can an absent phase test a decoder?

Replace every pair by its odd component. Show why a concentrated posterior would force one real sinusoid near a sign on many blocks. Repeat with the even component.

Builds on M22 · [Block bound](../science/separated.md)

### M24 · Why use a second comparison distribution?

Check positivity after removing a small amount of one component. Use normalization and Hölder’s inequality to keep many small likelihood changes from mimicking one missing coordinate.

Builds on M23 · [Block bound](../science/separated.md)

### M25 · Why does the ceiling contain a square?

Count the posterior penalty for two missing coordinates in the same or different blocks. Recover the one-quarter ceiling at a single site and identify where fixed group size enters.

Builds on M24 · [Block bound](../science/separated.md)

### M26 · How can unknown labels train an analyzer?

Use products on pilot sites to cancel their labels and fit a rank-one matrix. Track the shared sign ambiguity through both fitted directions.

Builds on M01, M12, M25 · [Calibration](../science/adaptive.md)

### M27 · Which labels may calibrate the last exposure?

Separate disagreements and wrong agreements. Show why a fourth moment bounds the chance of accepting any wrong label, despite a shared calibration error.

Builds on M26 · [Calibration](../science/adaptive.md)

### M28 · How does the protocol recover its own pilots?

Condition on early outcomes and use fresh third-shot results on the agreements. Derive the tradeoff between accepted mistakes and unresolved sites. Balance it to choose the pilot count.

Builds on M27 · [Calibration](../science/adaptive.md)

### M29 · How do independent errors change the threshold?

Give a hypothetical receiver the phases and one real label. Derive the two majority errors, then explain how small offsets refine a pilot fit without supplying the noise level.

Builds on M17, M28 · [Noise limits](../science/noise.md) · [Calibration](../science/adaptive.md)

### M30 · When can one more exposure replace a joint detector?

Combine the collective optimum, two-shot spatial ceiling and adaptive construction. Apply them to a growing array and distinguish a threshold from an attained local optimum or a hardware speedup.

Builds on M17, M20, M25, M28, M29 · [Synthesis](../science/README.md) · [Noise limits](../science/noise.md)
