#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pump_calculator.py
==================
Universal parametric calculator for a single-stage radial centrifugal pump
(Ventrone / Anderson methodology) from just 4 primary inputs:
  - Volumetric flow rate Q [m³/s]
  - Manometric head H [m]
  - Asynchronous motor slip s [%]
  - Grid frequency f [Hz]

Computes:
  1. 2/4/6/8-pole feasibility study (dimensionless specific speed K)
  2. Optimal configuration selection and efficiencies (eta_tot, eta_hyd, eta_vol, eta_mv)
  3. Shaft & hub sizing, combined bending-torsion (Von Mises) check, and bearing life L10h
  4. NPSH-optimized suction eye diameter D0
  5. Meridional channel (16 stations) and Section 1 & Section 2 velocity triangles
  6. Circular cross-section spiral volute (throat section and angular stations)
  7. Estimated performance curves H(Q), eta(Q), P(Q), NPSHr(Q)
  8. Structured JSON export to feed directly into chart generation & 3D CAD.

References:
  - G. Ventrone, "Macchine Idrauliche / Turbomacchine", Libreria Cortina Padova
  - H. H. Anderson, "Centrifugal Pumps", Trade & Technical Press
  - A. J. Stepanoff, "Centrifugal and Axial Flow Pumps", Wiley
  - F. J. Wiesner, "A Review of Slip Factors for Centrifugal Impellers", ASME (1967)
  - Standards: EN 733 / ISO 2858, EN 1092-1 PN16, DIN 24960 / EN 12756, ISO 281, DIN 6885

Author: Aiman Ouardi
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from calculator.lib import calc as cl
    from calculator.lib import constants as CN
    from calculator.lib import impeller as im
    from calculator.lib import options as op
    from calculator.lib import shaft as sh
    from calculator.lib import volute as vl
else:
    from .lib import calc as cl
    from .lib import constants as CN
    from .lib import impeller as im
    from .lib import options as op
    from .lib import shaft as sh
    from .lib import volute as vl


def smart_round_m(value: float, threshold: float = 0.02) -> float:
    """Round to 1 mm (3 decimals) or 0.1 mm (4 decimals) for very small pumps."""
    return round(value, 3) if value >= threshold else round(value, 4)


class PumpProject:
    """Executes the complete hydraulic and mechanical design of the centrifugal pump."""

    def __init__(
        self,
        flow: float,
        head: float,
        slip: float = 3.0,
        hz: float = 50.0,
        t: float = 0.003,
        fnp: int | None = None,
    ) -> None:
        if flow <= 0 or head <= 0 or hz <= 0 or t <= 0:
            raise ValueError("Parameters flow, head, hz, and t must all be strictly positive.")
        if not (0.0 <= slip < 20.0):
            raise ValueError("Motor slip [%] must be within the range [0, 20).")

        self.flow = float(flow)
        self.head = float(head)
        self.slip = float(slip)
        self.hz = float(hz)
        self.t = float(t)
        self.fnp = fnp

        # Standard design parameters (Ventrone / Anderson)
        self.tau_adm = 30.0    # Allowable shaft torsional shear stress [MPa]
        self.lm = 0.04         # Section 0 loss coefficient
        self.lw = 0.23         # Leading-edge pressure drop coefficient
        self.km = 1.2          # Meridional velocity ratio cm1 / c0
        self.z_list = [6, 7, 8, 5, 9, 10, 11, 12]
        self.beta_b = [cl.deg2rad(5), cl.deg2rad(85)]
        self.warnings: list[str] = []

        self.options = self.calc_options()
        self.choice = self.chose_option(**self.options)
        self.shaft = self.calc_shaft(**self.choice)
        self.impeller = self.calc_impeller(**{**self.choice, **self.shaft})
        self.volute = self.calc_volute(**self.impeller)
        self.structural = self.calc_structural_verification()
        self.curves = self.calc_performance_curves()
        self.results = [self.options, self.choice, self.shaft, self.impeller, self.volute]

    def calc_options(self) -> dict[str, Any]:
        """1. Feasibility study for 2, 4, 6, 8-pole induction motors."""
        part = "--- 1. FEASIBILITY STUDY (MOTOR OPTIONS) ---"
        np, rpm, cappa, phi, psi, eta, u_2, d_2, b_2, bd_2, npsh_req = ([] for _ in range(11))

        all_k = {}
        for p in CN.NPOLES:
            n = op.rotational_speed(p, self.slip, self.hz)
            k = op.specific_speed(sh.angular_velocity(n), self.flow, self.head)
            all_k[p] = k
            if 0.2 <= k <= 1.2:
                np.append(p)
                rpm.append(n)
                cappa.append(k)
                phi.append(op.flow_number_curve(k))
                psi.append(op.head_number_curve(k))
                eta.append(op.efficiency_corrected(op.efficiency_base(k), self.flow))
                u_2.append(op.psi2u(psi[-1], self.head))
                d_2.append(im.diameter_omega(sh.angular_velocity(n), u_2[-1]))
                b_2.append(op.phi2b(d_2[-1], u_2[-1], phi[-1], self.flow))
                bd_2.append(op.width0diameter(b_2[-1], d_2[-1]))
                npsh_req.append(op.cappa2npsh(self.flow, n))

        if not np:
            details = ", ".join([f"{p} poles: K={k:.3f}" for p, k in all_k.items()])
            raise ValueError(
                f"No standard configuration (2-8 poles at {self.hz} Hz, slip={self.slip}%) "
                f"falls within the centrifugal range 0.2 <= K <= 1.2 ({details}). "
                f"These duty conditions may require a multistage pump, a VFD, or another machine type."
            )

        return {
            "part": part, "np": np, "rpm": rpm, "cappa": cappa,
            "phi": phi, "psi": psi, "eta": eta, "u_2": u_2,
            "d_2": d_2, "b_2": b_2, "bd_2": bd_2, "npsh_req": npsh_req
        }

    def chose_option(self, **kwargs: Any) -> dict[str, Any]:
        """2. Optimal option selection (preferring K <= 0.55) and recalculation with rounded dimensions."""
        cappa_list = kwargs["cappa"]
        np_list = kwargs["np"]

        part = "--- 2. SELECTED OPTION & ROUNDING ---"
        if self.fnp is not None:
            if self.fnp not in np_list:
                raise ValueError(
                    f"Forced pole count (--fnp={self.fnp}) is not among the valid options {np_list}."
                )
            idx = np_list.index(self.fnp)
        else:
            radial_candidates = [val for val in cappa_list if val <= 0.55]
            if radial_candidates:
                idx = cappa_list.index(max(radial_candidates))
            else:
                idx = cappa_list.index(min(cappa_list))
                self.warnings.append(
                    f"No option has K <= 0.55: selected K = {cappa_list[idx]:.3f} "
                    f"({np_list[idx]} poles), typical of mixed-flow/Francis impellers."
                )

        cappa = kwargs["cappa"][idx]
        np = kwargs["np"][idx]
        rpm = kwargs["rpm"][idx]
        omega = sh.angular_velocity(rpm)

        eta = kwargs["eta"][idx]
        eta_vol = op.efficiency_vol(cappa)
        eta_hyd = op.efficiency_hyd(self.flow, eta, eta_vol)
        eta_mv = round(eta / (eta_hyd * eta_vol), 4)

        d_2 = smart_round_m(kwargs["d_2"][idx], threshold=0.04)
        b_2 = smart_round_m(kwargs["b_2"][idx], threshold=0.01)
        u_2 = im.blade_vel(omega, d_2)
        psi = im.head_number(u_2, self.head)
        phi = im.flow_number(d_2, b_2, u_2, self.flow)
        bd_2 = op.width0diameter(b_2, d_2)
        npsh_req = kwargs["npsh_req"][idx]

        return {
            "part": part, "np": np, "rpm": rpm, "cappa": cappa,
            "phi": phi, "psi": psi, "eta": eta, "eta_hyd": eta_hyd,
            "eta_vol": eta_vol, "eta_mv": eta_mv, "u_2": u_2,
            "d_2": d_2, "b_2": b_2, "bd_2": bd_2, "npsh_req": npsh_req
        }

    def calc_shaft(self, **kwargs: Any) -> dict[str, Any]:
        """3. Shaft and hub sizing."""
        rpm = kwargs["rpm"]
        eta = kwargs["eta"]

        part = "--- 3. SHAFT & HUB ---"
        omega = sh.angular_velocity(rpm)
        power = sh.power(eta, self.flow, self.head)
        torque = sh.torque(power, omega)
        d_sh_min = sh.shaft_diameter(torque, self.tau_adm, coef=1.0)
        d_sh = math.ceil((d_sh_min * 1000.0) / 2.0) * 2.0 / 1000.0
        d_hu_teor = cl.bisect(sh.hub_diameter(d_sh, wt_ratio=2.5), d_sh, d_sh * 3.0, 1e-5)
        d_hu = smart_round_m(d_hu_teor, threshold=0.02)

        return {
            "part": part, "omega": omega, "power": power, "torque": torque,
            "d_sh_min": d_sh_min, "d_sh": d_sh, "d_hu_teor": d_hu_teor, "d_hu": d_hu
        }

    def suction_eye(self, **kwargs: Any) -> dict[str, Any]:
        """4. Suction eye diameter D0 optimized for NPSH."""
        omega = kwargs["omega"]
        d_hu = kwargs["d_hu"]

        part_0 = "--- 4. SUCTION EYE (NPSH OPTIMIZATION) ---"
        x_0 = [1.0]
        err = 1e-4
        d_0npsh = 0.0
        for _ in range(50):
            d_0npsh = 2.0 * (
                (2.0 * (self.flow ** 2) * (self.km ** 2) * (1.0 + self.lm + self.lw)) /
                ((math.pi ** 2) * (omega ** 2) * (x_0[-1] ** 2) * self.lw)
            ) ** (1.0 / 6.0)
            if d_0npsh <= 1.05 * d_hu:
                d_0npsh = 1.15 * d_hu
                self.warnings.append(
                    "Theoretical suction eye too close to hub diameter: "
                    "applied minimum clearance D0 >= 1.15 * D_hu."
                )
                x_0.append(im.hub_blockage(d_0npsh, d_hu))
                break
            x_new = im.hub_blockage(d_0npsh, d_hu)
            x_0.append(x_new)
            if abs(x_0[-1] - x_0[-2]) <= err:
                break

        d_0 = smart_round_m(d_0npsh, threshold=0.02)
        if d_0 <= d_hu:
            d_0 = round(1.15 * d_hu, 3)

        x_0_val = im.hub_blockage(d_0, d_hu)
        c_0 = self.flow / ((math.pi / 4.0) * (d_0 ** 2) * x_0_val)
        c_1m = self.km * c_0
        u_1_ext = omega * (d_0 / 2.0)
        w_1_ext = (c_1m ** 2 + u_1_ext ** 2) ** 0.5
        npsh_0 = self.lw * (w_1_ext ** 2) / (2.0 * CN.G) + (1.0 + self.lm) * (c_1m ** 2) / (2.0 * CN.G)

        return {
            "part_0": part_0, "d_0npsh": d_0npsh, "d_0": d_0,
            "x_0": x_0_val, "c_0": c_0, "c_1m": c_1m, "npsh_0": npsh_0
        }

    def impeller_outlet(self, **kwargs: Any) -> dict[str, Any]:
        """6. Section 2 (blade outlet) and meridional bend radii calculation."""
        eta_hyd = kwargs["eta_hyd"]
        eta_vol = kwargs["eta_vol"]
        phi = kwargs["phi"]
        u_2 = kwargs["u_2"]
        d_2 = kwargs["d_2"]
        b_2 = kwargs["b_2"]
        d_hu = kwargs["d_hu"]
        d_0 = kwargs["d_0"]
        z = kwargs["z"]

        part_2 = "--- 6. SECTION 2 (BLADE OUTLET) ---"
        psi = im.head_number(u_2, self.head)
        psi_th = im.theoretic_head_number(psi, eta_hyd)

        d_msl = im.streamline_diam(d_hu, d_0)
        r_cvt = im.curvature_rad(d_2, d_0)
        r_msl = im.streamline_curv_rad(d_hu, d_0, r_cvt)
        l_msl = im.streamline_len(r_msl, d_2=d_2, d_msl=d_msl)

        x_2 = [1.0]
        u_2sf = 0.0
        beta_2b = None
        phi_eff = phi
        for _ in range(30):
            beta_2b = cl.bisect(
                im.angle_beta(u_2, phi, eta_vol, x_2[-1], 0.0, psi_th, u_2sf),
                self.beta_b[0], self.beta_b[-1], 1e-4
            )
            phi_eff = im.flow_number(d_2, b_2, u_2, self.flow) / (x_2[-1] * eta_vol)
            u_2sf = im.slip_factor(u_2, beta_2b, z)
            x_new = im.blade_blockage(beta_2b, d_2, self.t, z)
            if x_new <= 0.15:
                raise ValueError(
                    f"Blade thickness t={self.t} m is excessive for D2={d_2} m and z={z} blades."
                )
            x_2.append(x_new)
            if abs(x_2[-1] - x_2[-2]) <= 1e-3:
                break

        x_2_val = x_2[-1]
        c_2m = self.flow / (math.pi * d_2 * b_2 * x_2_val * eta_vol)
        c_2u = im.circumferential_abs_vel(u_2, c_2m, beta_2b)
        w_2 = im.relative_vel(c_2m, beta_2b)
        epsilon_ract = im.degree_reaction(phi_eff, beta_2b, z)

        return {
            "part_2": part_2, "d_msl": d_msl, "r_cvt": r_cvt, "r_msl": r_msl, "l_msl": l_msl,
            "d_2": d_2, "u_2": u_2, "b_2": b_2, "beta_2b": cl.rad2deg(beta_2b),
            "c_2m": c_2m, "c_2u": c_2u, "w_2": w_2, "u_2sf": u_2sf, "x_2": x_2_val,
            "psi": psi, "psi_th": psi_th, "epsilon_ract": epsilon_ract
        }

    def impeller_inlet(self, **kwargs: Any) -> dict[str, Any]:
        """5. Section 1 (blade inlet) and meridional profile calculation."""
        omega = kwargs["omega"]
        eta_vol = kwargs["eta_vol"]
        d_hu = kwargs["d_hu"]
        d_0 = kwargs["d_0"]
        x_0 = kwargs["x_0"]
        d_2 = kwargs["d_2"]
        b_2 = kwargs["b_2"]
        x_2 = kwargs["x_2"]
        r_cvt = kwargs["r_cvt"]
        r_msl = kwargs["r_msl"]
        l_msl = kwargs["l_msl"]
        z = kwargs["z"]
        forced_theta_1 = kwargs.get("theta_1")

        part_1 = "--- 5. SECTION 1 (BLADE INLET) & MERIDIONAL PROFILE ---"
        beta_1b = None
        theta_1 = None
        gamma_1 = None
        b_1 = None
        u_1 = None
        phi_1 = None
        x_1_val = None
        theta_list, b_list = [], []
        n = 16

        for i in range(n):
            th = im.angle_theta(n, i)
            theta_list.append(th)
            d_imsl = im.streamline_diam(d_hu, d_0, th, r_msl)
            l_imsl = im.streamline_len(r_msl, theta=th)
            a_i = im.area(l_imsl, l_msl, d_0, x_0, d_2, b_2, x_2)
            b_list.append(im.width(d_imsl, a_i))

            if beta_1b is None:
                th_cand = cl.deg2rad(forced_theta_1) if forced_theta_1 is not None else th
                gm = im.angle_gamma(r_cvt, r_msl, th_cand)
                if gm is None:
                    continue
                theta_1 = th_cand
                gamma_1 = gm
                b_1 = b_list[-1]
                d_1msl = im.streamline_diam(d_hu, d_0, theta_1, r_msl)
                u_1 = im.blade_vel(omega, d_1msl)
                phi_1 = im.flow_number(d_1msl, b_1, u_1, self.flow)

                x_1 = [1.0]
                for _ in range(30):
                    beta_1b = cl.bisect(
                        im.angle_beta(u_1, phi_1, eta_vol, x_1[-1], gamma_1),
                        self.beta_b[0], self.beta_b[-1], 1e-4
                    )
                    x_new = im.blade_blockage(beta_1b, d_1msl, self.t, z)
                    if x_new <= 0.15:
                        raise ValueError(
                            f"Blade thickness t={self.t} m is excessive at inlet (D1={d_1msl:.3f} m)."
                        )
                    x_1.append(x_new)
                    if abs(x_1[-1] - x_1[-2]) <= 1e-3:
                        break
                x_1_val = x_1[-1]

        if beta_1b is None:
            raise ValueError("Unable to determine a geometrically valid blade inlet section.")

        d_1msl = im.streamline_diam(d_hu, d_0, theta_1, r_msl)
        c_1m = im.meridional_abs_vel(u_1, phi_1)
        w_1 = im.relative_vel(c_1m, beta_1b)
        npsh_req = im.npsh_req(c_1m, w_1, self.lm, self.lw)

        return {
            "part_1": part_1,
            "theta_1": cl.rad2deg(theta_1),
            "b_1": b_1,
            "gamma_1": cl.rad2deg(gamma_1),
            "beta_1b": cl.rad2deg(beta_1b),
            "d_1msl": d_1msl,
            "x_1": x_1_val,
            "u_1": u_1,
            "c_1m": c_1m,
            "w_1": w_1,
            "npsh_req": npsh_req,
            "theta": cl.rad2deg(theta_list),
            "b": b_list,
        }

    def calc_impeller(self, **kwargs: Any) -> dict[str, Any]:
        """Size suction eye and impeller blades (targeting |beta_2b - beta_1b| <= 8°)."""
        suction = self.suction_eye(**kwargs)

        best_solution = None
        best_diff = float("inf")

        for z in self.z_list:
            try:
                outlet = self.impeller_outlet(**{**kwargs, "z": z, **suction})
                inlet = self.impeller_inlet(**{**kwargs, "z": z, **suction, **outlet})
            except ValueError:
                continue

            diff = abs(outlet["beta_2b"] - inlet["beta_1b"])
            if diff < best_diff:
                best_diff = diff
                best_solution = {**suction, **inlet, **outlet, "z": z}

            if diff <= 8.0:
                return best_solution

            start_idx = inlet["theta"].index(inlet["theta_1"]) + 1
            for t_deg in inlet["theta"][start_idx:-1]:
                try:
                    inlet_shifted = self.impeller_inlet(
                        **{**kwargs, "z": z, "theta_1": t_deg, **suction, **outlet}
                    )
                except ValueError:
                    continue
                diff = abs(outlet["beta_2b"] - inlet_shifted["beta_1b"])
                if diff < best_diff:
                    best_diff = diff
                    best_solution = {**suction, **inlet_shifted, **outlet, "z": z}
                if diff <= 8.0:
                    return best_solution

        if best_solution is None:
            raise ValueError(
                "Unable to find a converging impeller geometry for these inputs "
                "(check blade thickness t or duty parameters)."
            )

        self.warnings.append(
            f"|beta_2b - beta_1b| = {best_diff:.2f}° > 8°: selected configuration with "
            f"minimum angular difference (z = {best_solution['z']})."
        )
        return best_solution

    def calc_volute(self, **kwargs: Any) -> dict[str, Any]:
        """7. Spiral volute sizing."""
        d_2 = kwargs["d_2"]
        b_2 = kwargs["b_2"]
        c_2u = kwargs["c_2u"]

        part = "--- 7. VOLUTE ---"
        if c_2u <= 0:
            raise ValueError(f"Invalid tangential velocity component c_2u ({c_2u:.3f} m/s).")

        d_3 = vl.diameter(d_2)
        c_thr = vl.absolute_velocity_throat(c_2u)
        a_thr = vl.area(self.flow, c_thr)
        b_3, theta_3 = vl.width_min(b_2, a_thr)

        n = 9
        theta_list, b_list = [], []
        for i in range(n):
            dim = vl.width(vl.angle_theta(n, i), a_thr, b_3)
            if dim is not None:
                b_list.append(dim[0])
                theta_list.append(dim[1])

        if not b_list:
            self.warnings.append(
                f"Minimum width b3 ({b_3*1000:.2f} mm) already covers the full throat cross-section."
            )

        return {
            "part": part, "d_3": d_3, "b_3": b_3,
            "theta_3": cl.rad2deg(theta_3), "c_thr": c_thr,
            "a_thr": a_thr, "theta": cl.rad2deg(theta_list), "b": b_list
        }

    def calc_structural_verification(self) -> dict[str, Any]:
        """8. Shaft mechanical verification (Von Mises bending-torsion) & bearing life (L10h ISO 281)."""
        d_sh = self.shaft["d_sh"]              # [m]
        torque = self.shaft["torque"]          # [Nm]
        rpm = self.choice["rpm"]
        d_2 = self.impeller["d_2"]             # [m]
        b_2 = self.impeller["b_2"]             # [m]
        d_0 = self.impeller["d_0"]             # [m]
        d_hu = self.shaft["d_hu"]              # [m]

        # Hydraulic radial thrust on impeller (Stepanoff):
        # F_r = K_r * rho * g * H * D_2 * B_2_tot (K_r ~ 0.08 at BEP, 0.36 at shut-off)
        b2_tot = b_2 + 2.0 * 0.005  # channel width + shrouds
        f_rad_bep = 0.08 * CN.RHO * CN.G * self.head * d_2 * b2_tot
        f_rad_shutoff = 0.36 * CN.RHO * CN.G * (1.22 * self.head) * d_2 * b2_tot

        # Residual axial thrust (unbalanced shrouded impeller, conservative):
        # F_ax ~ 0.7 * rho * g * H * (pi/4) * (d_0^2 - d_hu^2)
        f_ax_est = 0.7 * CN.RHO * CN.G * self.head * (math.pi / 4.0) * max(0.0, d_0 ** 2 - d_hu ** 2)

        # Impeller-to-front-bearing overhang ~ 0.085 m, bearing span ~ 0.055 m
        l_overhang = 0.085
        l_span = 0.055
        m_bend_bep = f_rad_bep * l_overhang
        m_bend_max = f_rad_shutoff * l_overhang

        # Stresses at critical shaft section Ø d_sh (with Kf ~ 1.6 for keyway)
        sigma_b_max = (32.0 * m_bend_max) / (math.pi * d_sh ** 3) / 1e6  # MPa
        tau_t = (16.0 * torque) / (math.pi * d_sh ** 3) / 1e6            # MPa
        sigma_vm_nom = math.sqrt(sigma_b_max ** 2 + 3.0 * tau_t ** 2)
        sigma_vm_notch = 1.6 * sigma_vm_nom  # keyway stress concentration

        # AISI 316L: Sy = 205 MPa (annealed), Su = 515 MPa
        sy_aisi316 = 205.0
        sf_yield_shutoff = sy_aisi316 / max(sigma_vm_notch, 1e-6)

        # Bearing reactions (2x 6204-2Z deep-groove ball bearings on Ø20/Ø22, C = 13.5 kN)
        r_front_bep = f_rad_bep * (1.0 + l_overhang / l_span)
        c_dyn_n = 13500.0  # SKF 6204-2Z / 6304-2Z 20-22 mm class
        # Equivalent dynamic load P = X*Fr + Y*Fa (conservative X=0.56, Y=1.45 for e ~ 0.3)
        p_eq_bep = max(r_front_bep, 0.56 * r_front_bep + 1.45 * (0.25 * f_ax_est))
        l10_rev = (c_dyn_n / max(p_eq_bep, 1.0)) ** 3
        l10_hours = (l10_rev * 1e6) / (60.0 * rpm)

        return {
            "f_rad_bep_N": round(f_rad_bep, 2),
            "f_rad_shutoff_N": round(f_rad_shutoff, 2),
            "f_ax_est_N": round(f_ax_est, 2),
            "m_bend_bep_Nm": round(m_bend_bep, 2),
            "m_bend_shutoff_Nm": round(m_bend_max, 2),
            "tau_torsion_MPa": round(tau_t, 2),
            "sigma_bend_shutoff_MPa": round(sigma_b_max, 2),
            "sigma_vm_notch_MPa": round(sigma_vm_notch, 2),
            "sy_aisi316_MPa": sy_aisi316,
            "sf_shaft_yield": round(sf_yield_shutoff, 2),
            "bearing_code": "2x ISO 6204-2Z (Ø20xØ47x14)",
            "bearing_C_dyn_kN": 13.5,
            "bearing_P_eq_N": round(p_eq_bep, 2),
            "bearing_L10h": round(min(l10_hours, 250000.0), 0),
        }

    def calc_performance_curves(self) -> dict[str, list[float]]:
        """9. Estimated characteristic curves H(Q), eta(Q), P(Q), NPSHr(Q) around BEP."""
        q_bep = self.flow
        h_bep = self.head
        eta_bep = self.choice["eta"]
        npsh_bep = self.impeller["npsh_req"]

        # Shut-off head H0 ~ (1.18..1.25)*H_bep as a function of K
        k = self.choice["cappa"]
        h0_ratio = max(1.12, min(1.30, 1.15 + 0.18 * k))
        h0 = h0_ratio * h_bep

        q_ratios = [round(0.15 + 0.05 * i, 2) for i in range(26)]  # 0.15 .. 1.40
        q_m3s, q_m3h, h_m, eta_pct, p_kw, npsh_m = [], [], [], [], [], []

        for r in q_ratios:
            q = r * q_bep
            # Stable parabolic H(Q) curve passing through (0, H0) and (Q_bep, H_bep)
            h = h0 - (h0 - h_bep) * (r ** 1.85)
            h = max(0.05 * h_bep, h)

            # Parabolic efficiency curve centered on BEP (r = 1.0)
            eta = eta_bep * max(0.10, 1.0 - 0.85 * ((r - 1.0) ** 2))
            if r < 0.35:
                eta *= r / 0.35

            # Absorbed shaft power [kW]
            p = (CN.RHO * CN.G * q * h) / max(eta, 0.08) / 1000.0

            # NPSHr(Q): minimum around 0.7*Q_bep, quadratic rise past BEP
            npsh = npsh_bep * (0.72 + 0.28 * (r ** 2.1) + 0.12 * max(0.0, 0.5 - r))

            q_m3s.append(round(q, 5))
            q_m3h.append(round(q * 3600.0, 2))
            h_m.append(round(h, 3))
            eta_pct.append(round(eta * 100.0, 2))
            p_kw.append(round(p, 3))
            npsh_m.append(round(npsh, 3))

        return {
            "q_ratio": q_ratios,
            "q_m3s": q_m3s,
            "q_m3h": q_m3h,
            "h_m": h_m,
            "eta_pct": eta_pct,
            "p_kw": p_kw,
            "npsh_m": npsh_m,
        }

    def to_dict(self) -> dict[str, Any]:
        """Export the complete calculation output to a JSON-serializable dictionary."""
        return {
            "inputs": {
                "flow_m3s": self.flow,
                "flow_m3h": round(self.flow * 3600.0, 2),
                "head_m": self.head,
                "slip_pct": self.slip,
                "freq_hz": self.hz,
                "blade_thickness_m": self.t,
                "forced_poles": self.fnp,
            },
            "options": self.options,
            "choice": self.choice,
            "shaft": self.shaft,
            "impeller": self.impeller,
            "volute": self.volute,
            "structural": self.structural,
            "curves": self.curves,
            "warnings": self.warnings,
        }

    def save_json(self, path: str | Path) -> Path:
        out = Path(path)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(self.to_dict(), indent=2, ensure_ascii=False), encoding="utf-8")
        return out


def run_calculator(
    flow: float = 0.013,
    head: float = 20.0,
    slip: float = 3.0,
    hz: float = 50.0,
    t: float = 0.003,
    fnp: int | None = None,
) -> PumpProject:
    """Quick wrapper to invoke the calculator from other scripts (e.g., CAD pipeline)."""
    return PumpProject(flow=flow, head=head, slip=slip, hz=hz, t=t, fnp=fnp)


def prompt_float(message: str, default: float | None = None, allow_zero: bool = False) -> float:
    """Prompt the user for a numeric value from the terminal."""
    while True:
        suffix = f" [default {default}]" if default is not None else ""
        raw = input(f"{message}{suffix}: ").strip().replace(",", ".")
        if raw == "" and default is not None:
            return float(default)
        try:
            val = float(raw)
            if (not allow_zero and val <= 0) or (allow_zero and val < 0):
                print("  -> Please enter a valid positive value.")
                continue
            return val
        except ValueError:
            print("  -> Invalid value, please enter a number.")


def print_results(prj: PumpProject) -> None:
    """Formatted print of calculation results converting lengths to [mm] and power to [kW]."""
    mm_keys = {
        "d_2", "b_2", "d_sh_min", "d_sh", "d_hu_teor", "d_hu",
        "d_0npsh", "d_0", "b_1", "d_1msl", "d_msl", "r_cvt",
        "r_msl", "l_msl", "d_3", "b_3", "b"
    }

    print(
        f"=== CENTRIFUGAL PUMP DESIGN ===\n"
        f"Inputs: Q = {prj.flow} m³/s ({prj.flow*3600:.2f} m³/h) | H = {prj.head} m | "
        f"s = {prj.slip}% | f = {prj.hz} Hz"
    )
    for result in prj.results:
        for key, val in result.items():
            if isinstance(val, list):
                if key in mm_keys:
                    print(f"{key} [mm]:", [round(v * 1000.0, 2) for v in val])
                else:
                    print(f"{key}:", [round(v, 4) for v in val])
            elif isinstance(val, (float, int)):
                if key in mm_keys:
                    print(f"{key} [mm]: {round(val * 1000.0, 2)}")
                elif key == "power":
                    print(f"power [kW]: {round(val / 1000.0, 3)}")
                else:
                    print(f"{key}: {round(val, 4)}")
            else:
                print(f"\n{val}")

    print("\n--- 8. SHAFT & BEARING STRUCTURAL VERIFICATION ---")
    for k, v in prj.structural.items():
        print(f"  {k}: {v}")

    if prj.warnings:
        print("\n--- DESIGN WARNINGS ---")
        for w in prj.warnings:
            print(f"[!] {w}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Universal parametric centrifugal pump calculator (inputs: Q, H, slip, Hz)."
    )
    parser.add_argument("flow", type=float, nargs="?", help="Volumetric flow rate Q [m^3/s]")
    parser.add_argument("head", type=float, nargs="?", help="Manometric head H [m]")
    parser.add_argument("--slip", type=float, default=None, help="Asynchronous motor slip [%%] (default: 3.0)")
    parser.add_argument("--hz", type=float, default=None, help="Grid frequency [Hz] (default: 50.0)")
    parser.add_argument("--t", type=float, default=0.003, help="Blade thickness [m] (default: 0.003)")
    parser.add_argument("--fnp", type=int, default=None, help="Force number of poles (2, 4, 6, 8)")
    parser.add_argument("--json", type=str, default=None, help="Save results to a JSON file")
    args = parser.parse_args()

    if args.flow is None or args.head is None:
        print("=== UNIVERSAL CENTRIFUGAL PUMP CALCULATOR ===")
        flow = args.flow if args.flow is not None else prompt_float("Flow rate Q [m^3/s] (e.g. 0.013)")
        head = args.head if args.head is not None else prompt_float("Manometric head H [m] (e.g. 20)")
        slip = args.slip if args.slip is not None else prompt_float("Motor slip s [%]", default=3.0, allow_zero=True)
        hz = args.hz if args.hz is not None else prompt_float("Grid frequency f [Hz]", default=50.0)
    else:
        flow = args.flow
        head = args.head
        slip = args.slip if args.slip is not None else 3.0
        hz = args.hz if args.hz is not None else 50.0

    try:
        prj = PumpProject(flow=flow, head=head, slip=slip, hz=hz, t=args.t, fnp=args.fnp)
    except ValueError as exc:
        print(f"\n[DESIGN ERROR] {exc}", file=sys.stderr)
        sys.exit(1)

    print_results(prj)
    if args.json:
        saved = prj.save_json(args.json)
        print(f"\n[OK] Results saved to: {saved}")


if __name__ == "__main__":
    main()
