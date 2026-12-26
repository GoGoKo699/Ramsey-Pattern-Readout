# A circuit for two snapshots

The [collective optimum](collective.md) is attainable on the $`2n`$ supplied qubits with $`O(\log(n+1))`$ clean work qubits and $`O(n^3\log(n+1))`$ ideal one- and two-qubit gates. The circuit uses arbitrary connectivity and classical control after measuring two row weights. It needs no quantum random-access memory and no reference aligned to the unknown phases in the [model](model.md).

The key step is to erase the first row while keeping the XOR in the second. The first row, conditional on that XOR, consists of two interleaved uniform fixed-weight states. A reversible scan prepares them, so running the scan backwards erases them.

## Which strings must be erased?

Measure only the two row weights $`k,\ell`$, then apply a CNOT from each first-row bit to its partner in row two. Call the resulting rows $`b,y`$. The original second row was $`b\oplus y`$. For $`h=|y|`$, let $`a`$ count the ones in $`b`$ at positions with $`y_i=1`$. The second weight satisfies $`\ell=k+h-2a`$, so

```math
a=\frac{k-\ell+h}{2},\qquad
N_h=\binom ha\binom{n-h}{k-a}.
```

A binomial coefficient with a nonintegral or out-of-range lower index is zero. Each particular $`y`$ of weight $`h`$ admits $`N_h`$ possible first rows. Write $`|F_y\rangle`$ for their uniform positive superposition whenever $`N_h\gt 0`$. With $`L=\binom nk\binom n\ell`$, the state after the CNOTs is

```math
\sum_{y:N_{|y|}\gt 0}
(-1)^{x\cdot y}\sqrt{\frac{N_{|y|}}{L}}
\,|F_y\rangle|y\rangle.
```

Counting original pairs in two ways gives $`\sum_h\binom nh N_h=L`$. In particular $`q_{k,\ell}(y)=N_{|y|}/L`$. In the finite-size optimum the factor $`L`$ cancels against the block probability $`L/4^n`$. This gives a sum over only three integer indices,

```math
P_{n,2}=2^{1-3n}\sum_{k,\ell=0}^n
\left(\sum_{h=0}^n\binom nh\sqrt{N_h}\right)^2.
```

**Why keep the XOR weight coherent?** For $`n=3`$ and $`k=\ell=1`$, three pairs have XOR zero. Each of the three weight-two XORs arises twice. In the Walsh readout the correct amplitude is $`(\sqrt3+3\sqrt2)/6`$. Recording $`h`$ destroys interference between the two contributions and reduces conditional success to $`(3+18)/36=7/12`$.

## A reversible preparation, used in reverse

Keep $`y`$ unchanged as a control. Define a unitary $`V`$ starting on a blank first row and blank work bits. For each class $`c\in\{0,1\}`$, use counters $`m_c`$ for slots left and $`r_c`$ for ones still required among sites with $`y_i=c`$.

**1. Initialize the counters.** Count $`h`$ into $`m_1`$. Use it to initialize $`m_0=n-h`$, $`r_1=a`$ and $`r_0=k-a`$. For unsupported weights set both desired counts to zero. They have no amplitude in the input state.

**2. Prepare the next bit.** Visit sites $`i=1,\ldots,n`$. Select class $`c=y_i`$ coherently. With $`m=m_c`$ and $`r=r_c`$, apply $`R_y(2\arcsin\sqrt{r/m})`$ to the unused first-row bit. Its action on zero is

```math
|0\rangle\longmapsto
\sqrt{1-r/m}\,|0\rangle+\sqrt{r/m}\,|1\rangle.
```

Use the identity for invalid counter inputs. On every reachable branch $`1\le m`$ and $`0\le r\le m`$. In particular $`r=0`$ and $`r=m`$ produce deterministic bits with positive amplitude.

**3. Update the counters.** After each rotation, decrement $`m_c`$ and, controlled on the emitted bit being one, decrement $`r_c`$. Use modular arithmetic, which is reversible on the entire register and never wraps on a valid branch.

For a class initially requiring $`r`$ ones in $`m`$ slots, the squared amplitude of any permitted sequence is $`r!(m-r)!/m!`$. Indeed, the denominators count down all slots while the two numerators count down ones and zeros separately. The two classes multiply, even when interleaved. All amplitudes are positive and every counter ends at zero. Therefore on supported labels,

```math
V|0^n\rangle|y\rangle|0\rangle_{\mathrm{work}}
=|F_y\rangle|y\rangle|0\rangle_{\mathrm{work}}.
```

**Decode.** Apply $`V^\dagger`$ to the actual two rows with clean work bits. Start the counters at zero, scan in reverse order and undo both decrements at each site **before** applying the inverse rotation. This reconstructs the initial counters and clears row one. Undo the initialization, including the count of $`h`$. Every supported label now has exactly the same blank first row and work bits.

XOR the first $`n-1`$ label bits into the last, leaving that bit at the known parity $`(k+\ell)\bmod 2`$. Apply Hadamards to the first $`n-1`$ bits and measure. Append a zero to obtain the representative with last bit zero. No step has learned which supported $`y`$ occurred.

## Resource accounting

Let $`d=\lceil\log_2(n+1)\rceil`$. The following upper bounds are for the executed branch, uniformly over $`k,\ell`$. Arbitrary one- and two-qubit unitaries count as single gates. Measurements and classical processing are separate.

* **Counters.** Four $`d`$-bit counters plus $`2d`$ reusable clean bits suffice. Before computing the XOR, two counters accumulate the row weights through controlled increments. Measure those counters, record $`2d`$ classical bits and reset them by conditional bit flips. The row superposition within each weight block survives. The same counter space is available for $`V^\dagger`$.
* **Initialization.** In the forward direction, $`n`$ controlled increments compute $`m_1`$. For each of the $`n+1`$ possible values, test equality, XOR the three known constants into the other counters and undo the test. The control register stays intact. The constants are computed classically from $`k,\ell`$ and the loop index. This costs $`O(nd)`$ gates beyond the increments.
* **Updates.** For increment, visit counter bits from most to least significant, flipping a bit when all lower bits are one and the external controls hold. For decrement, test that the lower bits are zero. A conjunction of $`O(d)`$ controls costs $`O(d)`$ gates including its reversal. Thus each update costs $`O(d^2)`$. There are at most four controlled decrements per site, two possible updates for each class, in addition to the three passes that count weights. The total update cost is $`O(nd^2)`$.
* **Rotations.** At each site explicitly loop over both classes and $`1\le r\le m\le n`$, skipping the identity for $`r=0`$. This gives $`n^2(n+1)`$ conditional rotations over the whole scan. Each case tests $`q=2d+1`$ bits, namely the class bit and its two counters. Compute the conjunction by a chain of $`q-1`$ Toffolis into clean bits, use one controlled rotation and undo the chain. At most $`2q`$ extra bit flips handle negative controls. The counters stay fixed throughout the loop at a site. The equality tests and the explicit gate sequence replace any memory lookup.
* **Output.** The initial XOR, parity reduction and final Hadamards together use $`3n-2`$ gates, followed by $`n-1`$ readout bits.

For the rotation count, a Toffoli costs at most five such two-qubit gates. Choose $`W^2=X`$. With control bits $`u,v`$, apply $`W^v`$, then $`W^{-(u\oplus v)}`$, then $`W^u`$ to the target. Two CNOTs temporarily replace $`v`$ by $`u\oplus v`$ for the middle gate and restore it. The net exponent is $`2uv`$. Thus each rotation case costs at most $`10(q-1)+1+2q=24d+3`$ gates. The full upper bound is

```math
(24d+3)n^2(n+1)+O(nd^2)
```

with at most $`6d`$ additional qubits. This count charges all rotation cases, including ones skipped on particular basis inputs. It gives a polynomial implementation without an optimality claim about gate count or depth.

## Precision and scope

The exact circuit allows the indicated real angles. Suppose all other gates are exact and each controlled rotation differs by at most $`\eta`$ in operator norm, including any relative phase on its active branch. Telescoping the product gives a state-vector error at most $`n^2(n+1)\eta`$ in each weight block. Trace distance for pure states is bounded by this vector error, so the success probability changes by at most the same amount after averaging. Taking $`\eta=n^{-5}`$ keeps the change at $`O(n^{-2})`$. Rounding rotation angles to $`O(\log n)`$ fractional bits with a sufficient constant achieves that accuracy. The count excludes compilation into a fixed discrete gate set and physical routing.

Sequential fixed-weight preparation is a standard Dicke-state construction. See [Raveh and Nepomechie, Appendix A](https://arxiv.org/pdf/2408.04729) and [related work](../references/RELATED_WORK.md). Here the class assignments, slot counts and desired weights all depend coherently on the XOR. The explicit circuit claim is for two snapshots only.
