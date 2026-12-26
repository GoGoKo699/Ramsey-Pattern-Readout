# The collective optimum

A single snapshot leaves a large ambiguity. Two snapshots of the same word resolve it with high probability, even though each snapshot has a fresh unknown phase. The useful variable is the bitwise XOR of the rows in the computational basis. The more uniform its conditional distribution on the allowed parity class, the easier it is to read the word.

Let $`P_{n,t}`$ denote optimal whole-word success modulo complement in the [model](model.md). For every $`n\ge 1`$,

```math
P_{n,1}=\frac{2\binom{2n}{n}}{4^n}
\sim \frac{2}{\sqrt{\pi n}}.
```

For each fixed integer $`t\ge 2`$ as $`n\to\infty`$,

```math
1-P_{n,t}=\frac{1}{4n^{t-1}}
+O_t\!\left(n^{-2(t-1)}\right).
```

These optima hold for the uniform prior and for the worst word. The [two-snapshot decoder](decoder.md) attains the finite-size optimum at $`t=2`$ with a polynomial number of gates.

## Exact reduction for any number of snapshots

Write $`M=2^{n-1}`$ and choose the representative with $`x_n=0`$. A row indexed by a basis string $`b`$ has amplitude

```math
2^{-n/2} e^{i\phi |b|}(-1)^{x\cdot b}.
```

Averaging over the phase sets the matrix elements between different weights to zero and leaves those within a weight unchanged. Independence across rows therefore gives mutually orthogonal blocks indexed by the vector of weights $`K=(K_1,\ldots,K_t)`$. Their probabilities are independent of the word, with independent $`K_j\sim\mathrm{Bin}(n,1/2)`$. A receiver may measure these weights first. Indeed, any measurement has the same statistics if one discards its off-block entries, and arbitrary measurements within each block can be combined.

Fix the weights. To count amplitudes, draw independent uniform strings $`B_j`$ of weights $`K_j`$. Define

```math
Y=B_1\oplus\cdots\oplus B_t,\qquad
q_K(y)=\Pr(Y=y\mid K).
```

Write $`p=\sum_j K_j\bmod 2`$ and $`C_p=\{y:|y|\equiv p\bmod 2\}`$. All possible XORs lie in this set of size $`M`$. Each tuple of rows has the same amplitude magnitude, with sign $`(-1)^{x\cdot Y}`$. The uniform unit vectors over tuples with distinct XORs are orthogonal because their supports are disjoint. Mapping each such vector to its XOR label gives the pure block state

```math
|\psi_x\rangle=\sum_{y\in C_p}
\sqrt{q_K(y)}\,(-1)^{x\cdot y}|y\rangle.
```

An isometry preserves the discrimination problem. Effects can be restricted to the support and extended arbitrarily on any added zero-amplitude labels. The classical draws above describe counts. Measuring all the individual bits in the computational basis would destroy the signs.

**Readout.** The first $`n-1`$ coordinates specify $`y`$ within $`C_p`$, and the last bit contributes no sign for our representative. Erase that bit reversibly using parity and apply Hadamards to the others. The amplitude at the correct answer is $`M^{-1/2}\sum_y\sqrt{q_K(y)}`$, independent of the word.

**Optimality.** For any measurement with effects $`E_x`$ summing to the identity on the label space, form a vector with components $`\sqrt{E_x}|\psi_x\rangle`$ in a direct sum over guesses. Its squared norm is $`M`$ times the conditional average success. In its expansion over $`y`$, the vector multiplying $`\sqrt{q_K(y)}`$ has squared norm

```math
\sum_x\|\sqrt{E_x}|y\rangle\|^2=1.
```

The signs do not affect this norm. By the triangle inequality the norm is at most $`\sum_y\sqrt{q_K(y)}`$. No measurement beats the Hadamard readout on average. Since that readout equalizes all words, it is also minimax. The finite-size answer is

```math
P_{n,t}=\mathbb E_K\!
\left[\frac{1}{M}
\left(\sum_{y\in C_p}\sqrt{q_K(y)}\right)^2\right].
```

The inner score is the squared Bhattacharyya coefficient, or squared affinity, of $`q_K`$ with the uniform distribution on $`C_p`$. Before conditioning, the XOR is uniform on the full cube even with a single snapshot. Conditioning captures the information the receiver has about the weights.

## Finite-size checks

* One row gives a uniform distribution on $`\binom nk`$ strings and conditional success $`\binom nk/M`$. Averaging uses $`\sum_k\binom nk^2=\binom{2n}n`$. Stirling's formula gives the stated asymptotic.
* At $`n=1`$ there is one answer. At $`n=2`$ one row of weight one suffices for a uniform XOR on the parity class. Otherwise the XOR is deterministic. Hence $`P_{2,t}=1-2^{-t-1}`$, in particular $`P_{2,2}=7/8`$.
* For $`n\ge 2`$ and finite $`t`$, a block with every weight zero has positive probability and success $`1/M`$. The threshold concerns convergence to one.

## Why the leading error is a quarter of the first Fourier level

Let $`U`$ be uniform on $`C_p`$ conditional on $`K`$. Below, $`\mathbb E_U`$ averages only the label and $`\mathbb E`$ averages first over that label and then over weights. Put

```math
\delta(y)=M q_K(y)-1,\qquad
g(z)=(\sqrt{1+z}-1)^2.
```

The conditional mean of $`\delta`$ is zero. With $`s_K=\mathbb E_U g(\delta)`$ the conditional affinity is $`1-s_K/2`$. Consequently

```math
1-P_{n,t}=\mathbb E g(\delta)
-\tfrac14\mathbb E_K s_K^2.
```

We will control both terms without assuming that every block is close to uniform.

### Fourier coefficients on one parity class

Use the characters $`\chi_S(y)=(-1)^{\sum_{i\in S}y_i}`$. On $`C_p`$ complementary subsets give the same character up to the sign $`(-1)^p`$. Every nonempty proper subset has mean zero, since flipping one bit inside and one outside preserves parity and reverses the sign. Thus one character per complementary pair gives an orthonormal basis, including one constant.

For $`|S|=r`$ let $`h_r(k)`$ be the mean of $`\chi_S`$ on the weight-$`k`$ slice. For a uniform unrestricted word $`B`$ the average of all level-$`r`$ characters is symmetric, so

```math
h_r(|B|)=\binom nr^{-1}
\sum_{|S|=r}\chi_S(B).
```

Orthogonality on the full cube gives $`\mathbb E h_r(|B|)^2=1/\binom nr`$. For nonconstant characters the coefficient of $`\delta`$ is $`\mathbb E_U[\delta\chi_S]=\prod_j h_r(K_j)`$, by independence of the rows defining the XOR. Parseval and independence of the weights yield

```math
\mathbb E\delta^2
=\tfrac12\sum_{r=1}^{n-1}\binom nr^{1-t}.
```

The half counts each complementary pair once, including at the middle level.

### The singleton term

Take $`n\ge 6`$ for this asymptotic argument. Set $`a=t-1\ge 1`$ and write $`\delta=D+R`$, with

```math
D=\left[\prod_{j=1}^t(1-2K_j/n)\right]
\sum_{i=1}^n(-1)^{y_i}.
```

This is the projection onto the singleton characters. In particular $`\mathbb E_U DR=0`$ and $`\mathbb E D^2=n^{-a}`$. Comparing all levels from three through $`n-3`$ to level three gives

```math
\mathbb E R^2\le
\binom n2^{-a}+n\binom n3^{-a}
=O_t(n^{-2a}).
```

Under $`U`$, any proper subset of the label bits is fair and independent. Each monomial of degree at most four involves at most four bits. Thus the sum of signs over all sites has the same first four moments as an unrestricted sum. Its third moment is zero and its fourth is $`3n^2-2n`$ by pairing indices. Each weight factor is an independent copy of an unrestricted sign sum divided by $`n`$. Hence $`\mathbb E D^3=0`$ and

```math
\mathbb E D^4=(3n^2-2n)
\left(\frac{3n^2-2n}{n^4}\right)^t
=O_t(n^{-2a}).
```

### Passing from squared density error to success

A pointwise estimate avoids any fourth-moment assumption on the higher levels. For $`z=D+R\ge -1`$ and an absolute constant $`C`$,

```math
\begin{aligned}
g(z)&=\tfrac14 D^2+\tfrac12 DR
-\tfrac18 D^3+e,\\
|e|+g(z)^2&\le C(R^2+D^4).
\end{aligned}
```

To see this, first take $`|R|\le |D|\le 1/4`$. Then $`|z|\le 1/2`$, where Taylor's formula gives $`g(z)=z^2/4-z^3/8+O(z^4)`$. Replacing $`z^3`$ by $`D^3`$ costs at most $`7D^2|R|`$, bounded by a constant times $`D^4+R^2`$. Also $`g(z)^2\le z^4`$. Outside this region, $`D^2\le R^2+16D^4`$. Rationalizing the square root gives $`g(z)\le\min(z^2,|z|)`$ all the way to $`z=-1`$, so both $`g(z)`$ and its square are at most $`z^2`$. The remaining polynomial terms obey the same required bound using $`2|DR|\le D^2+R^2`$ and $`2|D|^3\le D^2+D^4`$.

On averaging, the cross term vanishes by orthogonality and the cubic by symmetry of the low moments. The expected remainder is $`O_t(n^{-2a})`$. Jensen's inequality gives $`\mathbb E_K s_K^2\le\mathbb E g(\delta)^2=O_t(n^{-2a})`$. Substitution gives the leading error $`\mathbb E D^2/4=1/(4n^{t-1})`$ as claimed.

## Provenance

Hainzer and colleagues give the phase-averaged Ramsey family and its projection onto fixed weights. The one-row value follows directly by doubling the zero-reference absolute-sign benchmark in *Streaming Phase Reference Readout*, since the two orientations are indistinguishable. The pure-state measurement above is the geometrically uniform square-root measurement of Eldar and Forney, also treated by Zhou and colleagues. Its use here follows the projection to pure blocks. The slice identity is standard Krawtchouk orthogonality, as in Collevecchio and Griffiths. See [related work](../references/RELATED_WORK.md) for sources and scope.
