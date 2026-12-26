# A two-shot ceiling for separated measurements

In the [Ramsey model](model.md), the two qubits at site $`j`$ have equatorial angles $`\phi_1+\pi x_j`$ and $`\phi_2+\pi x_j`$. The two offsets are independent and uniform on the circle, shared across sites and hidden from the receiver. The score is one for returning the entire word $`x`$ or its complement, and zero otherwise.

Fix a partition into $`M`$ nonempty blocks $`B_i`$ of at most $`b`$ sites each. Allow every positive operator-valued measure (POVM) whose decision effects are separable across this partition. A block may process both shots and all its sites jointly. This includes local operations with classical communication between blocks.

**Theorem.** Set $`D=2^b`$, $`c=(1-1/D)^2`$ and $`\alpha=1/\max\{4,D+1\}`$. For a uniform word, the probability of success satisfies

```math
P_{\mathrm{succ}}\le c+2^{-M}+O_b(M^{-\alpha/4}).
```

The constant is uniform over measurements and partitions. For fixed $`b`$, $`M\ge n/b`$ tends to infinity, so the limit superior is at most $`c`$, in particular at most $`1/4`$ for separate sites. Whether this ceiling is attainable remains open here. The same bounds hold for worst-case success since the minimum over words is at most the mean. The [three-shot protocol](adaptive.md) succeeds with probability tending to one even for separate sites.

## Two phase coordinates

Draw $`p,q`$ independently and uniformly on the circle and set $`\phi_1=p+q`$, $`\phi_2=p-q`$ modulo $`2\pi`$. The resulting pair is uniform because this map is a surjective torus homomorphism. Removing an overall phase, the state at one site is

```math
\frac{P(p)+(-1)^{x_j}Q(q)}{\sqrt 2},
```

where the vectors lie in orthogonal parity planes and

```math
\begin{aligned}
P(p)&=\frac{e^{-ip}|00\rangle+e^{ip}|11\rangle}{\sqrt2},\\
Q(q)&=\frac{e^{-iq}|01\rangle+e^{iq}|10\rangle}{\sqrt2}.
\end{aligned}
```

We compare the true ensemble with all sites prepared in $`Q(q)`$. The comparison removes all dependence on $`p`$, making highly confident decoding rare. For the true ensemble to produce a confident outcome much more often, some block of that outcome must have very little overlap with the all-$`Q`$ vector. Interchanging the two planes forces a second small overlap. These two losses give the squared ceiling.

## A posterior bound for each measurement outcome

Refine the decision effects into rank-one product effects, indexed by $`\ell`$, with block factors $`|v_i\rangle\langle v_i|`$ depending on $`\ell`$. The factors need not have unit trace. This finite refinement exists by finite-dimensional separability, convex decomposition into pure product states and absorption of weights into the vectors. There are only finitely many decisions, even when the original measurement has continuous outcomes.

For block $`i`$ let $`d_i=2^{|B_i|}`$. Index orthonormal vectors $`u_{i,S}`$ by subsets $`S\subseteq B_i`$, taking $`Q(q)`$ on $`S`$ and $`P(p)`$ elsewhere. At fixed $`p,q,\ell`$ write

```math
z_{i,S}=\langle v_i|u_{i,S}\rangle,
\qquad w_i=z_i/\|z_i\|.
```

The uniform word gives block state $`\rho_i=d_i^{-1}\sum_S |u_{i,S}\rangle\langle u_{i,S}|`$. Thus the true law $`\mathbb P`$ draws both phases and then the outcome with probability $`\prod_i(\|z_i\|^2/d_i)`$. We can omit zero-probability outcomes throughout.

Conditioning on both phases and the refined outcome can only help the decoder. The posterior over words factors by block. The probability of block word $`y`$ is

```math
|\langle h_{i,y},w_i\rangle|^2,\qquad
h_{i,y}(S)=\frac{(-1)^{\sum_{j\in S}y_j}}{\sqrt{d_i}},
```

by expansion in the orthonormal Walsh basis. Let $`m_i`$ be its maximum and put $`H=\prod_i m_i`$. The larger probability in a complementary pair is at most $`H`$. The smaller is at most their geometric mean, which is at most $`2^{-M}`$ since the two words differ on every block and the corresponding two block probabilities sum to at most one. Hence

```math
P_{\mathrm{succ}}\le \mathbb E_{\mathbb P}H+2^{-M}.
```

Work on $`G=\{H\gt c\}`$. There $`\sum_i(1-m_i)\le-\log H\lt L`$, with $`L=-\log c`$. For each block a maximizing Walsh vector $`h_i`$, multiplied by a suitable unit complex scalar, satisfies

```math
\|w_i-h_i\|^2=2(1-\sqrt{m_i})\le 2(1-m_i).
\qquad (1)
```

## A phase absent from the comparison state

Choose $`A=Q`$ or $`A=P`$. Write $`u_{i,A}`$ for the block vector using only $`A`$, and similarly for its coordinate. Under $`\mathbb P_A`$ draw the same phases but measure the product of these vectors. Each vector belongs to the support of $`\rho_i`$, so outcomes omitted under the true law also have zero probability here. The likelihood ratio relative to $`\mathbb P`$ is

```math
R_A=\prod_i r_{i,A},\qquad
r_{i,A}=d_i|w_{i,A}|^2\in[0,D].
```

We first show

```math
\mathbb P_A(G)=O_b(M^{-1/4}).
\qquad (2)
```

Take $`A=Q`$. Fix $`q`$ and an outcome $`\ell`$ of positive probability given $`q`$ under this law. Then $`p`$ remains uniform and every $`z_{i,Q}`$ is nonzero. In each block change one predetermined factor of the all-$`Q`$ vector to $`P`$ and call the new coordinate $`z'_i`$. The real part of $`z'_i/z_{i,Q}`$ has the form $`a_i\cos p+b_i\sin p`$ with real coefficients.

On $`G`$, at least half the blocks satisfy $`1-m_i\le 2L/M`$. In each such block, (1) places both normalized coordinates within $`2\sqrt{L/M}`$ of entries of the same phased Walsh vector. Those entries have magnitude $`1/\sqrt{d_i}`$ and ratio $`\pm1`$. For sufficiently large $`M`$, $`|w_{i,Q}|\ge 1/(2\sqrt D)`$, giving

```math
\min_{\sigma=\pm1}|z'_i/z_{i,Q}-\sigma|
\le 8\sqrt{DL/M}.
```

Uniformly in the coefficients, a real sinusoid of uniform angle lies within $`t`$ of either sign with probability $`O(\sqrt t)`$ for $`0\lt t\lt 1/2`$. Indeed its amplitude must be at least $`1-t`$. Dividing by that amplitude restricts the absolute cosine to an interval of length at most $`4t`$, and its density $`2/(\pi\sqrt{1-u^2})`$ integrates to $`O(\sqrt t)`$ there.

Taking $`t=8\sqrt{DL/M}`$, the expected fraction of blocks passing this sinusoid test is $`O_b(M^{-1/4})`$. Markov's inequality bounds the probability that at least half pass by twice this quantity. This proves (2) without independence between blocks. Exchanging $`P,p`$ with $`Q,q`$ proves the other case.

## What a small coordinate costs

For any $`k`$ distinct coordinates of a block with $`d_i|w_{i,S}|^2\le t\le1`$, Cauchy–Schwarz on the other coordinates gives

```math
\begin{aligned}
\sqrt{m_i}
&\le \sqrt{1-k/d_i}+k\sqrt t/d_i,\\
m_i&\le 1-k/D+3\sqrt t.
\end{aligned}
\qquad (3)
```

Let $`s_A=\min(1,\min_i r_{i,A})`$ and $`t=\max(s_P,s_Q)`$. If $`t\lt1`$, a coordinate of each type is small. In distinct blocks, (3) gives $`H\le(1-1/D+3\sqrt t)^2`$. In one block they are distinct coordinates, yielding $`H\le1-2/D+3\sqrt t`$. Since $`1-2/D\le c`$, both bounds imply

```math
(H-c)_+\le 15\sqrt t.
\qquad (4)
```

This also holds trivially at $`t=1`$. For either fixed type $`A`$, on $`G`$ at most two blocks have $`r_{i,A}\lt \tau`$ if $`\tau\in(0,1)`$ is chosen so small that $`(1-1/D+3\sqrt\tau)^3\lt c`$. Three such blocks would contradict (3).

## Transferring the comparison back to the true law

A small product $`R_A`$ alone need not force any one factor close to zero. A second comparison controls the accumulation of small deviations. In block $`i`$ use the state

```math
\widetilde\rho_{i,A}=
\frac{\rho_i-\alpha|u_{i,A}\rangle\langle u_{i,A}|}
{1-\alpha}.
```

It has trace one and is positive because $`\alpha\lt1/D\le1/d_i`$. The product of these states has the same support as the true mixture. Its likelihood ratio and normalization follow from the block probabilities and POVM completeness,

```math
T_A=\prod_i\frac{1-\alpha r_{i,A}}{1-\alpha},
\qquad \mathbb E_{\mathbb P}T_A=1.
```

Write $`r_i=r_{i,A}`$ and set

```math
F(r)=r^\alpha
\left(\frac{1-\alpha r}{1-\alpha}\right)^{1-\alpha}.
```

On $`[\tau,D]`$, $`\log F(r)\ge -C_b(r-1)^2`$ because its value and first derivative vanish at one and its second derivative is bounded throughout this interval. By (1),

```math
|r_i-1|\le(\sqrt D+1)\sqrt{2D(1-m_i)}.
```

Since $`\sum_i(1-m_i)\lt L`$ on $`G`$, the product of $`F(r_i)`$ over $`r_i\ge\tau`$ is bounded below by a positive constant depending only on $`b`$. Each of the at most two remaining factors is at least $`r_i^\alpha`$. Consequently, on $`G`$,

```math
R_A^\alpha T_A^{1-\alpha}
=\prod_i F(r_i)\ge C'_b s_A^{2\alpha},
\qquad C'_b\gt0.
```

Since $`2\alpha\le1/2`$, (4) bounds the excess on $`G`$ by a constant times $`s_P^{2\alpha}+s_Q^{2\alpha}`$. For each term, Hölder's inequality gives

```math
\begin{aligned}
\mathbb E_{\mathbb P}[\mathbf{1}_G s_A^{2\alpha}]
&\le (C'_b)^{-1}\mathbb P_A(G)^\alpha
  (\mathbb E_{\mathbb P} T_A)^{1-\alpha}\\
&=O_b(M^{-\alpha/4})
\end{aligned}
```

by (2). This proves the theorem.

## Checks and scope

The fourth root in the sinusoid test can arise even for a single fixed outcome. Take separate sites, $`q=0`$, and the same effect vector $`(P(0)+Q(0))/\sqrt2`$ at every site. Then

```math
1-m_i=\frac{(1-|\cos p|)^2}{2(1+\cos^2 p)}
\sim p^4/16 \quad (p\to 0).
```

Thus $`m_i^M\gt c`$ holds on intervals of width of order $`M^{-1/4}`$ near multiples of $`\pi`$. This checks the conditional estimate and says nothing about how often the outcome occurs.

At zero tolerance the first bound in (3) is sharp for $`k\lt d_i`$. Restrict a Walsh vector to the remaining coordinates and renormalize. In particular, for single sites a missing coordinate gives a fair bit, and the two different missing coordinates must occur on different sites. This explains the factor $`1/4`$ in the limiting bound.

The absent phase must be hidden when the measurement is chosen. With the offsets supplied in advance, even one shot can be read exactly in its own equatorial basis. The fixed partition matters because the second comparison uses a single product state across its blocks for every outcome. The argument gives no bound of this form for overlapping quantum operations between blocks or for a partition chosen separately for each outcome. A random choice of partition made independently before readout is covered by conditioning on the choice.
