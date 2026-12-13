#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_pump_charts.py
=======================
Standalone generator for 4 vector SVG charts from the universal calculator
JSON output (`calculator/pump_calc_results.json`):
  1. charts/performance_curves.svg   (H(Q), eta(Q), P(Q), NPSHr(Q) with BEP)
  2. charts/velocity_triangles.svg   (Section 1 & Section 2 velocity triangles)
  3. charts/meridional_channel.svg   (Meridional channel: Hub, MSL, Shroud, LE θ1)
  4. charts/blade_and_volute.svg     (Plan view of z-blade impeller + spiral volute)
Author: Aiman Ouardi
"""
from __future__ import annotations

import argparse
import html
import json
import math
from pathlib import Path

PROJ_DIR = Path(__file__).resolve().parent.parent
DEFAULT_JSON = PROJ_DIR / "calculator" / "pump_calc_results.json"
CHARTS_DIR = PROJ_DIR / "charts"


def _svg_open(w: int, h: int, title: str, subtitle: str) -> list[str]:
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">',
        "<defs>",
        "  <style>",
        "    .bg { fill: #ffffff; }",
        '    .title { font-family: "Segoe UI", Arial, sans-serif; font-size: 17px; font-weight: 700; fill: #0f172a; }',
        '    .sub { font-family: "Segoe UI", Arial, sans-serif; font-size: 11.5px; fill: #475569; }',
        "    .axis { stroke: #64748b; stroke-width: 1.3; }",
        "    .grid { stroke: #e2e8f0; stroke-width: 1; stroke-dasharray: 3,3; }",
        '    .lbl { font-family: "Segoe UI", Arial, sans-serif; font-size: 10.5px; fill: #334155; }',
        '    .lblb { font-family: "Segoe UI", Arial, sans-serif; font-size: 11.5px; font-weight: 600; fill: #0f172a; }',
        '    .ann { font-family: "Segoe UI", Arial, sans-serif; font-size: 10.5px; font-weight: 600; }',
        "  </style>",
        '  <marker id="arr-b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/></marker>',
        '  <marker id="arr-r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#dc2626"/></marker>',
        '  <marker id="arr-g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/></marker>',
        '  <marker id="arr-o" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#d97706"/></marker>',
        "</defs>",
        f'<rect class="bg" x="0" y="0" width="{w}" height="{h}" rx="8"/>',
        f'<text class="title" x="24" y="32">{html.escape(title)}</text>',
        f'<text class="sub" x="24" y="50">{html.escape(subtitle)}</text>',
    ]


def _circle_intersections(c1: tuple[float, float], r1: float, c2: tuple[float, float], r2: float):
    x1, y1 = c1
    x2, y2 = c2
    dx, dy = x2 - x1, y2 - y1
    d = math.hypot(dx, dy)
    a = (r1 * r1 - r2 * r2 + d * d) / (2.0 * d)
    h = math.sqrt(max(0.0, r1 * r1 - a * a))
    xm, ym = x1 + a * dx / d, y1 + a * dy / d
    rx, ry = -dy * (h / d), dx * (h / d)
    return ((xm + rx, ym + ry), (xm - rx, ym - ry))


def _compute_meridional(data: dict) -> dict:
    im = data["impeller"]
    sh = data["shaft"]
    d0 = im["d_0"] * 1000.0
    dhu = sh["d_hu"] * 1000.0
    d2 = im["d_2"] * 1000.0
    b2 = im["b_2"] * 1000.0
    r_msl = im["r_msl"] * 1000.0
    r_msl0 = im["d_msl"] * 500.0
    rc_bend = r_msl0 + r_msl
    z_exit = r_msl
    r2 = d2 / 2.0
    th1_deg = im["theta_1"]
    shroud_t = 5.0

    msl, hub, shroud, shroud_dry = [], [], [], []
    le_hub = le_msl = le_sh = (0.0, 0.0)
    for th_deg, b_m in zip(im["theta"], im["b"]):
        th = math.radians(th_deg)
        ct, st = math.cos(th), math.sin(th)
        r_m = rc_bend - r_msl * ct
        z_m = r_msl * st
        hb = b_m * 500.0
        r_sh, z_sh = r_m + hb * ct, z_m - hb * st
        r_hu, z_hu = r_m - hb * ct, z_m + hb * st
        msl.append((r_m, z_m))
        hub.append((r_hu, z_hu))
        shroud.append((r_sh, z_sh))
        shroud_dry.append((r_sh + shroud_t * ct, z_sh - shroud_t * st))
        if abs(th_deg - th1_deg) < 1e-3:
            le_msl, le_hub, le_sh = (r_m, z_m), (r_hu, z_hu), (r_sh, z_sh)

    hb2 = b2 / 2.0
    msl.append((r2, z_exit))
    hub.append((r2, z_exit + hb2))
    shroud.append((r2, z_exit - hb2))
    shroud_dry.append((r2, z_exit - hb2 - shroud_t))
    return {
        "msl": msl, "hub": hub, "shroud": shroud, "shroud_dry": shroud_dry,
        "le_hub": le_hub, "le_msl": le_msl, "le_sh": le_sh,
        "r0": d0 / 2.0, "r_hu": dhu / 2.0, "r2": r2, "b2": b2, "b1": im["b_1"] * 1000.0,
        "r_cvt": im["r_cvt"] * 1000.0, "r_msl": r_msl, "l_msl": im["l_msl"] * 1000.0,
        "th1_deg": th1_deg, "d0": d0, "d2": d2,
    }


def make_performance_curves(data: dict) -> Path:
    CHARTS_DIR.mkdir(exist_ok=True)
    w, h = 900, 460
    pl, pr, pt, pb = 68, 72, 72, 62
    pw, ph = w - pl - pr, h - pt - pb

    cv = data["curves"]
    q_m3h, h_m, eta_pct, p_kw, npsh_m = cv["q_m3h"], cv["h_m"], cv["eta_pct"], cv["p_kw"], cv["npsh_m"]
    q_bep = data["inputs"]["flow_m3h"]
    h_bep = data["inputs"]["head_m"]
    eta_bep = data["choice"]["eta"] * 100.0
    p_bep = data["shaft"]["power"] / 1000.0

    q_max = max(q_m3h) * 1.05
    h_max = max(h_m) * 1.15
    eta_max = 100.0

    sx = lambda q: pl + (q / q_max) * pw
    sy_h = lambda val: pt + ph * (1.0 - val / h_max)
    sy_eta = lambda val: pt + ph * (1.0 - val / eta_max)
    sy_p = lambda val: pt + ph * (1.0 - val / (max(p_kw) * 1.25))

    lines = _svg_open(
        w, h,
        f"Estimated Performance Curves — Q = {q_bep:.1f} m³/h, H = {h_bep:.1f} m, n = {data['choice']['rpm']:.0f} rpm",
        f"Specific speed K = {data['choice']['cappa']:.4f} · η_BEP = {eta_bep:.1f}% · P_BEP = {p_bep:.2f} kW · NPSHr = {data['impeller']['npsh_req']:.2f} m",
    )

    for i in range(6):
        gy = pt + ph * (i / 5.0)
        hv = h_max * (1.0 - i / 5.0)
        ev = eta_max * (1.0 - i / 5.0)
        lines.append(f'<line class="grid" x1="{pl}" y1="{gy:.1f}" x2="{w - pr}" y2="{gy:.1f}"/>')
        lines.append(f'<text class="lbl" x="{pl - 8}" y="{gy + 4:.1f}" text-anchor="end">{hv:.1f}</text>')
        lines.append(f'<text class="lbl" x="{w - pr + 8}" y="{gy + 4:.1f}" text-anchor="start">{ev:.0f}%</text>')

    step = max(5, int(round(q_max / 6.0 / 5.0)) * 5)
    for qtick in range(0, int(q_max) + 1, step):
        gx = sx(qtick)
        lines.append(f'<line class="grid" x1="{gx:.1f}" y1="{pt}" x2="{gx:.1f}" y2="{pt + ph}"/>')
        lines.append(f'<text class="lbl" x="{gx:.1f}" y="{pt + ph + 18}" text-anchor="middle">{qtick}</text>')

    xbep = sx(q_bep)
    lines.append(f'<line x1="{xbep:.1f}" y1="{pt}" x2="{xbep:.1f}" y2="{pt + ph}" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="5,4"/>')
    lines.append(f'<text class="ann" x="{xbep + 5:.1f}" y="{pt + 14}" fill="#334155">BEP ({q_bep:.1f} m³/h)</text>')

    lines.append(f'<line class="axis" x1="{pl}" y1="{pt}" x2="{pl}" y2="{pt + ph}"/>')
    lines.append(f'<line class="axis" x1="{w - pr}" y1="{pt}" x2="{w - pr}" y2="{pt + ph}"/>')
    lines.append(f'<line class="axis" x1="{pl}" y1="{pt + ph}" x2="{w - pr}" y2="{pt + ph}"/>')
    lines.append(f'<text class="lblb" x="{pl + pw/2:.1f}" y="{h - 24}" text-anchor="middle">Flow Rate Q [m³/h]</text>')
    lines.append(f'<text class="lblb" x="18" y="{pt + ph/2:.1f}" transform="rotate(-90 18 {pt + ph/2:.1f})" text-anchor="middle" fill="#2563eb">Head H [m] / NPSHr [m]</text>')
    lines.append(f'<text class="lblb" x="{w - 16}" y="{pt + ph/2:.1f}" transform="rotate(90 {w - 16} {pt + ph/2:.1f})" text-anchor="middle" fill="#059669">Efficiency η [%]</text>')

    def poly(xs, ys, color, dash=""):
        pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))
        da = f' stroke-dasharray="{dash}"' if dash else ""
        lines.append(f'<polyline fill="none" stroke="{color}" stroke-width="2.6"{da} points="{pts}"/>')

    xs = [sx(q) for q in q_m3h]
    poly(xs, [sy_h(v) for v in h_m], "#2563eb")
    poly(xs, [sy_eta(v) for v in eta_pct], "#059669")
    poly(xs, [sy_p(v) for v in p_kw], "#ea580c", "6,3")
    poly(xs, [sy_h(v) for v in npsh_m], "#7c3aed", "3,3")

    lines.append(f'<circle cx="{xbep:.1f}" cy="{sy_h(h_bep):.1f}" r="5" fill="#2563eb" stroke="#fff" stroke-width="1.5"/>')
    lines.append(f'<circle cx="{xbep:.1f}" cy="{sy_eta(eta_bep):.1f}" r="5" fill="#059669" stroke="#fff" stroke-width="1.5"/>')
    lines.append(f'<circle cx="{xbep:.1f}" cy="{sy_p(p_bep):.1f}" r="5" fill="#ea580c" stroke="#fff" stroke-width="1.5"/>')

    leg = [
        ("H(Q) Head [m]", "#2563eb"),
        ("η(Q) Efficiency [%]", "#059669"),
        (f"P(Q) Power (BEP {p_bep:.2f} kW)", "#ea580c"),
        ("NPSHr(Q) [m]", "#7c3aed"),
    ]
    lx = pl
    for txt, col in leg:
        lines.append(f'<rect x="{lx}" y="{h - 12}" width="14" height="4" fill="{col}"/>')
        lines.append(f'<text class="lbl" x="{lx + 18}" y="{h - 7}">{txt}</text>')
        lx += 195

    lines.append("</svg>")
    out = CHARTS_DIR / "performance_curves.svg"
    out.write_text("\n".join(lines), encoding="utf-8")
    return out


def make_velocity_triangles(data: dict) -> Path:
    CHARTS_DIR.mkdir(exist_ok=True)
    w, h = 900, 380
    im = data["impeller"]
    lines = _svg_open(
        w, h,
        "Velocity Triangles — Section 1 (Blade Inlet) & Section 2 (Blade Outlet)",
        f"z = {im['z']} blades · β1b = {im['beta_1b']:.2f}° · β2b = {im['beta_2b']:.2f}° · Degree of reaction ε = {im['epsilon_ract']:.3f}",
    )

    ox1, oy1 = 70.0, 290.0
    u1, c1m, w1 = im["u_1"], im["c_1m"], im["w_1"]
    sc1 = min(260.0 / max(u1, 0.1), 160.0 / max(c1m, 0.1))
    lines.append('<rect x="30" y="70" width="390" height="285" fill="#f8fafc" stroke="#cbd5e1" rx="6"/>')
    lines.append(f'<text class="lblb" x="48" y="94">Section 1 — Blade Inlet (D1_msl = {im["d_1msl"]*1000:.2f} mm)</text>')

    x_u1, y_c1 = ox1 + u1 * sc1, oy1 - c1m * sc1
    lines.append(f'<line x1="{ox1:.1f}" y1="{oy1:.1f}" x2="{x_u1:.1f}" y2="{oy1:.1f}" stroke="#2563eb" stroke-width="2.5" marker-end="url(#arr-b)"/>')
    lines.append(f'<line x1="{ox1:.1f}" y1="{oy1:.1f}" x2="{ox1:.1f}" y2="{y_c1:.1f}" stroke="#059669" stroke-width="2.5" marker-end="url(#arr-g)"/>')
    lines.append(f'<line x1="{x_u1:.1f}" y1="{oy1:.1f}" x2="{ox1:.1f}" y2="{y_c1:.1f}" stroke="#dc2626" stroke-width="2.5" marker-end="url(#arr-r)"/>')
    lines.append(f'<text class="ann" x="{(ox1 + x_u1)/2:.1f}" y="{oy1 + 20:.1f}" text-anchor="middle" fill="#2563eb">u1 = {u1:.2f} m/s</text>')
    lines.append(f'<text class="ann" x="{ox1 + 8:.1f}" y="{(oy1 + y_c1)/2:.1f}" fill="#059669">c1 = c1m = {c1m:.2f} m/s</text>')
    lines.append(f'<text class="ann" x="{(ox1 + x_u1)/2 + 12:.1f}" y="{(oy1 + y_c1)/2 - 12:.1f}" fill="#dc2626">w1 = {w1:.2f} m/s (β1b = {im["beta_1b"]:.2f}°)</text>')

    ox2, oy2 = 475.0, 290.0
    u2, c2m, c2u, w2, u2sf = im["u_2"], im["c_2m"], im["c_2u"], im["w_2"], im["u_2sf"]
    sc2 = min(355.0 / max(u2, 0.1), 160.0 / max(c2m, 0.1))
    c2 = math.hypot(c2m, c2u)
    lines.append('<rect x="445" y="70" width="425" height="285" fill="#f8fafc" stroke="#cbd5e1" rx="6"/>')
    lines.append(f'<text class="lblb" x="463" y="94">Section 2 — Blade Outlet (D2 = {im["d_2"]*1000:.1f} mm)</text>')

    x_u2, x_c2u, y_c2 = ox2 + u2 * sc2, ox2 + c2u * sc2, oy2 - c2m * sc2
    lines.append(f'<line x1="{ox2:.1f}" y1="{oy2:.1f}" x2="{x_u2:.1f}" y2="{oy2:.1f}" stroke="#2563eb" stroke-width="2.5" marker-end="url(#arr-b)"/>')
    lines.append(f'<line x1="{ox2:.1f}" y1="{oy2:.1f}" x2="{x_c2u:.1f}" y2="{y_c2:.1f}" stroke="#059669" stroke-width="2.5" marker-end="url(#arr-g)"/>')
    lines.append(f'<line x1="{x_u2:.1f}" y1="{oy2:.1f}" x2="{x_c2u:.1f}" y2="{y_c2:.1f}" stroke="#dc2626" stroke-width="2.5" marker-end="url(#arr-r)"/>')
    lines.append(f'<line x1="{x_c2u:.1f}" y1="{oy2:.1f}" x2="{x_c2u:.1f}" y2="{y_c2:.1f}" stroke="#d97706" stroke-width="1.6" stroke-dasharray="4,3"/>')
    lines.append(f'<text class="ann" x="{(ox2 + x_u2)/2:.1f}" y="{oy2 + 20:.1f}" text-anchor="middle" fill="#2563eb">u2 = {u2:.2f} m/s (slip u2sf = {u2sf:.2f} m/s)</text>')
    lines.append(f'<text class="ann" x="{(ox2 + x_c2u)/2 - 35:.1f}" y="{(oy2 + y_c2)/2 - 18:.1f}" fill="#059669">c2 = {c2:.2f} m/s (c2u = {c2u:.2f})</text>')
    lines.append(f'<text class="ann" x="858.0" y="{y_c2 - 10:.1f}" text-anchor="end" fill="#dc2626">w2 = {w2:.2f} m/s (β2b = {im["beta_2b"]:.2f}°)</text>')
    lines.append(f'<text class="lbl" x="{x_c2u - 6:.1f}" y="{oy2 - 12:.1f}" text-anchor="end" fill="#d97706">c2m = {c2m:.2f}</text>')

    lines.append("</svg>")
    out = CHARTS_DIR / "velocity_triangles.svg"
    out.write_text("\n".join(lines), encoding="utf-8")
    return out


def make_meridional_channel(data: dict) -> Path:
    CHARTS_DIR.mkdir(exist_ok=True)
    mer = _compute_meridional(data)
    w, h = 880, 440
    lines = _svg_open(
        w, h,
        f"Impeller Meridional Channel — D0 = {mer['d0']:.0f} mm · D2 = {mer['d2']:.0f} mm · b2 = {mer['b2']:.1f} mm",
        f"r_cvt = {mer['r_cvt']:.2f} mm · r_msl = {mer['r_msl']:.2f} mm · l_msl = {mer['l_msl']:.2f} mm · Leading edge θ1 = {mer['th1_deg']:.1f}°",
    )

    ox, oy = 140.0, 380.0
    sc_r = 275.0 / max(mer["r2"], 1.0)
    sc_z = 330.0 / max(mer["r_msl"] + mer["b2"], 1.0)
    pt = lambda r, z: (ox + z * sc_z, oy - r * sc_r)

    lines.append(f'<line x1="70" y1="{oy:.1f}" x2="{w - 40}" y2="{oy:.1f}" stroke="#64748b" stroke-width="1.4" stroke-dasharray="10,4,2,4"/>')
    lines.append(f'<text class="lbl" x="{w - 45}" y="{oy - 6:.1f}" text-anchor="end">Rotation axis Z</text>')

    hub_s = " ".join(f"{pt(r, z)[0]:.1f},{pt(r, z)[1]:.1f}" for r, z in mer["hub"])
    sh_s = " ".join(f"{pt(r, z)[0]:.1f},{pt(r, z)[1]:.1f}" for r, z in mer["shroud"])
    msl_s = " ".join(f"{pt(r, z)[0]:.1f},{pt(r, z)[1]:.1f}" for r, z in mer["msl"])
    sh_dry_s = " ".join(f"{pt(r, z)[0]:.1f},{pt(r, z)[1]:.1f}" for r, z in mer["shroud_dry"])
    chan_pts = hub_s + " " + " ".join(f"{pt(r, z)[0]:.1f},{pt(r, z)[1]:.1f}" for r, z in reversed(mer["shroud"]))

    lines.append(f'<polygon points="{chan_pts}" fill="#dbeafe" fill-opacity="0.55" stroke="none"/>')
    lines.append(f'<polyline fill="none" stroke="#1e3a8a" stroke-width="2.6" points="{hub_s}"/>')
    lines.append(f'<polyline fill="none" stroke="#1e3a8a" stroke-width="2.6" points="{sh_s}"/>')
    lines.append(f'<polyline fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4,3" points="{sh_dry_s}"/>')
    lines.append(f'<polyline fill="none" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="6,4" points="{msl_s}"/>')

    leh, les, lem = pt(*mer["le_hub"]), pt(*mer["le_sh"]), pt(*mer["le_msl"])
    lines.append(f'<line x1="{leh[0]:.1f}" y1="{leh[1]:.1f}" x2="{les[0]:.1f}" y2="{les[1]:.1f}" stroke="#ea580c" stroke-width="2.8"/>')
    lines.append(f'<circle cx="{lem[0]:.1f}" cy="{lem[1]:.1f}" r="4.5" fill="#ea580c"/>')
    lines.append(f'<text class="ann" x="{les[0] + 10:.1f}" y="{les[1] - 6:.1f}" fill="#ea580c">Leading edge (θ1={mer["th1_deg"]:.0f}°, b1={mer["b1"]:.1f} mm)</text>')

    p_out_h, p_out_s = pt(*mer["hub"][-1]), pt(*mer["shroud"][-1])
    lines.append(f'<line x1="{p_out_h[0]:.1f}" y1="{p_out_h[1]:.1f}" x2="{p_out_s[0]:.1f}" y2="{p_out_s[1]:.1f}" stroke="#059669" stroke-width="2.5"/>')
    lines.append(f'<text class="ann" x="{p_out_h[0] + 12:.1f}" y="{p_out_h[1] + 4:.1f}" fill="#059669">Outlet R2 = {mer["r2"]:.1f} mm (b2 = {mer["b2"]:.1f} mm)</text>')

    p_in_s, p_in_h = pt(*mer["shroud"][0]), pt(*mer["hub"][0])
    lines.append(f'<text class="ann" x="{p_in_s[0] - 10:.1f}" y="{p_in_s[1] - 8:.1f}" text-anchor="end" fill="#1e3a8a">R0 = {mer["r0"]:.1f} mm</text>')
    lines.append(f'<text class="ann" x="{p_in_h[0] - 10:.1f}" y="{p_in_h[1] + 4:.1f}" text-anchor="end" fill="#1e3a8a">R_hu = {mer["r_hu"]:.1f} mm</text>')

    lines.append("</svg>")
    out = CHARTS_DIR / "meridional_channel.svg"
    out.write_text("\n".join(lines), encoding="utf-8")
    return out


def make_blade_and_volute(data: dict) -> Path:
    CHARTS_DIR.mkdir(exist_ok=True)
    im = data["impeller"]
    vl = data["volute"]
    mer = _compute_meridional(data)

    r1, r1_hu, r2 = mer["le_msl"][0], mer["le_hub"][0], mer["r2"]
    b1, b2 = math.radians(im["beta_1b"]), math.radians(im["beta_2b"])
    z_blades = int(im["z"])
    t_mm = data["inputs"]["blade_thickness_m"] * 1000.0

    r_arc_out = (r2 * r2 - r1 * r1) / (2.0 * (r2 * math.cos(b2) - r1 * math.cos(b1)))
    p2 = (r2, 0.0)
    o_out = (r2 - r_arc_out * math.cos(b2), -r_arc_out * math.sin(b2))
    i1, i2 = _circle_intersections((0.0, 0.0), r1, o_out, r_arc_out)
    p_msl = i1 if i1[1] >= i2[1] else i2
    wrap_deg = math.degrees(math.atan2(p_msl[1], p_msl[0]))

    beta1_hu = math.atan((r1 / r1_hu) * math.tan(b1))
    r_arc_in = (r1 * r1 - r1_hu * r1_hu) / (2.0 * (r1 * math.cos(b1) - r1_hu * math.cos(beta1_hu)))
    vx, vy = (o_out[0] - p_msl[0]) / r_arc_out, (o_out[1] - p_msl[1]) / r_arc_out
    o_in = (p_msl[0] + r_arc_in * vx, p_msl[1] + r_arc_in * vy)
    r_in_cap = max(mer["r_hu"] * 0.9, r1_hu - 3.3)
    j1, j2 = _circle_intersections((0.0, 0.0), r_in_cap, o_in, r_arc_in)
    ang_msl = math.atan2(p_msl[1], p_msl[0])
    p_in = j1 if ((math.atan2(j1[1], j1[0]) - ang_msl) % (2 * math.pi)) <= ((math.atan2(j2[1], j2[0]) - ang_msl) % (2 * math.pi)) else j2

    r3 = vl["d_3"] * 500.0
    b3 = vl["b_3"] * 1000.0
    th_list = [vl["theta_3"]] + list(vl["theta"])
    b_list = [b3] + [v * 1000.0 for v in vl["b"]]

    stations = []
    for th_deg, b_mm in zip(th_list, b_list):
        dr = math.sqrt(max(0.0, (b_mm / 2.0) ** 2 - (b3 / 2.0) ** 2))
        rc = r3 + dr
        th = math.radians(th_deg)
        stations.append((th_deg, b_mm, rc, rc * math.cos(th), rc * math.sin(th)))

    w, h = 880, 520
    cx, cy = 400.0, 275.0
    max_r = stations[-1][2] + stations[-1][1] / 2.0
    sc = 195.0 / max(max_r, 1.0)

    lines = _svg_open(
        w, h,
        f"Hydraulic Plan Layout — Impeller z = {z_blades} Blades (G¹ Double-Arc) + Spiral Volute",
        f"D2 = {mer['d2']:.0f} mm · D3 = {vl['d_3']*1000:.0f} mm · Cutwater θ3 = {vl['theta_3']:.2f}° · Throat Ø{b_list[-1]:.2f} mm",
    )

    lines.append(f'<circle cx="{cx}" cy="{cy}" r="{r3 * sc:.1f}" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5,4"/>')
    lines.append(f'<circle cx="{cx}" cy="{cy}" r="{r2 * sc:.1f}" fill="#fef3c7" fill-opacity="0.35" stroke="#b45309" stroke-width="1.8"/>')
    lines.append(f'<circle cx="{cx}" cy="{cy}" r="{mer["r0"] * sc:.1f}" fill="#ffffff" stroke="#b45309" stroke-width="1.2" stroke-dasharray="3,3"/>')
    lines.append(f'<circle cx="{cx}" cy="{cy}" r="{mer["r_hu"] * sc:.1f}" fill="#cbd5e1" stroke="#334155" stroke-width="1.4"/>')

    def sample_arc(center, ps, pe, n=18):
        a1 = math.atan2(ps[1] - center[1], ps[0] - center[0])
        a2 = math.atan2(pe[1] - center[1], pe[0] - center[0])
        r = math.hypot(ps[0] - center[0], ps[1] - center[1])
        da = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi
        return [(center[0] + r * math.cos(a1 + da * i / n), center[1] + r * math.sin(a1 + da * i / n)) for i in range(n + 1)]

    camber = sample_arc(o_in, p_in, p_msl, 12) + sample_arc(o_out, p_msl, p2, 22)[1:]
    for k in range(z_blades):
        ang = math.radians(k * (360.0 / z_blades))
        ca, sa = math.cos(ang), math.sin(ang)
        pts = [f"{cx + (x*ca - y*sa) * sc:.1f},{cy - (x*sa + y*ca) * sc:.1f}" for x, y in camber]
        lines.append(f'<polyline fill="none" stroke="#92400e" stroke-width="3.0" stroke-linecap="round" points="{" ".join(pts)}"/>')

    cl_pts, out_pts = [], []
    for th_deg, b_mm, rc, x_mm, y_mm in stations:
        cl_pts.append(f"{cx + x_mm * sc:.1f},{cy - y_mm * sc:.1f}")
        r_ext = rc + b_mm / 2.0
        th = math.radians(th_deg)
        out_pts.append(f"{cx + r_ext * math.cos(th) * sc:.1f},{cy - r_ext * math.sin(th) * sc:.1f}")
        lines.append(f'<circle cx="{cx + x_mm * sc:.1f}" cy="{cy - y_mm * sc:.1f}" r="{(b_mm / 2.0) * sc:.1f}" fill="#bfdbfe" fill-opacity="0.3" stroke="#2563eb" stroke-width="1.1"/>')

    lines.append(f'<polyline fill="none" stroke="#1d4ed8" stroke-width="2.0" stroke-dasharray="5,3" points="{" ".join(cl_pts)}"/>')
    lines.append(f'<polyline fill="none" stroke="#1e3a8a" stroke-width="2.4" points="{" ".join(out_pts)}"/>')

    st_thr = stations[-1]
    x_thr, y_thr = cx + st_thr[3] * sc, cy - st_thr[4] * sc
    y_top = cy - 175.0 * sc
    r_t, r_d = (st_thr[1] / 2.0) * sc, 32.5 * sc
    lines.append(
        f'<polygon points="{x_thr - r_t:.1f},{y_thr:.1f} {x_thr + r_t:.1f},{y_thr:.1f} '
        f'{x_thr + r_d:.1f},{y_top:.1f} {x_thr - r_d:.1f},{y_top:.1f}" '
        f'fill="#dbeafe" fill-opacity="0.55" stroke="#1e3a8a" stroke-width="2.0"/>'
    )
    lines.append(f'<text class="ann" x="{x_thr:.1f}" y="{y_top - 10:.1f}" text-anchor="middle" fill="#1e3a8a">DN65 Discharge</text>')

    lines.append('<rect x="640" y="95" width="215" height="170" fill="#f8fafc" stroke="#cbd5e1" rx="6"/>')
    lines.append('<text class="lblb" x="655" y="118">Key Parameters</text>')
    items = [
        f"Impeller D2: {mer['d2']:.1f} mm",
        f"Base circle D3: {vl['d_3']*1000:.1f} mm",
        f"Blades z = {z_blades} (t = {t_mm:.1f} mm)",
        f"R_arc_out: {r_arc_out:.1f} mm",
        f"R_arc_in: {r_arc_in:.1f} mm",
        f"Wrap angle: {wrap_deg:.1f}°",
        f"Volute throat: Ø{b_list[-1]:.2f} mm",
    ]
    for i, it in enumerate(items):
        lines.append(f'<text class="lbl" x="655" y="{140 + i * 18}">• {it}</text>')

    lines.append("</svg>")
    out = CHARTS_DIR / "blade_and_volute.svg"
    out.write_text("\n".join(lines), encoding="utf-8")
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate 4 vector SVG charts from the universal calculator JSON results.")
    parser.add_argument("--json", type=Path, default=DEFAULT_JSON, help="Path to calculator JSON file")
    args = parser.parse_args()

    data = json.loads(args.json.read_text(encoding="utf-8"))
    make_performance_curves(data)
    make_velocity_triangles(data)
    make_meridional_channel(data)
    make_blade_and_volute(data)
    print(f"[OK] Generated 4 SVG charts in {CHARTS_DIR}/ from {args.json.name}.")


if __name__ == "__main__":
    main()
