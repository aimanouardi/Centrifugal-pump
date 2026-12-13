"""Continuous statistical correlations (Ventrone / Anderson) for centrifugal pumps.
Author: Aiman Ouardi
"""

import math
from . import constants as CN


def specific_speed(omega, flow, head):
    """Dimensionless specific speed K = omega * sqrt(Q) / (g * H)^(3/4)."""
    return omega * (flow ** 0.5) / ((CN.G * head) ** 0.75)


def rotational_speed(np, slip, hz):
    """Actual rotational speed [rpm] of an asynchronous induction motor."""
    return (120.0 * hz / np) * (1.0 - slip / 100.0)


def efficiency_base(cappa):
    """Reference statistical total efficiency as a function of K (0.15 <= K <= 1.3)."""
    k = max(0.15, min(1.3, cappa))
    eta = 0.6680 - 0.1050 * (math.log(k / 0.6800) ** 2)
    return max(0.30, min(0.85, eta))


def efficiency_corrected(eta_base, flow):
    """Anderson continuous correction of total efficiency as a function of flow rate Q [m^3/s]."""
    q_ref = 0.0070
    eta = 0.94 - (0.94 - eta_base) * ((q_ref / flow) ** 0.25)
    return max(0.25, min(0.92, eta))


def efficiency_hyd(flow, eta_tot, eta_vol):
    """Estimated hydraulic efficiency vs. flow rate, consistent with eta_tot and eta_vol."""
    eta_h = 0.95 - (0.95 - 0.82) * ((0.013 / flow) ** 0.18)
    eta_h = max(0.65, min(0.94, eta_h))
    if eta_tot / (eta_h * eta_vol) > 0.98:
        eta_h = min(0.96, eta_tot / (0.97 * eta_vol))
    return eta_h


def efficiency_vol(cappa):
    """Continuous volumetric efficiency as a function of K."""
    k = max(0.10, cappa)
    return 1.0 / (1.0 + 0.0315 * (k ** -0.65))


def flow_number_curve(cappa):
    """Statistical flow coefficient phi(K) = 0.1414 * K^0.391."""
    return 0.1414 * (cappa ** 0.391)


def head_number_curve(cappa):
    """Statistical head coefficient psi(K) = 0.59 - 0.19 * K."""
    return max(0.25, 0.5900 - 0.1900 * cappa)


def phi2b(d, u, phi, flow, x=1.0, eta_vol=1.0):
    """Outlet blade width B2 [m] from flow coefficient."""
    return flow / (math.pi * d * u * phi * x * eta_vol)


def psi2u(psi, head):
    """Outlet peripheral speed U2 [m/s] from head coefficient."""
    return ((CN.G * head) / psi) ** 0.5


def cappa2npsh(flow, rpm):
    """Preliminary estimate of required NPSH [m] (Anderson correlation)."""
    return 1.107e-3 * (flow ** (2.0 / 3.0)) * (rpm ** (4.0 / 3.0))


def width0diameter(b, d):
    """Geometric width-to-diameter ratio B2 / D2."""
    return b / d
