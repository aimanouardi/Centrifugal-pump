# Technical Specification & QA Report — 06_Supporto_Cuscinetti

- **Document Type:** `Part (.SLDPRT)`
- **CAD Model Check:** **PASS**
- **Generation Date:** 2026-12-08 20:42:45
- **CAD Environment:** SolidWorks `34.3.2` (MMGS / SI units)

---

## 1. PDM / BOM Metadata

| Property | Value |
| :--- | :--- |
| **Part Code** | PMP-006 |
| **Description** | Bearing housing / lantern frame with 2x ISO 6204 seats and rear foot |
| **Material** | EN-GJL-250 (SW: 0.6025 (EN-GJL-250)) |
| **Mass_kg** | 4.4847 |
| **Treatment** | EN-GJL-250 casting + CNC boring Ø47 H7 bearing seats |
| **Author** | Aiman Ouardi |
| **Revision** | Rev.02 (Back Pull-Out) |

## 2. Design Notes & Design Intent

Back Pull-Out bearing housing with twin Ø47 H7 seats for ISO 6204-2Z bearings (36 mm span) and rear support foot coplanar with base mounting plane Y=-200 mm.

## Global Variables & Parametric Equations

| # | Type | Expression | Evaluated Value |
| :---: | :--- | :--- | ---: |
| 0 | Global Variable | `"D_Sede_Cuscinetti" = 47.0mm` | 47.0000 |
| 1 | Global Variable | `"D_Corpo_Supporto" = 68.0mm` | 68.0000 |
| 2 | Global Variable | `"Y_Piedino" = 200.0mm` | 200.0000 |

## Physical Properties, Center of Mass & Inertia (SI / MMGS)

| Quantity | Value | Unit |
| :--- | ---: | :--- |
| **Total Mass** | `4.4847` | kg |
| **Volume** | `618.581` | cm³ (`618580.9` mm³) |
| **Surface Area** | `997.47` | cm² |
| **Center of Mass (X, Y, Z)** | `(-0.000, -76.497, 146.430)` | mm |
| **Principal Moments (Ix, Iy, Iz)** | `(4.213480e-03, 2.850367e-02, 2.994146e-02)` | kg·m² |
| **Principal Moments (Ix, Iy, Iz)** | `(4213.48, 28503.67, 29941.46)` | kg·mm² |

### Inertia Tensor about Center of Mass [kg·m²]

| | X | Y | Z |
| :---: | ---: | ---: | ---: |
| **X** | `2.850367e-02` | `-3.684378e-19` | `-1.732495e-19` |
| **Y** | `-3.684378e-19` | `4.553935e-03` | `-2.939951e-03` |
| **Z** | `-1.732495e-19` | `-2.939951e-03` | `2.960101e-02` |

## CAD Model Verification — Rebuild & Sketches

- **Full Model Rebuild:** `OK`
- **Feature Errors:** `0`
- **Feature Warnings:** `0`
- **Fully Defined Sketches:** `4 / 4`
- **Default/Generic Feature Names:** `0`

### Sketch Constraint Status

| Sketch | Status | Result |
| :--- | :--- | :---: |
| `01_Supporto_Corpo_Schizzo` | Fully Defined | OK |
| `02_Piedino_Post_Base_Schizzo` | Fully Defined | OK |
| `03_Piedino_Post_Colonna_Schizzo` | Fully Defined | OK |
| `04_Fori_Piedino_Post_Schizzo` | Fully Defined | OK |

### FeatureManager Tree

| # | Feature Name | SolidWorks Type |
| :---: | :--- | :--- |
| 01 | `Annotazioni1` | `InkMarkupFolder` |
| 02 | `01_Supporto_Corpo_Schizzo` | `ProfileFeature` |
| 03 | `01_Supporto_Corpo_Rivoluzione` | `Revolution` |
| 04 | `02_Piedino_Post_Base_Schizzo` | `ProfileFeature` |
| 05 | `02_Piedino_Post_Base_Estrusione` | `ICE` |
| 06 | `03_Piedino_Post_Colonna_Schizzo` | `ProfileFeature` |
| 07 | `03_Piedino_Post_Colonna_Estrusione` | `ICE` |
| 08 | `04_Fori_Piedino_Post_Schizzo` | `ProfileFeature` |
| 09 | `04_Fori_Piedino_Post_M12` | `ICE` |

## Exported Deliverables

| Format | File | Size | Verification |
| :--- | :--- | ---: | :--- |
| Native SolidWorks | `06_Supporto_Cuscinetti.SLDPRT` | 108.8 KB | Saved |
| Neutral STEP AP214 | `06_Supporto_Cuscinetti.STEP` | 82.9 KB | ISO-10303-21 AP214 OK |
| QA Spec Report | `06_Supporto_Cuscinetti_SpecReport.md` | generated | OK |
