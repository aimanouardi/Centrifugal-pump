# Technical Specification & QA Report — 09_Ogiva_Bloccaggio

- **Document Type:** `Part (.SLDPRT)`
- **CAD Model Check:** **PASS**
- **Generation Date:** 2026-12-09 19:15:38
- **CAD Environment:** SolidWorks `34.3.2` (MMGS / SI units)

---

## 1. PDM / BOM Metadata

| Property | Value |
| :--- | :--- |
| **Part Code** | PMP-009 |
| **Description** | Hydrodynamic M14 impeller nose lock nut |
| **Material** | CuSn6 (SW: 2.1020 (CuSn6)) |
| **Mass_kg** | 0.0358 |
| **Treatment** | CNC-turned CuSn6 bronze with internal M14 thread |
| **Author** | Aiman Ouardi |
| **Revision** | Rev.02 (Back Pull-Out) |

## 2. Design Notes & Design Intent

Ø26 hydrodynamic impeller lock nut faired into the hub to minimize inlet hydraulic losses.

## Physical Properties, Center of Mass & Inertia (SI / MMGS)

| Quantity | Value | Unit |
| :--- | ---: | :--- |
| **Total Mass** | `0.0358` | kg |
| **Volume** | `4.067` | cm³ (`4067.4` mm³) |
| **Surface Area** | `24.46` | cm² |
| **Center of Mass (X, Y, Z)** | `(0.000, -0.000, -8.013)` | mm |
| **Principal Moments (Ix, Iy, Iz)** | `(2.386639e-06, 2.386639e-06, 2.682846e-06)` | kg·m² |
| **Principal Moments (Ix, Iy, Iz)** | `(2.39, 2.39, 2.68)` | kg·mm² |

### Inertia Tensor about Center of Mass [kg·m²]

| | X | Y | Z |
| :---: | ---: | ---: | ---: |
| **X** | `2.386639e-06` | `1.339371e-23` | `7.038703e-23` |
| **Y** | `1.339371e-23` | `2.386639e-06` | `3.976175e-23` |
| **Z** | `7.038703e-23` | `3.976175e-23` | `2.682846e-06` |

## CAD Model Verification — Rebuild & Sketches

- **Full Model Rebuild:** `OK`
- **Feature Errors:** `0`
- **Feature Warnings:** `0`
- **Fully Defined Sketches:** `1 / 1`
- **Default/Generic Feature Names:** `0`

### Sketch Constraint Status

| Sketch | Status | Result |
| :--- | :--- | :---: |
| `01_Ogiva_Bloccaggio_Schizzo` | Fully Defined | OK |

### FeatureManager Tree

| # | Feature Name | SolidWorks Type |
| :---: | :--- | :--- |
| 01 | `Annotazioni1` | `InkMarkupFolder` |
| 02 | `01_Ogiva_Bloccaggio_Schizzo` | `ProfileFeature` |
| 03 | `01_Ogiva_Bloccaggio_Rivoluzione` | `Revolution` |
| 04 | `02_Raccordo_Punta_R2` | `Fillet` |

## Exported Deliverables

| Format | File | Size | Verification |
| :--- | :--- | ---: | :--- |
| Native SolidWorks | `09_Ogiva_Bloccaggio.SLDPRT` | 79.3 KB | Saved |
| Neutral STEP AP214 | `09_Ogiva_Bloccaggio.STEP` | 18.8 KB | ISO-10303-21 AP214 OK |
| QA Spec Report | `09_Ogiva_Bloccaggio_SpecReport.md` | generated | OK |
