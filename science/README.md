# From one invisible sign to an entire map

[Overview](../README.md) · [Background](../learning/ANCHOR_BRIDGE.md) · [Related work](../references/RELATED_WORK.md)

A randomly rotated equatorial spin is maximally mixed. Two spins in the same exposure retain a relative sign. With two sites, projecting onto the one-excitation sector gives a plus or minus combination of 01 and 10. Its relative sign answers the entire question. The other sectors are uninformative. This gives success $`3/4`$ in one shot and $`7/8`$ in two.

Trying to repeat that comparison separately on many pairs misses the benefit of the whole array. The central question is what happens to the probability of **zero** classification mistakes when the array grows.

## Proof route

1. [Define the experiment](model.md). One global sign remains arbitrary. Fix the readout partition before measuring and count all sites, including those used for calibration.
2. [Calculate the optimal score](collective.md). Project onto the excitation count of each shot. Inside each block, all tuples with the same bitwise XOR carry the same sign. A Fourier measurement turns the spread of these labels into a success probability. Estimates on Hamming slices give the leading error for every fixed shot count.
3. [Implement the two-shot measurement](decoder.md). Two interleaved fixed-weight states carry the multiplicity of a label. Uncompute those states, retaining interference between different XOR weights. The three-site example shows why this matters.
4. [Bound every separated readout](separated.md). A highly concentrated word posterior would require nearly equal amplitudes in almost all blocks. Two comparison experiments each hide one phase completely. Changing the probability measure back to the experiment forces a loss of confidence in at least two coordinates.
5. [Use a third shot](adaptive.md). Agreements on the first two shots provide labels with a quadratically reduced error probability. Those sites train the third analyzer for the remaining decisions.
6. [Add independent flips](noise.md). Even a receiver told every angle faces a repetition problem. A refinement using small angular offsets reaches the three-shot reliability condition without being told the flip rate.

## What has changed physically?

The comparison holds the input fixed and varies the access at readout. Two shots carry enough relational information to read the entire pattern. The joint receiver makes alternatives interfere across the array. In the three-shot protocol, the signs used to calibrate the last measurement come from the same unknown pattern. The price is an extra exposure, delayed readout and feedback.

The separated bound is an asymptotic ceiling. Its attainability, the minimum growth of a sufficient block size, and hardware costs with constrained connectivity remain open here. The [finite checks](../verification/README.md) test specific probabilities and mechanisms.

## Exact whole-pattern success at critical noise

For three exposures and independent phase flips with p√n tending to c, individual measurements attain the joint upper limit exp(−3c²) without knowing either the phases or the noise level. [Proof](critical-noise.md) · [Calculation](../verification/check_critical_noise.py)
