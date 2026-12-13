# Technical Specification & QA Report — 11_Vite_ISO4762_M10x25

- **Document Type:** `Part (.SLDPRT)`
- **CAD Model Check:** **PASS**
- **Generation Date:** 2026-12-09 20:51:14
- **CAD Environment:** SolidWorks `34.3.2` (MMGS / SI units)

---

## 1. PDM / BOM Metadata

| Property | Value |
| :--- | :--- |
| **Part Code** | PMP-011 |
| **Description** | Socket head cap screw ISO 4762 M10x25 rear cover fastener |
| **Material** | AISI 304 |
| **Mass_kg** | 0.0290 |
| **Treatment** | Stainless steel A2-70 (AISI 304) |
| **Author** | Aiman Ouardi |
| **Revision** | Rev.02 (Back Pull-Out) |

## 2. Design Notes & Design Intent

ISO 4762 M10×25 socket head cap screw, instanced ×8.

## Physical Properties, Center of Mass & Inertia (SI / MMGS)

| Quantity | Value | Unit |
| :--- | ---: | :--- |
| **Total Mass** | `0.0290` | kg |
| **Volume** | `3.619` | cm³ (`3619.2` mm³) |
| **Surface Area** | `18.13` | cm² |
| **Center of Mass (X, Y, Z)** | `(0.000, 0.000, -4.310)` | mm |
| **Principal Moments (Ix, Iy, Iz)** | `(6.761182e-07, 3.350071e-06, 3.350071e-06)` | kg·m² |
| **Principal Moments (Ix, Iy, Iz)** | `(0.68, 3.35, 3.35)` | kg·mm² |

### Inertia Tensor about Center of Mass [kg·m²]

| | X | Y | Z |
| :---: | ---: | ---: | ---: |
| **X** | `3.350071e-06` | `4.919630e-23` | `6.667267e-23` |
| **Y** | `4.919630e-23` | `3.350071e-06` | `7.064137e-23` |
| **Z** | `6.667267e-23` | `7.064137e-23` | `6.761182e-07` |

## CAD Model Verification — Rebuild & Sketches

- **Full Model Rebuild:** `OK`
- **Feature Errors:** `0`
- **Feature Warnings:** `0`
- **Fully Defined Sketches:** `2 / 2`
- **Default/Generic Feature Names:** `0`

### Sketch Constraint Status

| Sketch | Status | Result |
| :--- | :--- | :---: |
| `01_Vite_M10x25_Schizzo` | Fully Defined | OK |
| `02_Esagono_Incassato_Schizzo` | Fully Defined | OK |

### FeatureManager Tree

| # | Feature Name | SolidWorks Type |
| :---: | :--- | :--- |
| 01 | `Annotazioni1` | `InkMarkupFolder` |
| 02 | `01_Vite_M10x25_Schizzo` | `ProfileFeature` |
| 03 | `01_Vite_M10x25_Rivoluzione` | `Revolution` |
| 04 | `02_Esagono_Incassato_Schizzo` | `ProfileFeature` |
| 05 | `02_Esagono_Incassato_Taglio` | `ICE` |

## Exported Deliverables

| Format | File | Size | Verification |
| :--- | :--- | ---: | :--- |
| Native SolidWorks | `11_Vite_ISO4762_M10x25.SLDPRT` | 84.5 KB | Saved |
| Neutral STEP AP214 | `11_Vite_ISO4762_M10x25.STEP` | 29.0 KB | ISO-10303-21 AP214 OK |
| QA Spec Report | `11_Vite_ISO4762_M10x25_SpecReport.md` | generated | OK |
