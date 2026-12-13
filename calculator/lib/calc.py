"""Mathematical utilities for centrifugal pump sizing.
Author: Aiman Ouardi
"""

import math


def bisect(f, a, b, err=1e-4):
    """Find the root of f(x) = 0 in the interval [a, b] using the bisection method."""
    fa = f(a)
    fb = f(b)

    if math.isnan(fa) or math.isnan(fb):
        raise ValueError("Function returned NaN at the interval endpoints.")
    if fa == 0:
        return a
    if fb == 0:
        return b
    if fa * fb > 0:
        raise ValueError(
            f"No root guaranteed in interval [{a:.4f}, {b:.4f}]: "
            f"f(a)={fa:.4f}, f(b)={fb:.4f} have the same sign."
        )

    n_max = 100
    x = (a + b) * 0.5
    for _ in range(n_max):
        x = (a + b) * 0.5
        fx = f(x)
        if math.isnan(fx):
            raise ValueError("Invalid value (NaN) encountered during bisection.")
        if abs(b - a) < err or fx == 0:
            return x
        if fa * fx < 0:
            b = x
        else:
            a = x
            fa = fx
    return x


def rad2deg(rad, decimals=2):
    """Convert radians to degrees (scalar or list)."""
    if isinstance(rad, list):
        return [round(math.degrees(i), decimals) for i in rad]
    return round(math.degrees(rad), decimals)


def deg2rad(deg):
    """Convert degrees to radians (scalar or list)."""
    if isinstance(deg, list):
        return [math.radians(i) for i in deg]
    return math.radians(deg)
