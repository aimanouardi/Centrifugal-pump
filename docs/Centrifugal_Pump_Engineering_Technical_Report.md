# Single-Stage Back Pull-Out Centrifugal Pump (EN 733 / ISO 2858): Design & Engineering Report

| Project Summary | Details |
| :--- | :--- |
| **Machine / Layout** | Single-Stage Radial **Back Pull-Out** Centrifugal Pump (`EN 733 / ISO 2858`) |
| **Author** | **Aiman Ouardi** |
| **Timeline** | December 2026 (`Rev.02 — Back Pull-Out`) |
| **Design Inputs (4 Parameters)** | Flow rate $Q = 0.013\text{ m}^3/\text{s}$ (`46.8 m³/h`) · Head $H = 20.0\text{ m}$ · Slip $s = 3.0\%$ · Grid $f = 50\text{ Hz}$ |
| **Selected Operating Point** | `4-pole` motor · `1,455 rpm` · `P = 3.86 kW` · `T = 25.33 N·m` · `η_tot = 66.1%` · `NPSHr = 0.46 m` |
| **3D CAD & Export** | SolidWorks 2026 (`MMGS / SI`) · `48.11 kg` (`6,427 cm³`) · `11` parts / `26` instances · `0` interferences · `STEP AP214` (`1.65 MB`) |

> [!NOTE]
> **Reproducible Sizing:** Every hydraulic dimension, velocity triangle, volute cross-section, shaft stress check, and bearing life calculation in this report is reproduced by running [calculator/pump_calculator.py](../calculator/pump_calculator.py) (which saves [pump_calc_results.json](../calculator/pump_calc_results.json)). All textbooks, empirical correlations, and ISO/EN/DIN standards used are listed in [Section 7](#7-references-textbooks--standards).

---

## 1. Project Overview & Mechanical Architecture

This report walks through the complete hydraulic, structural, and 3D SolidWorks design of a **single-stage radial centrifugal pump** built in an industrial **Back Pull-Out** layout (`EN 733 / ISO 2858`).

Most textbook pump exercises stop at 1D velocity triangles. Here, the goal was to bridge the gap from **four basic inputs** (`Q`, `H`, motor slip `s`, grid frequency `f`) all the way to a realistic, serviceable 3D mechanical assembly (`11` unique parts, `26` total instances, `0` interferences) using the classical **Ventrone / Anderson** hydraulic sizing workflow combined with **Wiesner** slip estimation and **Stepanoff** radial thrust verification.

| Front View (`DN100` Suction / `DN65` Discharge) | Rear View (Back Pull-Out Frame & Bearing Support) |
| :---: | :---: |
| ![Assembled Front](../renders/Pompa_Centrifuga_montato_fronte.png) | ![Assembled Rear](../renders/Pompa_Centrifuga_montato_retro.png) |

| X-Ray Casing View (Internal Rotor, Seal & Bearings) | Axial Back Pull-Out Exploded View (Impeller + 8 Blades) |
| :---: | :---: |
| ![X-Ray Section](../renders/Pompa_Centrifuga_sezione.png) | ![Back Pull-Out Exploded](../renders/Pompa_Centrifuga_esploso.png) |

---

## 2. Motor Feasibility Study & Energy Balance (`Q, H, s, f`)

### 2.1 Specific Speed & Choosing the Right Number of Motor Poles

A centrifugal pump is usually direct-coupled to a standard 3-phase asynchronous induction motor. Given the grid frequency $f$ (`50 Hz`), pole count $n_p \in \{2, 4, 6, 8\}$, and motor slip $s$ (`3%`), the shaft speed and dimensionless specific speed $K$ follow directly:

$$
n = \frac{120\,f}{n_p}\left(1 - \frac{s}{100}\right) \quad [\text{rpm}], \qquad \omega = \frac{2\pi n}{60} \quad [\text{rad/s}], \qquad K = \frac{\omega\sqrt{Q}}{(g H)^{3/4}}
$$

The specific speed $K$ dictates the shape of the impeller: low values ($0.2 \le K \le 0.55$) correspond to pure radial impellers (narrow passages, large outer diameter $D_2$), while higher values transition toward mixed-flow shapes. Comparing the feasible standard motors for `Q = 0.013 m³/s` and `H = 20 m`:

| Motor Option | Speed $n$ [rpm] | Specific Speed $K$ | Flow Coeff. $\varphi$ | Head Coeff. $\psi$ | Est. $\eta_{\text{tot}}$ | Impeller $D_2$ [mm] | Width $b_2$ [mm] | $NPSH_r$ [m] |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 poles | `2,910` | `0.6630` | `0.1204` | `0.4640` | `70.69%` | `134.9` | `12.39` | `2.54` |
| **4 poles (Selected)** | **`1,455`** | **`0.3315`** | **`0.0918`** | **`0.5270`** | **`66.06%`** | **`253.2`** | **`9.23`** | **`1.01`** |
| 6 poles | `970` | `0.2210` | `0.0784` | `0.5480` | `59.34%` | `372.5` | `7.49` | `0.59` |

**Why 4 poles (`1,455 rpm`) wins:** Running at `2,910 rpm` (2 poles) gains ~`4.6%` efficiency, but pushes `K = 0.663` outside the pure-radial range and raises `NPSHr` to `2.54 m` (more prone to suction cavitation). Dropping to `970 rpm` (6 poles) lowers `NPSHr` further but blows the impeller up to `Ø372.5 mm` with poor efficiency (`59.3%`). The **4-pole motor** hits the engineering sweet spot: pure radial geometry (`K = 0.3315`), compact `Ø253 mm` impeller, and low cavitation demand (`1.01 m` at the eye).

### 2.2 Power Balance & Efficiencies at BEP

| Quantity | Symbol | Value | Unit |
| :--- | :---: | ---: | :--- |
| Design volumetric flow rate | $Q$ | `0.013` (`46.80`) | m³/s (m³/h) |
| Manometric head | $H$ | `20.00` | m |
| Useful hydraulic power | $P_u = \rho g Q H$ | `2.550` | kW |
| Hydraulic / volumetric / mechanical efficiency | $\eta_h / \eta_v / \eta_{mv}$ | `82.0% / 93.93% / 85.76%` | — |
| Total estimated efficiency (Anderson correlation) | $\eta_{\text{tot}}$ | `66.06%` | — |
| Absorbed shaft power | $P_{\text{sh}}$ | `3.860` | kW |
| Nominal shaft torque | $T$ | `25.33` | N·m |
| Required NPSH (suction eye / blade leading edge) | $NPSH_{r,0} / NPSH_{r,1}$ | `0.97 / 0.46` | m |

![Estimated Performance Curves](../charts/performance_curves.svg)

---

## 3. Hydraulic Design: Impeller, Blades & Spiral Volute

### 3.1 Velocity Triangles & Why Finite Blade Count Matters

In an ideal impeller with infinitely many zero-thickness blades, the fluid would leave at the exact blade metal angle $\beta_{2b}$. In a real impeller with finite blades (`t = 3 mm`), two real effects occur:
1. **Blade blockage ($x_1 = 0.7477$, $x_2 = 0.9359$):** The metal thickness physically narrows the flow passage, accelerating the meridional velocity $c_m$.
2. **Fluid slip (Wiesner correlation):** Relative circulation inside each blade channel deflects the outlet flow backward by a slip velocity $u_{2sf} = 3.09\text{ m/s}$, meaning the blade metal angle must be steeper than the ideal fluid angle to deliver the target Euler head.

The solver iterates blade count $z$ and blockage until the metal angle change stays smooth ($|\beta_{2b} - \beta_{1b}| \le 8^\circ$), converging cleanly on **`z = 8` backward-curved blades**:

| Parameter | Section 1 (Blade Inlet, $\theta_1 = 30^\circ$) | Section 2 (Blade Outlet) |
| :--- | :---: | :---: |
| Reference diameter [mm] | $D_{1,\text{msl}} = 79.03$ | $D_2 = 253.0$ |
| Channel width [mm] | $b_1 = 28.07$ | $b_2 = 9.20$ |
| Peripheral velocity $u$ [m/s] | `6.02` | `19.27` |
| Meridional velocity $c_m$ [m/s] | `1.87` | `2.02` |
| Tangential velocity $c_u$ [m/s] | `0.00` *(axial/radial inflow, no pre-swirl)* | `15.49` |
| Relative velocity $w$ [m/s] | `4.87` | `4.29` |
| Blade metal angle $\beta_b$ [°] | **`22.53°`** | **`28.11°`** |
| Degree of reaction $\varepsilon$ [-] | — | `0.6783` |

![Velocity Triangles](../charts/velocity_triangles.svg)

### 3.2 Meridional Channel & `G¹` Double-Arc Blade Profile

- **NPSH-optimized suction eye:** Setting $D_0 = 98.0\text{ mm}$ around the $D_{\text{hu}} = 26.0\text{ mm}$ hub minimizes the inlet relative velocity peak and drops required $NPSH_{r,1}$ to `0.46 m`. The mean streamline turns smoothly from axial to radial ($D_{\text{msl}} = 62.0\text{ mm}$, $r_{\text{cvt}} = 45.54\text{ mm}$, $r_{\text{msl}} = 63.54\text{ mm}$, total meridional length $l_{\text{msl}} = 131.77\text{ mm}$).
- **Backward-curved blade geometry (`t = 3.0 mm`):** Constructed analytically as a **$G^1$ tangent double circular arc** ($R_{\text{ext}} = 96.17\text{ mm}$, $R_{\text{int}} = 31.19\text{ mm}$, wrap angle `95.84°`)—far smoother than a single-arc approximation and easy to machine or braze between the `CuSn6` shrouds (`0.05 mm` capillary brazing clearance).

![Meridional Channel](../charts/meridional_channel.svg)

### 3.3 Circular-Section Spiral Volute & Conical Diffuser

To collect the high-velocity water leaving the impeller (`c2 = 15.62 m/s`) without excessive shock losses and convert kinetic energy into static pressure, the spiral volute grows progressively in cross-sectional area across **9 circular stations** around the base circle ($D_3 = 278.0\text{ mm}$, cutwater tongue at $\theta_3 = 32.08^\circ$, initial chord $b_3 = 13.8\text{ mm}$) up to the `360°` throat ($c_{\text{thr}} = 7.74\text{ m/s}$, $A_{\text{thr}} = 1,678.6\text{ mm}^2$). From the throat, a straight tangential conical diffuser (half-angle `3.07°`—well below the ~`5°–7°` boundary-layer separation limit) expands gently up to the **EN 1092-1 PN16 DN65** discharge flange:

| Station | Angle $\theta$ | Internal Fluid $\varnothing$ $b(\theta)$ [mm] | Cast Iron Outer $\varnothing$ [mm] | Flow Area [mm²] |
| :---: | ---: | ---: | ---: | ---: |
| `S00` *(cutwater)* | `32.08°` | `13.80` | `27.80` | `149.6` |
| `S01` | `45.00°` | `16.35` | `30.35` | `210.0` |
| `S02` | `90.00°` | `23.12` | `37.12` | `419.8` |
| `S03` | `135.00°` | `28.31` | `42.31` | `629.5` |
| `S04` | `180.00°` | `32.69` | `46.69` | `839.3` |
| `S05` | `225.00°` | `36.55` | `50.55` | `1,049.2` |
| `S06` | `270.00°` | `40.04` | `54.04` | `1,259.2` |
| `S07` | `315.00°` | `43.25` | `57.25` | `1,469.1` |
| `S08` *(throat)* | `360.00°` | `46.23` | `60.23` | `1,678.6` |

![Impeller and Volute Layout](../charts/blade_and_volute.svg)

---

## 4. Back Pull-Out Mechanical Design & Structural Verification

### 4.1 Why Back Pull-Out Matters in Real Plants (`EN 733 / ISO 2858`)

In an industrial installation, the suction (`DN100`) and discharge (`DN65`) pipes are heavy, flanged, and aligned on supports. A **Back Pull-Out** design ensures that maintenance technicians can unbolt the rear cover (`8 × M10`), slide out the entire bearing frame, shaft, mechanical seal, and impeller as one cartridge, service it on a bench, and slide it back in—**without ever disturbing the plant piping**:

- **Volute Casing (`01_Voluta`, `EN-GJL-250`):** Rear opening $\varnothing 260\text{ mm}$ (clears the $\varnothing 253\text{ mm}$ impeller cleanly), $\varnothing 304\text{ mm}$ mating flange with `8 × M10` tapped holes on `PCD 282 mm`, and integral mounting foot at `Y = -200 mm`.
- **Rear Cover (`05_Coperchio_Posteriore`, `EN-GJL-250`):** Registers into the casing via a precision $\varnothing 259.6\text{ mm}$ centering spigot (`H7/f7` fit), houses the $\varnothing 36\text{ mm}$ mechanical seal chamber, and bolts down with `8 × ISO 4762 M10×25` stainless screws (`AISI 304`).
- **Mechanical Seal (`08_Tenuta_Meccanica`):** Standard `DIN 24960 / EN 12756` cartridge (`SiC / Carbon` faces, `AISI 316` body) running on the $\varnothing 24\text{ mm}$ stepped shaft sleeve.
- **Bearing Frame (`06_Supporto_Cuscinetti`) & Bearings (`07_Cuscinetto_6204` ×2):** Cast-iron lantern housing with rear support foot coplanar with the volute base (`Y = -200 mm`) and twin $\varnothing 47\text{ H7}$ bores holding two greased-for-life **`ISO 6204-2Z`** deep-groove ball bearings ($\varnothing 20 \times \varnothing 47 \times 14\text{ mm}$).
- **Rotor Assembly:** Stepped **`AISI 316L`** stainless shaft ($\varnothing 14 / \varnothing 18 / \varnothing 24 / \varnothing 20 / \varnothing 18$), `2 × DIN 6885 6×6×32` parallel keys (`C45`), shrouded **`CuSn6`** bronze impeller dynamically balanced to `ISO 1940 G6.3`, locked on the suction side by a streamlined **`M14` hydrodynamic nose nut** (`09_Ogiva_Bloccaggio`).

### 4.2 Shaft Combined Bending–Torsion & Bearing Life (`L10h`)

A common mistake in beginner pump designs is sizing the shaft only for nominal torque (`25.33 N·m`), which would give $d_{\text{sh},\min} = 16.26\text{ mm}$ (rounded to `18 mm`). In reality, the controlling load is **overhung bending at closed-valve shut-off**: while pressure around the spiral volute is fairly uniform at BEP (`F_r = 76.2 N`), throttling the discharge valve shut creates severe pressure asymmetry around the impeller, multiplying radial thrust by **5.5×** to **`418.4 N`** (Stepanoff correlation).

Checking the `Ø18 mm` stepped `AISI 316L` shaft ($S_y = 205\text{ MPa}$) under combined shut-off bending (`35.57 N·m`) + nominal torsion (`25.33 N·m`) with a keyway fatigue/notch factor $K_f = 1.6$ (Shigley):

| Check | Calculated Value | Allowable / Target | Status |
| :--- | ---: | :---: | :---: |
| Volute radial thrust at BEP / shut-off ($F_{r,\text{BEP}} / F_{r,\max}$) | `76.2 N` / `418.4 N` | Stepanoff correlation | Computed |
| Estimated residual axial thrust ($F_{\text{ax}}$) | `962.6 N` | Supported by `6204-2Z` | Computed |
| Torsional shear stress ($\tau_t$) | `22.12 MPa` | $\le 30.0\text{ MPa}$ | **PASS** |
| Peak cantilever bending stress at shut-off ($\sigma_b$) | `62.12 MPa` | — | Computed |
| Notched Von Mises equivalent stress ($\sigma_{\text{vM}} \cdot K_f$) | `116.77 MPa` | $S_y = 205\text{ MPa}$ (`AISI 316L`) | **PASS (`SF = 1.76`)** |
| Bearing fatigue life (`2 × ISO 6204-2Z`, $C = 13.5\text{ kN}$) | $P_{\text{eq}} = 457.6\text{ N}$ | $L_{10h} \ge 40,000\text{ h}$ | **PASS (`> 250,000 h`)** |

---

## 5. Bill of Materials (BOM), Mass Properties & CAD Model Check

All 11 native SolidWorks parts and the master assembly (`Pompa_Centrifuga.SLDASM`) were verified before exporting the neutral **STEP AP214** models:
- **Rebuild & Sketch Constraints:** `100%` fully defined sketches across all 11 parts · `0` feature errors or warnings.
- **Assembly Interference Check:** **PASS — `0` interferences (`0.0000 mm³`)** across all `26` instances.
- **Measured Total Mass:** **`48.1055 kg`** · **Volume:** `6,427.1 cm³` · **Center of Mass:** `(-22.34, 0.34, 17.71) mm` · **Principal Moments:** `(0.387, 0.650, 0.795) kg·m²`.

| Code | Component | Qty | Material | Unit [kg] | Total [kg] | Process & Notes |
| :--- | :--- | :---: | :--- | ---: | ---: | :--- |
| `PMP-001` | [01_Voluta](../cad/01_Voluta.SLDPRT) | `1` | `EN-GJL-250` | `21.944` | `21.944` | Sand casting + CNC `DN100`/`DN65` flanges & `Ø260` rear bore |
| `PMP-005` | [05_Coperchio_Posteriore](../cad/05_Coperchio_Posteriore.SLDPRT) | `1` | `EN-GJL-250` | `12.528` | `12.528` | Casting + CNC `Ø259.6` spigot (`H7/f7`) & `Ø36` seal chamber |
| `PMP-003` | [03_Girante](../cad/03_Girante.SLDPRT) | `1` | `CuSn6` | `7.354` | `7.354` | Profile turning + `ISO 1940 G6.3` dynamic balancing |
| `PMP-006` | [06_Supporto_Cuscinetti](../cad/06_Supporto_Cuscinetti.SLDPRT) | `1` | `EN-GJL-250` | `4.485` | `4.485` | Casting + boring `Ø47 H7` bearing seats & support foot |
| `PMP-004` | [04_Pala](../cad/04_Pala.SLDPRT) | `8` | `CuSn6` | `0.072` | `0.579` | `G¹` double-arc blade profile, brazed to impeller shrouds |
| `PMP-002` | [02_Albero](../cad/02_Albero.SLDPRT) | `1` | `AISI 316L` | `0.552` | `0.552` | Turning + grinding `Ø20`/`Ø24` seats + `DIN 6885` keyways |
| `PMP-007` | [07_Cuscinetto_6204](../cad/07_Cuscinetto_6204.SLDPRT) | `2` | `100Cr6` *(steel)* | `0.141` | `0.281` | `ISO 6204-2Z` deep-groove ball bearing (`Ø20×Ø47×14`) |
| `PMP-011` | [11_Vite_ISO4762_M10x25](../cad/11_Vite_ISO4762_M10x25.SLDPRT) | `8` | `AISI 304 (A2-70)` | `0.029` | `0.232` | `ISO 4762 M10×25` rear cover fastening bolts |
| `PMP-008` | [08_Tenuta_Meccanica](../cad/08_Tenuta_Meccanica.SLDPRT) | `1` | `AISI 316 / SiC` | `0.099` | `0.099` | `DIN 24960 / EN 12756` mechanical seal for `Ø24 mm` shaft |
| `PMP-009` | [09_Ogiva_Bloccaggio](../cad/09_Ogiva_Bloccaggio.SLDPRT) | `1` | `CuSn6` | `0.036` | `0.036` | Streamlined `M14` hydrodynamic impeller lock nut |
| `PMP-010` | [10_Linguetta_DIN6885](../cad/10_Linguetta_DIN6885.SLDPRT) | `2` | `C45 (1.0503)` | `0.009` | `0.017` | Parallel key `6×6×32 mm` (impeller + drive coupling) |
| **TOTAL** | **[Pompa_Centrifuga.SLDASM](../cad/Pompa_Centrifuga.SLDASM)** | **`26`** | **Multi-Material** | — | **`48.106`** | **[STEP AP214](../exports/STEP/Pompa_Centrifuga.STEP) (`1.65 MB`) · `0` interferences** |

---

## 6. Current Scope & Next Steps Before Prototyping

The 1D analytical sizing and interference-free 3D assembly form a strong engineering baseline, while two numerical steps would be the logical next stage before manufacturing a physical prototype:

1. **3D CFD Simulation (OpenFOAM / ANSYS CFX / SolidWorks Flow Simulation):** Import [Pompa_Centrifuga.STEP](../exports/STEP/Pompa_Centrifuga.STEP) to extract the internal wet fluid volume and numerically validate the $H(Q)$ curve, actual hydraulic efficiency, and local pressure drop around the impeller leading edge and volute cutwater tongue (local cavitation check).
2. **Hydrostatic & Rotordynamic FEA:** Check volute casing stresses under hydrostatic shop-test pressure ($1.5 \times \text{PN16} = 24\text{ bar}$) and confirm the rotor's first lateral critical speed lies comfortably above the `1,455 rpm` operating speed.

---

## 7. References, Textbooks & Standards

### 7.1 Turbomachinery & Mechanical Engineering Textbooks
- **G. Ventrone**, *Macchine Idrauliche / Turbomacchine*, Libreria Cortina Padova — Core 1D hydraulic sizing methodology (dimensionless specific speed $K$, suction eye optimization, meridional channel discretization, and velocity triangle iteration).
- **H. H. Anderson**, *Centrifugal Pumps*, Trade & Technical Press — Empirical total efficiency ($\eta_{\text{tot}}$) and area-ratio design correlations.
- **A. J. Stepanoff**, *Centrifugal and Axial Flow Pumps: Theory, Design, and Application*, John Wiley & Sons — Volute radial thrust correlation ($K_r$ at BEP and closed-valve shut-off) and cavitation ($NPSH_r$) design guidance.
- **F. J. Wiesner**, *"A Review of Slip Factors for Centrifugal Impellers"*, *ASME Journal of Engineering for Power*, Vol. 89, No. 4, 1967 — Impeller outlet slip velocity ($u_{2sf}$) model.
- **J. F. Gülich**, *Centrifugal Pumps*, Springer — Reference on spiral volute diffusion, axial/radial thrust estimation, and industrial pump mechanics.
- **R. G. Budynas & J. K. Nisbett**, *Shigley's Mechanical Engineering Design*, McGraw-Hill — Combined bending-torsion Von Mises shaft verification and keyway stress concentration factor ($K_f$).

### 7.2 International Standards
- **EN 733 / ISO 2858** — *End-suction centrifugal pumps (16 bar) — Designation, nominal duty point and dimensions* (Back Pull-Out serviceable layout).
- **EN 1092-1 (PN16)** — *Flanges and their joints — Circular flanges for pipes* (`DN100` suction / `DN65` discharge).
- **DIN 24960 / EN 12756** — *Mechanical seals — Principal dimensions, designation and material codes*.
- **ISO 281** — *Rolling bearings — Dynamic load ratings and rating life* ($L_{10h}$ life calculation for `ISO 6204-2Z`).
- **ISO 1940-1** — *Mechanical vibration — Balance quality requirements for rotors* (`G6.3` impeller balancing grade).
- **DIN 6885 / UNI 6604** (parallel keys `6×6×32`), **ISO 4762** (socket head cap screws `M10×25`), **ISO 286** (`H7/f7` centering spigot & `H7` bearing bores), and **ISO 10303-21** (`STEP AP214`).

---

*Author: **Aiman Ouardi** · Timeline: `Dec 2026`*
