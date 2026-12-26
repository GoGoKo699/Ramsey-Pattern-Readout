"""Construct the physical density operators independently of the counting proof."""

from itertools import product
from math import comb, fsum, sqrt
import numpy as np


def physical(n, shots):
    """Average a grid of phases, then compute a square-root POVM on the support."""
    bits = np.array(list(product((0, 1), repeat=n)))
    grid = np.arange(n + 1) * (2 * np.pi / (n + 1))
    # No nonzero weight difference is a multiple of n+1.
    states = []
    for x in bits[::2]:
        rows = []
        for phase in grid:
            row = np.array([1])
            for bit in x:
                row = np.kron(row, [1, (-1)**bit * np.exp(1j * phase)]) / sqrt(2)
            rows.append(row)
        rho = np.transpose(rows) @ np.conj(rows) / len(grid)
        state = rho
        for _ in range(shots - 1):
            state = np.kron(state, rho)
        states.append(state)
    average = sum(states) / len(states)
    d, u = np.linalg.eigh(average)
    pos = d > 1e-10
    v = u[:, pos]
    inv = (v / np.sqrt(d[pos])) @ v.conj().T
    povm = [inv @ state @ inv / len(states) for state in states]
    np.testing.assert_allclose(sum(povm), v @ v.conj().T, atol=1e-11, rtol=0)
    scores = [np.trace(m @ rho).real for m, rho in zip(povm, states)]
    assert np.ptp(scores) < 1e-11
    # A feasible dual with the same trace checks optimality separately.
    dual = sum(rho @ m for rho, m in zip(states, povm)) / len(states)
    np.testing.assert_allclose(dual, dual.conj().T, atol=1e-11, rtol=0)
    for rho in states:
        assert np.linalg.eigvalsh(dual - rho / len(states))[0] > -1e-11
    return scores[0]


def counting(n):
    """Two-shot formula with exact integer multiplicities."""
    def choose(m, r):
        return comb(m, r) if 0 <= r <= m else 0
    def score(k, ell):
        terms = []
        counts = 0
        for h in range((k + ell) % 2, n + 1, 2):
            a = (k - ell + h) // 2
            size = choose(h, a) * choose(n - h, k - a)
            counts += comb(n, h) * size
            terms.append(comb(n, h) * sqrt(size))
        assert counts == comb(n, k) * comb(n, ell)
        return fsum(terms)**2
    return fsum(score(k, ell) for k in range(n+1)
                for ell in range(n+1)) / 2**(3*n-1)


if __name__ == "__main__":
    print(" n   one shot      two shots     4n times two-shot error")
    for n in (1, 2, 3, 4, 8, 16, 32, 64, 128):
        one, two = 2 * comb(2*n, n) / 4**n, counting(n)
        if n <= 4:
            for shots, target in enumerate((one, two), 1):
                assert abs(physical(n, shots) - target) < 1e-11
        print(f"{n:3d}  {one:.9f}   {two:.9f}   {4*n*(1-two):.7f}")
