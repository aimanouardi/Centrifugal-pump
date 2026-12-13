# Technical Specification & QA Report — 04_Pala

- **Document Type:** `Part (.SLDPRT)`
- **CAD Model Check:** **PASS**
- **Generation Date:** 2026-12-06 21:12:51
- **CAD Environment:** SolidWorks `34.3.2` (MMGS / SI units)

---

## 1. PDM / BOM Metadata

| Property | Value |
| :--- | :--- |
| **Part Code** | PMP-004 |
| **Description** | Backward-curved impeller blade (t=3 mm, β1b=22.53°, β2b=28.11°) |
| **Material** | CuSn6 (SW: 2.1020 (CuSn6)) |
| **Mass_kg** | 0.0724 |
| **Treatment** | Brazed to impeller + hydrodynamic edge finishing |
| **Author** | Aiman Ouardi |
| **Revision** | Rev.01 |

## 2. Design Notes & Design Intent

Backward-curved 2D cylindrical blade (CCW rotation), constant thickness t=3.0 mm, G¹ tangent double-arc profile (R_ext=96.17 mm, R_int=31.19 mm, 95.84° wrap angle from R1_msl=39.51 mm to R2=126.5 mm). Trimmed precisely to the meridional channel with 0.05 mm nominal brazing clearance and leading edge at θ1=30.0°. Instanced z=8 times in assembly.

## Global Variables & Parametric Equations

| # | Type | Expression | Evaluated Value |
| :---: | :--- | :--- | ---: |
| 0 | Global Variable | `"R2_Girante" = 126.5mm` | 126.5000 |
| 1 | Global Variable | `"R1_MSL" = 39.512745843536756mm` | 39.5127 |
| 2 | Global Variable | `"Spessore_Pala" = 3.0mm` | 3.0000 |
| 3 | Global Variable | `"R_Arco_Est" = 96.1687mm` | 96.1687 |
| 4 | Global Variable | `"R_Arco_Int" = 31.1924mm` | 31.1924 |
| 5 | Global Variable | `"Beta_1b_deg" = 22.53` | 22.5300 |
| 6 | Global Variable | `"Beta_2b_deg" = 28.11` | 28.1100 |
| 7 | Dimension Equation | `"D1@01_Profilo_Pala_2D_Schizzo" = "R2_Girante"` | 126.5000 |
| 8 | Dimension Equation | `"D3@01_Profilo_Pala_2D_Schizzo" = "R_Arco_Est" + "Spessore_Pala" / 2` | 97.6687 |
| 9 | Dimension Equation | `"D4@01_Profilo_Pala_2D_Schizzo" = "R_Arco_Est" - "Spessore_Pala" / 2` | 94.6687 |

## Physical Properties, Center of Mass & Inertia (SI / MMGS)

| Quantity | Value | Unit |
| :--- | ---: | :--- |
| **Total Mass** | `0.0724` | kg |
| **Volume** | `8.229` | cm³ (`8229.2` mm³) |
| **Surface Area** | `67.68` | cm² |
| **Center of Mass (X, Y, Z)** | `(44.759, 40.691, 52.513)` | mm |
| **Principal Moments (Ix, Iy, Iz)** | `(1.033439e-05, 1.331794e-04, 1.382585e-04)` | kg·m² |
| **Principal Moments (Ix, Iy, Iz)** | `(10.33, 133.18, 138.26)` | kg·mm² |

### Inertia Tensor about Center of Mass [kg·m²]

| | X | Y | Z |
| :---: | ---: | ---: | ---: |
| **X** | `1.927478e-05` | `-1.907479e-05` | `2.639208e-05` |
| **Y** | `-1.907479e-05` | `1.306795e-04` | `-2.602844e-06` |
| **Z** | `2.639208e-05` | `-2.602844e-06` | `1.318181e-04` |

## CAD Model Verification — Rebuild & Sketches

- **Full Model Rebuild:** `OK`
- **Feature Errors:** `0`
- **Feature Warnings:** `0`
- **Fully Defined Sketches:** `3 / 3`
- **Default/Generic Feature Names:** `0`

### Sketch Constraint Status

| Sketch | Status | Result |
| :--- | :--- | :---: |
| `01_Profilo_Pala_2D_Schizzo` | Fully Defined | OK |
| `02_Rifilatura_Hub_LE_Schizzo` | Fully Defined | OK |
| `03_Rifilatura_Shroud_Schizzo` | Fully Defined | OK |

### FeatureManager Tree

| # | Feature Name | SolidWorks Type |
| :---: | :--- | :--- |
| 01 | `Annotazioni1` | `InkMarkupFolder` |
| 02 | `01_Profilo_Pala_2D_Schizzo` | `ProfileFeature` |
| 03 | `01_Profilo_Pala_2D_Estrusione` | `Extrusion` |
| 04 | `02_Rifilatura_Hub_LE_Schizzo` | `ProfileFeature` |
| 05 | `02_Rifilatura_Hub_LE_TaglioRiv` | `RevCut` |
| 06 | `03_Rifilatura_Shroud_Schizzo` | `ProfileFeature` |
| 07 | `03_Rifilatura_Shroud_TaglioRiv` | `RevCut` |

## Exported Deliverables

| Format | File | Size | Verification |
| :--- | :--- | ---: | :--- |
| Native SolidWorks | `04_Pala.SLDPRT` | 88.0 KB | Saved |
| Neutral STEP AP214 | `04_Pala.STEP` | 72.5 KB | ISO-10303-21 AP214 OK |
| QA Spec Report | `04_Pala_SpecReport.md` | generated | OK |
