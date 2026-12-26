"""Exact classical oracle bound and physical pilot refinement checks."""
from fractions import Fraction
from itertools import product
from math import cos, sin, sqrt
import numpy as np


def majority(t, p):
    wrong = Fraction()
    for errors in product((0, 1), repeat=t):
        r = sum(errors)
        loss = Fraction(1, 2) if 2*r == t else int(2*r > t)
        wrong += p**r * (1-p)**(t-r) * loss
    return wrong


def equator(angle, bit):
    return np.array([1, (-1)**bit * np.exp(1j * angle)]) / sqrt(2)


def response(bit, phase, analyzer, p):
    return sum(mass * (2*abs(np.vdot(equator(analyzer, 0),
                    equator(phase, bit ^ flip)))**2-1)
               for flip, mass in enumerate((1-p, p)))


if __name__ == "__main__":
    total = 0
    for p in (Fraction(0), Fraction(1, 109), Fraction(1, 4), Fraction(1, 2)):
        assert majority(2, p) == p
        assert majority(3, p) == 3*p*p-2*p**3
        p = float(p)
        for bit, u, v, h in product((0, 1), (-.4, .03), (-.21, .5), (.03, .15)):
            plus, minus = [response(bit, u, tilt, p)*response(bit, v, 0, p)
                           for tilt in (h, -h)]
            corr = (plus-minus)/(2*sin(h))
            assert abs(corr - (1-2*p)**2*sin(u)*cos(v)) < 1e-12
            total += 1
    print("Majority identities passed. Refinement means checked:", total)
