# How much independent noise can the map tolerate?

Let every qubit suffer a Pauli $`Z`$ flip independently with probability $`p=p_n\in[0,1/2]`$. The common offsets and whole-map score remain as in the [model](model.md). This page concerns noise on the supplied states, with ideal receiver control and storage.

| Shots | Access | Necessary and sufficient for vanishing error |
|---|---|---|
| Two | Collective | $`np\to0`$ |
| Three | Individual analyzers suffice | $`np^2\to0`$ |

Necessity allows any joint receiver. For example, $`p=n^{-3/4}`$ gives success tending to zero with two shots, yet individual measurements succeed with probability tending to one with three.

## A bound with extra information

For an upper bound on uniform-prior success, reveal all offsets and the true sign at one site. The sign orients the map, so all remaining signs must be correct. Given the offsets, the hypotheses commute in the product of the corresponding equatorial bases. Reading those bases first loses nothing because any other measurement on diagonal states is a classical randomization of that record.

The record consists of independent binary symmetric channels. Posterior probabilities factor over the remaining sites. The largest whole-word posterior is the product of the largest single-site posteriors, and averaging preserves that product. If $`q_t`$ is the majority error for a single sign with fair tie breaking, then

```math
P_{\mathrm{succ}}\le (1-q_t)^{n-1},\qquad
q_2=p,\quad q_3=3p^2-2p^3.
```

Two disagreeing observations are a tie. Counting only the probability of two flips gives the wrong two-shot scale. Since $`(1-q_t)^{n-1}\le e^{-(n-1)q_t}`$, reliability requires $`nq_t\to0`$. If $`nq_t`$ diverges, success vanishes. Fixed positive flip probability rules out every fixed shot count.

On the no-flip event the [two-shot decoder](decoder.md) has its clean success, so its total failure is at most $`1-P_{n,2}+2np`$. Independent flips cannot improve separated readout since a receiver could produce them locally. The [fixed-block obstruction](separated.md) persists.

## Three shots without knowing the noise level

The [simpler protocol](adaptive.md) proves sufficiency with a tuned pilot count. The following variant never uses $`p`$ as input. It adds one round of feedback. Start with fewer pilots, then refine the axes on a second group whose labels still count.

Let $`m,L`$ be the nearest positive multiples of four to $`\sqrt n,n^{2/3}`$ respectively. Assume $`p\le 1/m`$ for analysis, which holds eventually under the stated condition. Use $`m`$ pilot sites as in step 1 of the simpler protocol. Write $`\delta_j`$ for the true angle minus its estimate, using the same common orientation as in that proof and principal angles in $`[-\pi,\pi]`$.

The pilot fit gives $`\delta_j^2\le 2\pi^2 R`$ for squared matrix error $`R`$. Thus $`\mathbb E|\delta_j|^{2r}=O_r(m^{-r})`$ for fixed positive integer $`r`$. In the expansion of the $`2r`$-th moment of a centered pilot sum, each surviving index occurs at least twice. There are at most $`r`$ distinct indices. Divide by the sample size to power $`2r`$ and use $`c=1-2p\ge1/2`$ for large $`n`$. The singular vectors do not require $`c`$.

### Refining the axes

Split the next $`L`$ sites equally by target shot $`j=1,2`$ and offset $`+h`$ or $`-h`$, where $`h=m^{-1/2}`$. Measure the target along its fitted angle plus that offset and the other shot $`k`$ along its fitted angle. Keep agreements and mark disagreements for shot 3. Let $`\bar Z_{j,\pm}`$ be the average product of the two outcomes in each group. Add to the fitted angle of shot $`j`$ the correction

```math
b_j=\frac{\bar Z_{j,+}-\bar Z_{j,-}}{2\sin h}.
```

Use both corrected axes on the remaining sites, keeping agreements and marking disagreements there too. Finish with steps 3 and 4 of [the schedule](adaptive.md), using the pooled agreements from all $`n-m`$ nonpilot sites and the same fallback for too few agreements.

### Why the refinement works

Condition on the pilots. Put $`W=p+h^2+\delta_1^2+\delta_2^2`$. Each early answer on a refinement site has error probability $`O(W)`$ relative to the same orientation. The two outcomes are conditionally independent. The probability of any false agreement in this group is $`O(L\mathbb E W^2)=O(L/m^2)`$. Its expected number of disagreements is $`O(L/m)`$.

Each product sign has mean $`c^2\cos(\delta_j\mp h)\cos\delta_k`$. Its variance and centered fourth moment are both $`O(W)`$ because it is negative only on disagreement. Thus

```math
\mathbb E[b_j\mid\text{pilots}]
=c^2\sin\delta_j\cos\delta_k.
```

The conditional bias relative to $`\delta_j`$ is $`O(|\delta_j|W)`$ by the sine and cosine remainders. Its fourth moment is $`O(m^{-6})`$. Expanding the fourth moment of the centered sums of independent signs bounds the conditional fourth moment of the fluctuation by

```math
O\!\left(h^{-4}(W^2/L^2+W/L^3)\right).
```

Averaging gives $`O(L^{-2}+m/L^3)`$, so $`\mathbb E|\delta_j-b_j|^4=O(L^{-2})`$. There is no conditioning on successful refinement.

On the remaining sites the conditional errors are at most $`p+(\delta_j-b_j)^2/4`$. Cauchy–Schwarz bounds the probability of any false agreement there by $`O(n(p^2+L^{-2}))`$. Their expected disagreement count is $`O(n(p+L^{-1}))`$. Altogether $`\mathbb E D=O(\sqrt n)`$ for the number of disagreements. As in the simpler proof, few agreements cost $`O(n^{-1/2})`$ in probability, and the final readout costs at most $`O((m+\mathbb E D)(p+1/n))`$. Adding the terms gives

```math
P_{\mathrm{err}}=O(n^{-1/3}+p\sqrt n+np^2).
```

This establishes the three-shot condition without noise calibration. The bounds locate the onset of reliability. The [critical success curve](critical-noise.md) calculates the limit for independent flips. Other storage errors remain open.

## Exact whole-pattern success at critical noise

For three exposures and independent phase flips with p√n tending to c, individual measurements attain the joint upper limit exp(−3c²) without knowing either the phases or the noise level. See the [derivation and assumptions](critical-noise.md).
