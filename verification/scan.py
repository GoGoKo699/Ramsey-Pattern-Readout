"""Check the two-shot inverse scan in ../science/decoder.md with Python 3.10+.

Enumerate raw basis pairs through n=8, simulate the rotations and counters
on each XOR fiber, then test the effect of recording the XOR weight early.
The simulation treats controlled rotations as exact up to floating-point error.
"""

from collections import defaultdict
from math import comb, sqrt


def inverse_scan(n, y, rows):
    """Return the signed amplitude after clearing the row and all counters."""
    # Sparse keys contain the first row followed by m0, m1, r0, r1.
    state = {(b, 0, 0, 0, 0): 1 / sqrt(len(rows)) for b in rows}
    for i in reversed(range(n)):
        c = (y >> i) & 1
        out = defaultdict(float)
        for (b, *counts), amp in state.items():
            bit = (b >> i) & 1
            counts[c] += 1
            counts[2 + c] += bit
            p = counts[2 + c] / counts[c]
            cos, sin = sqrt(1 - p), sqrt(p)
            # Apply one column of the inverse rotation to this basis input.
            zero, one = (sin, cos) if bit else (cos, -sin)
            cleared = b ^ (bit << i)
            out[(cleared, *counts)] += amp * zero
            out[(cleared | (1 << i), *counts)] += amp * one
        state = {key: v for key, v in out.items() if abs(v) > 1e-14}

    k, ell = rows[0].bit_count(), (rows[0] ^ y).bit_count()
    h = y.bit_count()
    a = (k - ell + h) // 2
    assert len(rows) == comb(h, a) * comb(n - h, k - a)
    # Exactly this counter pattern maps to zero under inverse initialization.
    target = (0, n - h, h, k - a, a)
    assert len(state) == 1 and abs(state.get(target, 0) - 1) < 1e-12
    return state[target]


def main():
    cases = 0
    by_weight = defaultdict(float)
    for n in range(1, 9):
        for y in range(1 << n):
            fibers = defaultdict(list)
            for b in range(1 << n):
                fibers[b.bit_count(), (b ^ y).bit_count()].append(b)
            for (k, ell), rows in fibers.items():
                amp = inverse_scan(n, y, rows)
                cases += 1
                if (n, k, ell) == (3, 1, 1):
                    # For x=000, nine equiprobable pairs feed a 4-point Walsh readout.
                    by_weight[y.bit_count()] += amp * sqrt(len(rows) / 9) / 2

    coherent = sum(by_weight.values()) ** 2
    recorded = sum(v**2 for v in by_weight.values())
    assert abs(coherent - ((sqrt(3) + 3 * sqrt(2)) / 6) ** 2) < 1e-12
    assert abs(recorded - 7 / 12) < 1e-12 and recorded < coherent
    print(f"Passed {cases} inverse scans for n=1 through 8.")
    print(f"n=3, k=ell=1   coherent {coherent:.9f}   recorded h {recorded:.9f}")


if __name__ == "__main__":
    main()
