# Technical Specification & QA Report — 03_Girante

- **Document Type:** `Part (.SLDPRT)`
- **CAD Model Check:** **PASS**
- **Generation Date:** 2026-12-06 19:30:18
- **CAD Environment:** SolidWorks `34.3.2` (MMGS / SI units)

---

## 1. PDM / BOM Metadata

| Property | Value |
| :--- | :--- |
| **Part Code** | PMP-003 |
| **Description** | Shrouded impeller Ø253 (hub + back shroud + front shroud) |
| **Material** | CuSn6 (SW: 2.1020 (CuSn6)) |
| **Mass_kg** | 7.3542 |
| **Treatment** | Profile turning + ISO 1940 G6.3 dynamic balancing |
| **Author** | Aiman Ouardi |
| **Revision** | Rev.01 |

## 2. Design Notes & Design Intent

Shrouded impeller with 2 coaxial bodies (back shroud + Ø26.0 hub with Ø18.0 H7 bore, front shroud Ø98.0→Ø253.0 with Ø108.0 wear ring). Exact 16-station meridional channel θ=0°..90° (r_msl=63.54 mm, l_msl=131.77 mm, b2=9.2 mm). Reference planes 00_Piano_Pala_045 and 00_Piano_Pala_135 prepared for mating the 8 blades.

## Global Variables & Parametric Equations

| # | Type | Expression | Evaluated Value |
| :---: | :--- | :--- | ---: |
| 0 | Global Variable | `"D2_Girante" = 253.0mm` | 253.0000 |
| 1 | Global Variable | `"B2_Uscita" = 9.2mm` | 9.2000 |
| 2 | Global Variable | `"D0_Aspirazione" = 98.0mm` | 98.0000 |
| 3 | Global Variable | `"D_Albero" = 18.0mm` | 18.0000 |
| 4 | Global Variable | `"D_Mozzo" = 26.0mm` | 26.0000 |
| 5 | Global Variable | `"R_MSL" = 63.54mm` | 63.5400 |
| 6 | Global Variable | `"Spessore_Controdisco" = 5.0mm` | 5.0000 |

## Physical Properties, Center of Mass & Inertia (SI / MMGS)

| Quantity | Value | Unit |
| :--- | ---: | :--- |
| **Total Mass** | `7.3542` | kg |
| **Volume** | `835.709` | cm³ (`835708.8` mm³) |
| **Surface Area** | `2365.11` | cm² |
| **Center of Mass (X, Y, Z)** | `(0.005, -0.011, 57.263)` | mm |
| **Principal Moments (Ix, Iy, Iz)** | `(2.449477e-02, 2.449558e-02, 4.417341e-02)` | kg·m² |
| **Principal Moments (Ix, Iy, Iz)** | `(24494.77, 24495.58, 44173.41)` | kg·mm² |

### Inertia Tensor about Center of Mass [kg·m²]

| | X | Y | Z |
| :---: | ---: | ---: | ---: |
| **X** | `2.449477e-02` | `3.966102e-10` | `-3.524980e-07` |
| **Y** | `3.966102e-10` | `2.449558e-02` | `-2.115195e-07` |
| **Z** | `-3.524980e-07` | `-2.115195e-07` | `4.417341e-02` |

## CAD Model Verification — Rebuild & Sketches

- **Full Model Rebuild:** `OK`
- **Feature Errors:** `0`
- **Feature Warnings:** `0`
- **Fully Defined Sketches:** `3 / 3`
- **Default/Generic Feature Names:** `0`

### Sketch Constraint Status

| Sketch | Status | Result |
| :--- | :--- | :---: |
| `01_Mozzo_DiscoPosteriore_Schizzo` | Fully Defined | OK |
| `02_Controdisco_Anteriore_Schizzo` | Fully Defined | OK |
| `06_Cava_Linguetta_Mozzo_Schizzo` | Fully Defined | OK |

### FeatureManager Tree

| # | Feature Name | SolidWorks Type |
| :---: | :--- | :--- |
| 01 | `Annotazioni1` | `InkMarkupFolder` |
| 02 | `00_Asse_Z` | `RefAxis` |
| 03 | `01_Mozzo_DiscoPosteriore_Schizzo` | `ProfileFeature` |
| 04 | `01_Mozzo_DiscoPosteriore_Rivoluzione` | `Revolution` |
| 05 | `02_Controdisco_Anteriore_Schizzo` | `ProfileFeature` |
| 06 | `02_Controdisco_Anteriore_Rivoluzione` | `Revolution` |
| 07 | `03_Smusso_Naso_Mozzo_1x45` | `Chamfer` |
| 08 | `04_Smusso_Scarico_ForoMozzo_1p2x45` | `Chamfer` |
| 09 | `05_Smusso_Rasamento_1x45` | `Chamfer` |
| 10 | `06_Cava_Linguetta_Mozzo_Schizzo` | `ProfileFeature` |
| 11 | `06_Cava_Linguetta_Mozzo_Taglio` | `ICE` |

## Exported Deliverables

| Format | File | Size | Verification |
| :--- | :--- | ---: | :--- |
| Native SolidWorks | `03_Girante.SLDPRT` | 228.0 KB | Saved |
| Neutral STEP AP214 | `03_Girante.STEP` | 157.2 KB | ISO-10303-21 AP214 OK |
| QA Spec Report | `03_Girante_SpecReport.md` | generated | OK |
