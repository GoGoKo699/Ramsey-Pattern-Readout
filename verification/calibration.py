"""Estimate whole-word success of the three-shot calibration protocol.

The binomial draws aggregate independent qubit measurements. Conditional
probabilities integrate out the accepted signs and last readouts exactly.
Each trial has fresh uniform phases. See ../science/adaptive.md.
"""

import argparse

import numpy as np


def pilot_size(n, p):
    """Round to the nearest positive multiple of four."""
    target = (n * n / (1 + n * p)) ** (1 / 3)
    return 4 * max(1, int(target / 4 + 0.5))


def sign_mean(rng, count, mean):
    """Sample the average of count independent signs of given mean."""
    prob = np.clip((1 + mean) / 2, 0, 1)
    return 2 * rng.binomial(count, prob) / count - 1


def samples(rng, n, p, trials):
    """Return independent conditional success probabilities, one per trial."""
    if n < 16 or not 0 <= p <= 0.25:
        raise ValueError("Use n >= 16 and 0 <= p <= 0.25")
    m = pilot_size(n, p)
    bulk = n - m
    c = 1 - 2 * p
    phi = rng.uniform(0, 2 * np.pi, (3, trials))
    u, v, w = np.stack((np.cos(phi), np.sin(phi)), axis=-1)

    # Each pilot measures one of XX, XY, YX, YY on shots 1 and 2.
    means = c**2 * u[:, :, None] * v[:, None, :]
    raw = sign_mean(rng, m // 4, means)
    left, _, right_t = np.linalg.svd(raw)
    a = (u * left[:, :, 0]).sum(axis=1)
    b = (v * right_t[:, 0, :]).sum(axis=1)

    # Agreement can have either orientation relative to the true sign.
    q1 = np.clip((1 + c * a) / 2, 0, 1)
    q2 = np.clip((1 + c * b) / 2, 0, 1)
    plus, minus = q1 * q2, (1 - q1) * (1 - q2)
    agree = plus + minus
    count = rng.binomial(bulk, np.clip(agree, 0, 1))
    good = 2 * count >= bulk
    out = np.full(trials, 2.0 ** (1 - n))  # Uniform guess on abort.
    if not good.any():
        return out

    # Any mixture of orientations among accepted sites forces failure.
    size = count[good]
    same = (plus[good] / agree[good]) ** size
    same += (minus[good] / agree[good]) ** size

    # On either homogeneous branch, undo its sign in the probability
    # calculation. The zero-vector tie also has a symmetric distribution.
    axis_counts = np.stack((size // 2, size - size // 2), axis=1)
    w = w[good]
    estimate = sign_mean(rng, axis_counts, c * w)
    zero = (estimate == 0).all(axis=1)
    estimate[zero, 0] = rng.choice([-1, 1], zero.sum())
    estimate /= np.linalg.norm(estimate, axis=1, keepdims=True)
    final = np.clip((1 + c * (w * estimate).sum(axis=1)) / 2, 0, 1)
    out[good] = same * final ** (n - size)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n", type=int, nargs="+", default=[1000, 10000, 100000, 1000000])
    parser.add_argument("--p", type=float, default=0, help="independent flip probability")
    parser.add_argument("--trials", type=int, default=30000)
    parser.add_argument("--seed", type=int, default=2026)
    args = parser.parse_args()
    if args.trials < 2 or min(args.n) < 16 or not 0 <= args.p <= 0.25:
        parser.error("Use trials >= 2, n >= 16 and 0 <= p <= 0.25")
    rng = np.random.default_rng(args.seed)
    print(f"trials={args.trials} seed={args.seed} p={args.p:g}")
    print("       n   pilots   success    MC s.e.")
    for n in args.n:
        values = samples(rng, n, args.p, args.trials)
        se = values.std(ddof=1) / np.sqrt(args.trials)
        print(f"{n:8d} {pilot_size(n, args.p):8d} {values.mean():9.6f} {se:10.6f}")


if __name__ == "__main__":
    main()
