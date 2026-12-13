"""Hydraulic and geometric methods for impeller sizing.
Author: Aiman Ouardi
"""

import math
from . import constants as CN


def flow_number(d, b, u, flow):
    """Flow coefficient phi."""
    return flow / (math.pi * d * b * u)


def head_number(u, head):
    """Head coefficient psi."""
    return (CN.G * head) / (u ** 2)


def theoretic_head_number(psi, eta_hyd):
    """Theoretical head coefficient psi_th."""
    return psi / eta_hyd


def npsh_req(c_m, w, lm, lw):
    """Required NPSH [m] at the blade inlet section."""
    return lw * (w ** 2) / (2.0 * CN.G) + (1.0 + lm) * (c_m ** 2) / (2.0 * CN.G)


def hub_blockage(d, d_hu):
    """Hub blockage factor x_0."""
    if d <= d_hu:
        return 0.0
    return 1.0 - (d_hu / d) ** 2


def blade_blockage(beta_b, d, t, z):
    """Blade thickness blockage factor x."""
    sin_b = math.sin(beta_b)
    if sin_b <= 0:
        return 0.0
    return 1.0 - (z * t) / (math.pi * d * sin_b)


def diameter_omega(omega, u):
    """Diameter [m] from angular velocity and peripheral speed."""
    return 2.0 * u / omega


def curvature_rad(d_2, d_0):
    """Shroud curvature radius at Section 0 [m], clamped to avoid negative lengths."""
    r_std = 0.18 * d_2
    if d_2 > d_0:
        r_max = 0.45 * (d_2 - d_0)
        return max(0.05 * d_2, min(r_std, r_max))
    return r_std


def streamline_diam(d_hu, d_0, theta=None, r_msl=None):
    """Mean streamline diameter (at Section 0 or station angle theta)."""
    d_msl = (d_0 + d_hu) / 2.0
    if theta is not None and r_msl is not None:
        d_msl = d_msl + (r_msl * (1.0 - math.cos(theta))) * 2.0
    return d_msl


def streamline_curv_rad(d_hu, d_0, r_cvt):
    """Mean streamline curvature radius [m]."""
    return (d_0 - d_hu) / 4.0 + r_cvt


def streamline_len(r_msl, d_2=None, d_msl=None, theta=None):
    """Mean streamline length [m]."""
    if theta is None:
        radial_part = max(0.0, (d_2 - d_msl - 2.0 * r_msl) / 2.0)
        return (math.pi / 2.0) * r_msl + radial_part
    return theta * r_msl


def area(l_imsl, l_msl, d_0, x_0, d_2, b_2, x_2):
    """Impeller flow cross-sectional area at station i along the mean streamline [m^2]."""
    a_0 = (math.pi / 4.0) * (d_0 ** 2) * x_0
    a_2 = math.pi * d_2 * b_2 * x_2
    return a_0 + (a_2 - a_0) * (l_imsl / l_msl)


def width(d, a=None, c_m=None, flow=None, x=None, eta_vol=1.0):
    """Impeller meridional channel width [m]."""
    if a is None:
        return flow / (math.pi * d * x * c_m * eta_vol)
    return a / (math.pi * d)


def meridional_abs_vel(u, phi):
    """Meridional component of absolute velocity [m/s]."""
    return phi * u


def circumferential_abs_vel(u, c_m, beta_b):
    """Tangential component of absolute velocity [m/s]."""
    return u - c_m / math.tan(beta_b)


def blade_vel(omega, d):
    """Blade peripheral velocity [m/s]."""
    return omega * d / 2.0


def relative_vel(c_m, beta_b):
    """Relative flow velocity [m/s]."""
    return c_m / math.sin(beta_b)


def angle_theta(n, i):
    """Station angle theta [rad] along the curved meridional channel."""
    return i * math.pi / (2.0 * (n - 1))


def angle_gamma(r_cvt, r_msl, theta):
    """Blade leading-edge inclination angle gamma [rad]."""
    l_arc = (r_msl - r_cvt) * (math.pi / 2.0 - theta)
    delta = l_arc / r_cvt
    l_height = r_cvt * math.sin(delta)
    b_half = r_msl - r_cvt * math.cos(delta)
    alpha = math.atan2(l_height, b_half)
    if delta < theta:
        return math.pi / 2.0 - theta - alpha
    return None


def angle_beta(u, phi, eta_vol, x, gamma=0.0, psi_th=0.0, u_sf=0.0):
    """Return f(beta_b) = 0 for computing the blade metal angle."""
    def f(beta_b):
        denom = x * eta_vol * (1.0 - u_sf / u - psi_th)
        if denom <= 1e-6:
            return math.nan
        return beta_b - math.atan((phi * math.cos(gamma)) / denom)
    return f


def slip_factor(u, beta_b, z):
    """Wiesner slip velocity [m/s]."""
    return u * (math.sin(beta_b) ** 0.5) / (z ** 0.7)


def degree_reaction(phi, beta_b, z):
    """Impeller degree of reaction."""
    return 1.0 - (1.0 - phi / math.tan(beta_b) - (math.sin(beta_b) ** 0.5) / (z ** 0.7)) / 2.0
