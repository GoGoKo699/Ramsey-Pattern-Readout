"""Finite checks of the posterior and likelihoods in ../science/separated.md."""

from functools import reduce

import numpy as np


def power(matrix, k):
    return reduce(np.kron, [matrix] * k)


def equator(angle):
    """Columns are the two sign states for one shot."""
    phase = np.exp(1j * angle)
    return np.array([[1, 1], [phase, -phase]]) / np.sqrt(2)


def leaves(sizes, history=0):
    """Projective block bases with a diagonal phase depending on past outcomes."""
    if not sizes:
        yield ()
        return
    basis = power(np.kron(equator(-0.30), equator(0.65)), sizes[0])
    rows = np.arange(len(basis)) / len(basis)
    basis *= np.exp(1j * (0.2 + history % 5 / 10) * rows**2)[:, None]
    for j, vector in enumerate(basis.T):
        for tail in leaves(sizes[1:], history * len(basis) + j):
            yield (vector,) + tail


def check(sizes):
    p, q = 0.75, -0.45
    # Direct physical input. Keep equal signs in both shots at each site.
    pair = np.kron(equator(p + q), equator(p - q))[:, [0, 3]]
    words = power(pair, sum(sizes))

    # Independent expansion in the P,Q planes, then a Walsh transform.
    P = [np.exp(-1j * p), 0, 0, np.exp(1j * p)]
    Q = [0, np.exp(-1j * q), np.exp(1j * q), 0]
    planes = np.array([P, Q]).T / np.sqrt(2)
    references = power(planes, sum(sizes))[:, [0, -1]]
    walsh = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    blocks = [(power(planes, k), power(walsh, k)) for k in sizes]
    D = 2 ** max(sizes)
    alpha = 1 / max(4, D + 1)
    records = []
    for leaf in leaves(sizes):
        v = reduce(np.kron, leaf)
        joint = abs(v.conj() @ words) ** 2 / words.shape[1]
        prior, posterior = 1.0, np.ones(1)
        R, T = np.ones(2), np.ones(2)
        for vector, (U, W) in zip(leaf, blocks):
            z = vector.conj() @ U
            prior *= np.linalg.norm(z) ** 2 / len(z)
            w = z / np.linalg.norm(z)
            posterior = np.kron(posterior, abs(W @ w) ** 2)
            r = len(z) * abs(w[[0, -1]]) ** 2  # all-P and all-Q
            R *= r
            T *= (1 - alpha * r) / (1 - alpha)

        np.testing.assert_allclose(prior * posterior, joint, atol=1e-14, rtol=1e-11)
        direct = abs(v.conj() @ references) ** 2
        np.testing.assert_allclose(prior * R, direct, atol=1e-14, rtol=1e-11)
        H = posterior.max()
        # Reversing the binary word index pairs every word with its complement.
        assert (posterior + posterior[::-1]).max() <= H + 2.0 ** -len(sizes) + 1e-13
        records.append((prior, H, R, T))

    prob, H, R, T = map(np.asarray, zip(*records))
    # Both changes of measure must normalize for both choices of plane.
    means = np.r_[prob.sum(), prob @ R, prob @ T]
    np.testing.assert_allclose(means, 1.0, atol=1e-12, rtol=0)
    good = prob * (H > (1 - 1 / D) ** 2)
    assert 0 < good.sum() < 1
    lhs = good @ (R**alpha * T ** (1 - alpha))
    assert np.all(lhs <= (good @ R) ** alpha + 1e-12)
    print(f"{sizes}  outcomes={len(prob)}  Pr(G)={good.sum():.6f}  checks passed")


if __name__ == "__main__":
    for partition in [(1, 1, 1), (2, 1), (1, 2, 1)]:
        check(partition)
