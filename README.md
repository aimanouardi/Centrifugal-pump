# Back Pull-Out Centrifugal Pump (EN 733 / ISO 2858)

![Author](https://img.shields.io/badge/Author-Aiman%20Ouardi-1d4ed8)
![CAD](https://img.shields.io/badge/CAD-SolidWorks%202026-0f172a)
![Duty](https://img.shields.io/badge/BEP-46.8%20m%C2%B3%2Fh%20%40%2020%20m-0284c7)
![CAD Check](https://img.shields.io/badge/Interferences-0%20mm%C2%B3-16a34a)
![Solver](https://img.shields.io/badge/Python-Universal%20Sizing%20Calculator-2563eb)

Complete hydraulic sizing, structural shaft/bearing verification, and 3D SolidWorks mechanical design of a **single-stage radial centrifugal pump** in an industrial **Back Pull-Out (`EN 733 / ISO 2858`)** layout (`11` unique parts, `26` assembly instances, `48.11 kg`, `0` interferences).

Alongside the reference SolidWorks model (`Q = 0.013 m³/s`, `H = 20 m`), this repository includes a **universal Python sizing tool** ([calculator/pump_calculator.py](calculator/pump_calculator.py)) that lets anyone compute a complete radial centrifugal pump from **just 4 inputs**: flow rate `Q`, head `H`, motor slip `s`, and grid frequency `f`.

| Front View (`DN100` Suction / `DN65` Discharge) | X-Ray View (Internal Rotor, Seal & Bearings) |
| :---: | :---: |
| ![Assembled Front](renders/Pompa_Centrifuga_montato_fronte.png) | ![X-Ray Section](renders/Pompa_Centrifuga_sezione.png) |

| Rear Back Pull-Out Frame | Axial Exploded View (Impeller + 8 Blades) |
| :---: | :---: |
| ![Assembled Rear](renders/Pompa_Centrifuga_montato_retro.png) | ![Back Pull-Out Exploded](renders/Pompa_Centrifuga_esploso.png) |

---

## Why I Built This Project

In university turbomachinery courses, centrifugal pump design often stops at velocity triangles on paper. I wanted to carry a real hydraulic design **all the way from four duty-point numbers into a maintainable industrial 3D assembly** and verify every mechanical detail along the way:

- **Why Back Pull-Out (`EN 733 / ISO 2858`)?** On real industrial piping, unbolting `DN100` / `DN65` flanges just to change a mechanical seal or bearing is a nightmare. Designing a rear-opening volute (`Ø260 mm` bore > `Ø253 mm` impeller) lets the entire rotating group slide straight out the back by removing `8 × M10` screws while leaving the casing bolted to the pipes.
- **Why 4 poles (`1455 rpm`) instead of 2 or 6?** Running the feasibility study across standard induction motors shows the trade-off clearly: a 2-pole motor (`2910 rpm`) gains a few points of efficiency (`70.7%`) but jumps `NPSHr` to `2.54 m` (much higher cavitation risk); a 6-pole motor (`970 rpm`) balloons the impeller to `Ø372.5 mm`. The 4-pole choice (`K = 0.3315`) keeps a pure radial impeller (`Ø253 mm`) with low cavitation risk (`NPSHr = 1.01 m` at the eye, `0.46 m` at the blade leading edge).
- **Why shut-off (closed valve) controls shaft strength:** At the Best Efficiency Point (BEP), pressure around the volute is fairly balanced (`76.2 N` radial force). At closed-valve shut-off, volute pressure asymmetry pushes radial thrust up **5.5× to `418.4 N`**, which sets the controlling overhung bending moment on the `AISI 316L` shaft (`SF = 1.76` including the `K_f = 1.6` keyway notch factor).

I wrote the calculation library and chart automation in Python to test design points quickly and keep the math 100% reproducible, while making every engineering and CAD architecture choice transparent so students and engineers can explore, critique, or reuse the calculator for their own projects.

---

## Reference Duty Point (`Q = 0.013 m³/s`, `H = 20 m`, `s = 3%`, `f = 50 Hz`)

| Parameter | Value | Notes |
| :--- | :--- | :--- |
| **Duty Point (BEP)** | `0.013 m³/s` (`46.8 m³/h`) · `20.0 m` head | Water at `20 °C` (`ρ = 998 kg/m³`) |
| **Motor & Speed** | `4-pole` induction motor (`50 Hz`, `3%` slip) → **`1,455 rpm`** | Dimensionless specific speed `K = 0.3315` (pure radial) |
| **Power, Torque & Efficiency** | `P = 3.86 kW` · `T = 25.33 N·m` · `η_tot = 66.1%` | `η_h = 82.0%` · `η_v = 93.9%` · `η_mv = 85.8%` |
| **Cavitation (`NPSHr`)** | `0.97 m` (suction eye) / `0.46 m` (leading edge) | Optimized `Ø98 mm` suction eye (`D_0`) |
| **Impeller & Blades** | `D2 = 253 mm`, `b2 = 9.2 mm`, `z = 8` blades (`t = 3 mm`) | `G¹` tangent double-arc blades (`β1b = 22.53° → β2b = 28.11°`) |
| **Spiral Volute & Flanges** | Base circle `D3 = 278 mm`, throat `Ø46.23 mm` (`9` stations) | `EN 1092-1 PN16` `DN100` suction / `DN65` discharge |
| **Shaft & Bearings** | `AISI 316L` stepped shaft (`Ø18/20/24`) · `2× ISO 6204-2Z` | Shut-off Von Mises `SF = 1.76` (`K_f = 1.6`) · `L10h > 250,000 h` |
| **3D CAD Assembly** | **`48.11 kg`** (`11` parts, `26` instances) | `100%` fully defined sketches · `0` errors · `0.0000 mm³` interference |

---

## Hydraulic Analysis Plots

All four vector charts are generated directly from [calculator/pump_calc_results.json](calculator/pump_calc_results.json):

![Performance Curves](charts/performance_curves.svg)
![Velocity Triangles](charts/velocity_triangles.svg)
![Meridional Channel](charts/meridional_channel.svg)
![Impeller and Volute Layout](charts/blade_and_volute.svg)

---

## Try the Universal Pump Calculator Yourself

Want to size a different pump (say `Q = 0.025 m³/s`, `H = 35 m`, `60 Hz`)? Just run the Python script—it automatically compares 2/4/6/8-pole motors, sizes the shaft, hub, suction eye, meridional channel, velocity triangles, blade count, and 9 volute stations, checks shaft stress and bearing life, and lets you regenerate all four SVG charts:

```bash
# Run with custom parameters and export JSON:
python calculator/pump_calculator.py 0.013 20 --slip 3.0 --hz 50 --json calculator/pump_calc_results.json

# Or run interactively (guided prompts):
python calculator/pump_calculator.py

# Regenerate all 4 SVG hydraulic plots from the JSON:
python analysis/generate_pump_charts.py
```

---

## Exploring the Files

- **Full Design & Calculation Report:** [docs/Centrifugal_Pump_Engineering_Technical_Report.md](docs/Centrifugal_Pump_Engineering_Technical_Report.md) · **[PDF Version](docs/Centrifugal_Pump_Engineering_Technical_Report.pdf)**
- **SolidWorks 3D Assembly & 11 Parts:** [cad/Pompa_Centrifuga.SLDASM](cad/Pompa_Centrifuga.SLDASM) (and parts in [cad/](cad/))
- **Neutral STEP AP214 Models (for ANSYS, OpenFOAM, or any CAD):** [exports/STEP/](exports/STEP/)
- **Individual CAD Mass & BOM Sheets:** [docs/spec_reports/Pompa_Centrifuga_SpecReport.md](docs/spec_reports/Pompa_Centrifuga_SpecReport.md) (and all 11 part sheets in [docs/spec_reports/](docs/spec_reports/))

### Repository Layout

```text
Pompa_Centrifuga_Q13_H20/
├── README.md                                              # Project overview
├── cad/                                                   # SolidWorks assembly (.SLDASM) & 11 parts (.SLDPRT)
├── exports/
│   └── STEP/                                              # Neutral STEP AP214 files (assembly + 11 parts)
├── calculator/
│   ├── pump_calculator.py                                 # Universal 4-input pump sizing CLI & solver
│   ├── pump_calc_results.json                             # Output data for the reference Q=0.013, H=20 pump
│   └── lib/                                               # Modular hydraulic & shaft/bearing calculation modules
├── analysis/
│   └── generate_pump_charts.py                            # Standalone SVG plot generator
├── charts/                                                # 4 vector SVG charts (curves, triangles, meridional, volute)
├── renders/                                               # 4 Full HD renders (front, rear, X-Ray, Back Pull-Out exploded)
└── docs/
    ├── Centrifugal_Pump_Engineering_Technical_Report.md   # Complete engineering report & bibliography
    ├── Centrifugal_Pump_Engineering_Technical_Report.pdf  # Printable PDF version
    └── spec_reports/                                      # Per-part & assembly CAD mass/BOM reports
```

---

## Main Technical References

Every hydraulic correlation, slip factor, radial thrust model, and mechanical standard is cited in Section 7 of the [Technical Report](docs/Centrifugal_Pump_Engineering_Technical_Report.md):

- **Turbomachinery & Pump Design:** G. Ventrone (*Macchine Idrauliche / Turbomacchine*), H. H. Anderson (*Centrifugal Pumps*), A. J. Stepanoff (*Centrifugal and Axial Flow Pumps*), F. J. Wiesner (*ASME Slip Factors for Centrifugal Impellers*, 1967), J. F. Gülich (*Centrifugal Pumps*).
- **Machine Design & Standards:** Budynas & Nisbett (*Shigley's Mechanical Engineering Design*), `EN 733 / ISO 2858`, `EN 1092-1 PN16`, `DIN 24960 / EN 12756`, `ISO 281`, `ISO 1940-1 (G6.3)`, `DIN 6885`, `ISO 4762`, `ISO 286`.

---

*Questions, suggestions, or pull requests on the calculator are always welcome!*

**Author:** Aiman Ouardi · **Timeline:** `Dec 2026`
