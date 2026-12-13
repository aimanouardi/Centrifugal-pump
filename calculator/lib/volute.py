"""Geometric sizing methods for the circular spiral volute.
Author: Aiman Ouardi
"""

import math


def absolute_velocity_throat(c_2u):
    """Absolute velocity at the volute throat cross-section [m/s]."""
    return 0.5 * c_2u


def area(flow, c_thr, theta=2.0 * math.pi):
    """Volute cross-sectional area at angle theta [m^2]."""
    return (flow / c_thr) * (theta / (2.0 * math.pi))


def angle_theta(n, i):
    """Discretization angle along the volute [rad]."""
    return i * (2.0 * math.pi) / (n - 1)


def diameter(d_2):
    """Volute base circle diameter D3 [m]."""
    step = 1e-3 if d_2 >= 0.05 else 1e-4
    return round(1.1 * d_2 / step) * step


def width_min(b_2, a_thr):
    """Minimum volute width b3 [m] and cutwater transition angle theta3 [rad]."""
    step = 1e-3 if b_2 >= 0.01 else 1e-4
    b_3 = round(1.5 * b_2 / step) * step
    theta_3 = ((math.pi * b_3) ** 2) / (2.0 * a_thr)
    return b_3, theta_3


def width(theta, a_thr, b_3):
    """Circular volute cross-section diameter at angle theta [m]."""
    b = (2.0 * a_thr * theta / (math.pi ** 2)) ** 0.5
    if b > b_3:
        return b, theta
    return None
