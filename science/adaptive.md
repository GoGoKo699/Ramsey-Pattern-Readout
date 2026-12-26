# Three shots with individual qubit measurements

The first two shots can tell us which labels to trust. Where their answers agree, we keep that sign and use the untouched third qubit to learn the last phase. This leaves the third qubit available precisely where we still need an answer, including every site used for the initial calibration.

**Theorem.** In the [Ramsey model](model.md), individual projective measurements with delayed readout and classical communication achieve whole-word error $`O(n^{-1/3})`$ with three shots. The bound holds for every word and every triple of phases. Together with the [two-shot ceiling](separated.md) this gives the threshold for every fixed maximum block size.

The same construction tolerates independent phase flips of probability $`p=o(n^{-1/2})`$ per qubit if the pilot count is tuned to $`p`$ or a suitable upper bound. We prove both statements at once. Use $`p=0`$ for the clean experiment.

## The measurement schedule

Write $`s_i=(-1)^{x_i}`$, $`u_j=(\cos\phi_j,\sin\phi_j)`$ and $`c=1-2p`$. Assume $`0\le p\le 1/4`$. At site $`i`$ in shot $`j`$, measuring $`v_x X+v_y Y`$ for an equatorial unit vector $`v`$ returns a sign with mean

```math
c\,s_i\,u_j^\top v.
```

Indeed the clean state has equatorial Bloch vector $`s_i u_j`$, and a phase flip reverses it. Throughout the proof, fix the word and the three phases. The unread qubits are then independent of the readouts so far. Only the choice of measurement axes uses the earlier outcomes.

Choose $`m=4k`$ pilot sites in advance with $`k\ge1`$ and $`N=n-m\ge 8`$. The pilot labels are unknown and count toward success.

### 1. Fit two directions

Split the pilots into four groups of $`k`$. Measure shots 1 and 2 in the respective bases $`XX,XY,YX,YY`$. These are pairs of individual measurements. In each group average the products of the two signs. Assemble these four averages into a matrix $`B`$ with rows indexed by the first basis and columns by the second. The factor $`s_i^2=1`$ gives

```math
\mathbb E B=c^2 u_{1}u_{2}^\top.
```

Choose unit vectors $`v_1,v_2`$ maximizing $`v_1^\top Bv_2`$, for example a paired set of leading left and right singular vectors. Any fixed rule for ties works. Reversing both vectors together preserves the fit.

### 2. Keep agreements

On the other $`N`$ sites measure shots 1 and 2 along $`v_1,v_2`$. Whenever the outcomes agree, record their common sign $`t_i`$ as the answer. Let $`A`$ be the number of agreements and $`D=N-A`$. If $`A\lt N/2`$, stop and guess the whole word uniformly.

### 3. Fit the last direction

At the $`A`$ agreement sites measure shot 3 along $`X`$ on the first $`\lfloor A/2\rfloor`$ sites in index order and along $`Y`$ on the rest. Multiply each outcome by its recorded $`t_i`$. Let $`w`$ be the pair of group averages and set $`v_3=w/\|w\|`$. For $`w=0`$ use either sign of the $`X`$ axis with equal probability.

### 4. Finish the word

On the $`m+D`$ unresolved sites, measure shot 3 along $`v_3`$ and keep the resulting signs. Return the word represented by all the signs, up to complement.

The receiver needs known laboratory axes and storage of unread qubits. There is no supplied phase reference or known label. Outside the pilots, the first shot must wait for pilot outcomes from both shots. At unresolved sites, the third shot must wait for the agreement sites' readout.

## How often do both early answers fail?

The two fitted axes can be accurate together or reversed together. For the analysis only, choose $`\sigma\in\{-1,1\}`$ so that $`a_j=\sigma u_j^\top v_j`$ satisfies $`a_1+a_2\ge0`$. We score each site against $`\sigma s_i`$ with that same orientation. This can only overestimate error modulo complement. The same orientation is used even if an estimate is poor.

Set $`T=u_{1}u_{2}^\top`$ and $`R=\|B/c^2-T\|_F^2`$. The fit minimizes Frobenius distance to $`B/c^2`$ among unit outer products, since all have norm one. Comparing with $`T`$ and applying the triangle inequality gives

```math
2(1-a_{1}a_{2})=\|v_1v_2^\top-T\|_F^2
\le 4R.
```

Since $`a_{1}a_{2}\le (a_1+a_2)^2/4\le (a_1+a_2)/2`$, we also have

```math
\frac{1-a_1}{2}+\frac{1-a_2}{2}\le 2R.
```

Given the pilots, the early error probabilities at each remaining site are $`e_j=p+c(1-a_j)/2`$. The two errors are conditionally independent. An incorrect agreement requires both errors, so its probability is

```math
e_1e_2\le ((e_1+e_2)/2)^2\le(p+R)^2.
```

A disagreement has conditional probability

```math
\frac{1-c^2 a_{1}a_{2}}{2}\le 2p+R.
```

The common calibration can correlate errors across sites. This is why we need a fourth moment of the pilot fluctuations. Each entry of $`B-\mathbb E B`$ averages $`k`$ independent centered signs. Its variance is at most $`1/k`$ and its fourth moment at most $`3/k^2`$. Indeed a centered sign of original mean $`z`$ has fourth moment $`1+2z^2-3z^4\le3`$. In the fourth power of the sum only single-index and paired terms survive, bounded together by $`3k+3k(k-1)`$. Summing over the four entries and using Cauchy–Schwarz gives

```math
\mathbb E R\le \frac4{kc^4},\qquad
\mathbb E R^2\le \frac{48}{k^2c^8}.
```

Define

```math
\begin{aligned}
d&=2p+\frac4{kc^4},\\
b&=p^2+\frac{8p}{kc^4}+\frac{48}{k^2c^8}.
\end{aligned}
```

Then $`\mathbb E D\le Nd`$. Markov's inequality bounds the chance of stopping early by $`2d`$, and a union bound puts the probability of any incorrect agreement at most $`Nb`$.

## Why the last phase can be learned accurately

Condition on a complete first-two-shot record with $`A\ge N/2`$ and all agreements correct against $`\sigma s_i`$. The selection of these sites used no third-shot outcomes. On this record $`t_i=\sigma s_i`$, so each calibrated sign product has mean equal to the corresponding coordinate of $`c\sigma u_3`$. Each group has at least $`N/8`$ sites. Thus, with expectations conditional on this record,

```math
\mathbb E\|w-c\sigma u_3\|^2\le 16/N.
```

The vector $`cv_3`$ is a nearest point to $`w`$ on the circle of radius $`c`$, even in the zero-vector tie. Comparing with $`c\sigma u_3`$ gives

```math
\|v_3-\sigma u_3\|\le 2\|w-c\sigma u_3\|/c.
```

Each unresolved site therefore has error probability at most

```math
p+\frac c4\,\mathbb E\|v_3-\sigma u_3\|^2
\le p+\frac{16}{Nc}.
```

A union bound over these sites, followed by averaging the record and adding the earlier bad events, proves

```math
\begin{aligned}
P_{\mathrm{err}}&\le Nb+2d\\
&\quad +(m+Nd)\left(p+\frac{16}{Nc}\right).
\end{aligned}
```

This calculation only needs the unconditional mean of $`D`$. It does not assume that a small disagreement count is independent of good calibration.

## Choosing the pilot count

In the clean case with $`m\le n/2`$, the bound is $`O(n/m^2+m/n)`$. A larger pilot set reduces the chance of a wrong agreement but leaves more labels for the final phase estimate. Taking $`m\asymp n^{2/3}`$ balances these costs.

With noise, for $`m\le n/2`$ the bound simplifies to

```math
O\!\left(n(p+1/m)^2 + m(p+1/n)\right).
```

For $`np^2\le1`$, choose $`m`$ nearest to

```math
\left(\frac{n^2}{1+np}\right)^{1/3}
```

among positive multiples of four. For large $`n`$ this gives $`m\le n/2`$. Substituting and using $`2p/m\le p^2+1/m^2`$ yields

```math
P_{\mathrm{err}}=O(n^{-1/3}+(np^2)^{1/3}).
```

An upper bound on $`p`$ may replace it throughout the choice and guarantee. This proves sufficiency for vanishing noise in the stated regime. The argument makes no optimality claim for the error rate or for the pilot count.

## Numerical check

Run [calibration.py](../verification/calibration.py) from the repository root with Python and NumPy.

```bash
python3 verification/calibration.py
```

The simulation groups independent measurements into binomial counts. Given the two fitted axes and the phases, let $`q`$ be the conditional probability that an agreement equals $`s_i`$. With $`A`$ agreements, their probability of sharing a single orientation relative to the true signs is $`q^A+(1-q)^A`$. Mixed orientations force failure. Either homogeneous orientation gives the same distribution for the final accuracy because reversing the recorded signs reverses the third axis in law. After simulating that axis, the program raises its single-site accuracy to $`m+D`$ to score the entire unresolved set.

For example, with seed 2026 and 30,000 trials per size the estimated clean success was $`0.9022`$ at $`n=10^3`$ and $`0.9897`$ at $`n=10^6`$. The corresponding Monte Carlo standard errors were $`0.0008`$ and $`0.0001`$. These estimates average over random phases. The proof above applies even at fixed phases.
