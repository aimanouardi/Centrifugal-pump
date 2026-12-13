"""Shaft and impeller hub sizing methods.
Author: Aiman Ouardi
"""

import math
from . import constants as CN


def angular_velocity(rpm):
    """Angular velocity [rad/s]."""
    return 2.0 * math.pi * rpm / 60.0


def power(eta_tot, flow, head):
    """Mechanical power absorbed at the shaft [W]."""
    return (CN.RHO * flow * CN.G * head) / eta_tot


def torque(power_w, omega):
    """Shaft torsional torque [Nm]."""
    return power_w / omega


def shaft_diameter(torque_nm, tau_adm_mpa, coef=1.0):
    """Minimum shaft diameter [m] under pure torsion."""
    return ((16.0 * coef * torque_nm) / (math.pi * (tau_adm_mpa * 1e6))) ** (1.0 / 3.0)


def hub_diameter(d_sh, wt_ratio=2.5):
    """Implicit equation for hub diameter (Wt_hub / Wt_shaft = wt_ratio)."""
    return lambda d_hu: (d_hu ** 4 - d_sh ** 4) / d_hu - wt_ratio * (d_sh ** 3)
