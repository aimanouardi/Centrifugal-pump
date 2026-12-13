# Technical Specification & QA Report — 10_Linguetta_DIN6885

- **Document Type:** `Part (.SLDPRT)`
- **CAD Model Check:** **PASS**
- **Generation Date:** 2026-12-09 20:04:22
- **CAD Environment:** SolidWorks `34.3.2` (MMGS / SI units)

---

## 1. PDM / BOM Metadata

| Property | Value |
| :--- | :--- |
| **Part Code** | PMP-010 |
| **Description** | Parallel key UNI 6604 / DIN 6885 A 6x6x32 |
| **Material** | C45 (SW: 1.0503 (C45)) |
| **Mass_kg** | 0.0085 |
| **Treatment** | Ground C45 steel |
| **Author** | Aiman Ouardi |
| **Revision** | Rev.02 (Back Pull-Out) |

## 2. Design Notes & Design Intent

Standardized DIN 6885 6×6×32 mm parallel key for torque transmission (impeller + drive end).

## Physical Properties, Center of Mass & Inertia (SI / MMGS)

| Quantity | Value | Unit |
| :--- | ---: | :--- |
| **Total Mass** | `0.0085` | kg |
| **Volume** | `1.095` | cm³ (`1095.0` mm³) |
| **Surface Area** | `8.17` | cm² |
| **Center of Mass (X, Y, Z)** | `(0.000, 8.500, 16.000)` | mm |
| **Principal Moments (Ix, Iy, Iz)** | `(4.872107e-08, 7.528028e-07, 7.536355e-07)` | kg·m² |
| **Principal Moments (Ix, Iy, Iz)** | `(0.05, 0.75, 0.75)` | kg·mm² |

### Inertia Tensor about Center of Mass [kg·m²]

| | X | Y | Z |
| :---: | ---: | ---: | ---: |
| **X** | `7.528028e-07` | `-1.247388e-24` | `-2.030232e-23` |
| **Y** | `-1.247388e-24` | `7.536355e-07` | `1.006513e-23` |
| **Z** | `-2.030232e-23` | `1.006513e-23` | `4.872107e-08` |

## CAD Model Verification — Rebuild & Sketches

- **Full Model Rebuild:** `OK`
- **Feature Errors:** `0`
- **Feature Warnings:** `0`
- **Fully Defined Sketches:** `1 / 1`
- **Default/Generic Feature Names:** `0`

### Sketch Constraint Status

| Sketch | Status | Result |
| :--- | :--- | :---: |
| `01_Linguetta_Sezione_Schizzo` | Fully Defined | OK |

### FeatureManager Tree

| # | Feature Name | SolidWorks Type |
| :---: | :--- | :--- |
| 01 | `Annotazioni1` | `InkMarkupFolder` |
| 02 | `01_Linguetta_Sezione_Schizzo` | `ProfileFeature` |
| 03 | `01_Linguetta_Corpo_Estrusione` | `Extrusion` |

## Exported Deliverables

| Format | File | Size | Verification |
| :--- | :--- | ---: | :--- |
| Native SolidWorks | `10_Linguetta_DIN6885.SLDPRT` | 47.2 KB | Saved |
| Neutral STEP AP214 | `10_Linguetta_DIN6885.STEP` | 13.1 KB | ISO-10303-21 AP214 OK |
| QA Spec Report | `10_Linguetta_DIN6885_SpecReport.md` | generated | OK |
