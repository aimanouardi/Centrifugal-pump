# Technical Specification & QA Report — 02_Albero

- **Document Type:** `Part (.SLDPRT)`
- **CAD Model Check:** **PASS**
- **Generation Date:** 2026-12-06 17:45:24
- **CAD Environment:** SolidWorks `34.3.2` (MMGS / SI units)

---

## 1. PDM / BOM Metadata

| Property | Value |
| :--- | :--- |
| **Part Code** | PMP-002 |
| **Description** | Stepped centrifugal pump shaft Ø18 with DIN 6885 keyways |
| **Material** | AISI 316 (SW: AISI 316L) |
| **Mass_kg** | 0.5516 |
| **Treatment** | Ground bearing and mechanical seal journals |
| **Author** | Aiman Ouardi |
| **Revision** | Rev.02 (Back Pull-Out) |

## 2. Design Notes & Design Intent

Centrifugal pump drive shaft (T=25.33 N·m, P=3.86 kW @ 1455 rpm). Impeller journal Ø18.0 k6 (d_sh_min=16.26 mm), axial shoulder at Z=85.0 mm, Ø24.0 mechanical seal journal, Ø20.0 bearing journals, UNI 6604 / DIN 6885 6x6 mm keyways.

## Global Variables & Parametric Equations

| # | Type | Expression | Evaluated Value |
| :---: | :--- | :--- | ---: |
| 0 | Global Variable | `"D_Albero" = 18.0mm` | 18.0000 |
| 1 | Global Variable | `"D_Dado_Ant" = 14.0mm` | 14.0000 |
| 2 | Global Variable | `"D_Spallamento" = 24.0mm` | 24.0000 |
| 3 | Global Variable | `"D_Cuscinetto" = 20.0mm` | 20.0000 |
| 4 | Global Variable | `"Z_Spallamento" = 85.0mm` | 85.0000 |
| 5 | Global Variable | `"L_Totale_Albero" = 237.0mm` | 237.0000 |
| 6 | Global Variable | `"B_Linguetta" = 6.0mm` | 6.0000 |

## Physical Properties, Center of Mass & Inertia (SI / MMGS)

| Quantity | Value | Unit |
| :--- | ---: | :--- |
| **Total Mass** | `0.5516` | kg |
| **Volume** | `68.713` | cm³ (`68713.4` mm³) |
| **Surface Area** | `156.46` | cm² |
| **Center of Mass (X, Y, Z)** | `(0.000, -0.158, 109.929)` | mm |
| **Principal Moments (Ix, Iy, Iz)** | `(2.783344e-05, 2.136984e-03, 2.137602e-03)` | kg·m² |
| **Principal Moments (Ix, Iy, Iz)** | `(27.83, 2136.98, 2137.60)` | kg·mm² |

### Inertia Tensor about Center of Mass [kg·m²]

| | X | Y | Z |
| :---: | ---: | ---: | ---: |
| **X** | `2.136984e-03` | `-8.063249e-22` | `-4.490851e-21` |
| **Y** | `-8.063249e-22` | `2.137600e-03` | `-1.514817e-06` |
| **Z** | `-4.490851e-21` | `-1.514817e-06` | `2.783452e-05` |

## CAD Model Verification — Rebuild & Sketches

- **Full Model Rebuild:** `OK`
- **Feature Errors:** `0`
- **Feature Warnings:** `0`
- **Fully Defined Sketches:** `3 / 3`
- **Default/Generic Feature Names:** `0`

### Sketch Constraint Status

| Sketch | Status | Result |
| :--- | :--- | :---: |
| `01_Albero_Gradini_Schizzo` | Fully Defined | OK |
| `02_Cava_Linguetta_Girante_Schizzo` | Fully Defined | OK |
| `03_Cava_Linguetta_Motore_Schizzo` | Fully Defined | OK |

### FeatureManager Tree

| # | Feature Name | SolidWorks Type |
| :---: | :--- | :--- |
| 01 | `Annotazioni1` | `InkMarkupFolder` |
| 02 | `01_Albero_Gradini_Schizzo` | `ProfileFeature` |
| 03 | `01_Albero_Gradini_Rivoluzione` | `Revolution` |
| 04 | `02_Cava_Linguetta_Girante_Schizzo` | `ProfileFeature` |
| 05 | `02_Cava_Linguetta_Girante_Taglio` | `ICE` |
| 06 | `03_Cava_Linguetta_Motore_Schizzo` | `ProfileFeature` |
| 07 | `03_Cava_Linguetta_Motore_Taglio` | `ICE` |
| 08 | `04_Smussi_Estremita_1p5x45` | `Chamfer` |
| 09 | `05_Raccordi_Spallamenti_R0p8` | `Fillet` |

## Exported Deliverables

| Format | File | Size | Verification |
| :--- | :--- | ---: | :--- |
| Native SolidWorks | `02_Albero.SLDPRT` | 122.3 KB | Saved |
| Neutral STEP AP214 | `02_Albero.STEP` | 66.2 KB | ISO-10303-21 AP214 OK |
| QA Spec Report | `02_Albero_SpecReport.md` | generated | OK |
