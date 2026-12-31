# Exact whole-pattern success at critical noise

[Overview](../README.md) · [Starting result](noise.md) · [Finite check](../verification/check_critical_noise.py)

Use the [three-shot model](noise.md) with p√n → c finite, c ≥ 0. Revealing the phases and one anchor sign gives the upper bound (1−3p²+2p³)^(n−1), tending to exp(−3c²). The issue is whether estimating the axes consumes a nonvanishing part of the success probability.

Use the same [two-step axis refinement](noise.md) with one change. Take m near n^(9/20) pilots and L near n^(7/10) refinement sites, rounded to multiples of four. The identities needed are

    mp → 0,     L/m² → 0,     √n/L → 0.

This choice leaves fewer pilots needing the noisy third exposure and still supplies enough data for the refinement. The procedure needs no c.

## The cost of the first two axes

The original moment estimates apply since p ≤ 1/m eventually, L ≥ m and L ≤ m³. The fourth moments of both corrected angle errors are O(L⁻²). False agreements among refinement sites cost O(L/m²) = o(1), with expected disagreement count O(L/m). On the bulk sites the first two answers have conditional error probabilities p+e₁,p+e₂ where eⱼ ≥ 0, E eⱼ = O(1/L) and E eⱼ² = O(1/L²).

Conditionally generate each of these bulk errors by a uniform variable. Couple to ideal errors by using the same variable at threshold p. The chance that any bulk site has two actual errors but not two ideal ones is at most

    n E[p(e₁+e₂)+e₁e₂] = o(1).

The expected number of sites with an extra first or second error is O(n/L). Most such errors merely request the third measurement.

## The last axis and the remaining decisions

Use the [agreement procedure](adaptive.md) to estimate the third axis. Too few agreements has probability o(1) by the disagreement expectation O(L/m+n(p+1/L)). On the event of no false agreement and sufficiently many agreements, the conditional mean squared angular error for shot three is O(1/n), since the agreement signs are correct and third specimens are independent of the first two outcomes. The probability of a false bulk agreement need not vanish. The coupling above charges such events to an ideal majority failure or to its vanishing error term. The conditioning here is only for estimating the last axis. Orientation is the one selected by the pilot fit. This conditioning uses only earlier outcomes and the fixed true signs.

Couple third errors on unresolved sites to independent ideal errors with threshold p. Draw these fresh uniforms separately from the agreement measurements. Extra third errors cost O((m+L/m+n(p+1/L))/n) = o(1). Ideal third errors on pilots and unresolved refinement sites cost at most p(m+O(L/m)) = o(1). On bulk sites where the actual first two decisions differ from their ideal versions, the chance of any ideal third error is O(pn/L) = o(1).

Apart from these exceptions, whenever the ideal three-vote majority is correct at every bulk site the protocol succeeds. Two first errors already count as an ideal failure, a single error is resolved by the third vote, and earlier pilot costs vanish. The ideal bulk probability is (1−3p²+2p³)^(n−m−L). It has the upper bound's limit. If p√n diverges, the revealed-axis bound already forces success to zero.
