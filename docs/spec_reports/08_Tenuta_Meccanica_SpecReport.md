# Technical Specification & QA Report — 08_Tenuta_Meccanica

- **Document Type:** `Part (.SLDPRT)`
- **CAD Model Check:** **PASS**
- **Generation Date:** 2026-12-09 18:22:07
- **CAD Environment:** SolidWorks `34.3.2` (MMGS / SI units)

---

## 1. PDM / BOM Metadata

| Property | Value |
| :--- | :--- |
| **Part Code** | PMP-008 |
| **Description** | Standardized mechanical seal DIN 24960 / EN 12756 for Ø24 shaft |
| **Material** | AISI 316 (SW: AISI 316L) |
| **Mass_kg** | 0.0986 |
| **Treatment** | SiC / Carbon faces with AISI 316 body and FKM elastomers |
| **Author** | Aiman Ouardi |
| **Revision** | Rev.02 (Back Pull-Out) |

## 2. Design Notes & Design Intent

DIN 24960 mechanical seal cartridge for Ø24 mm shaft journal in Ø36 mm seal chamber.

## Physical Properties, Center of Mass & Inertia (SI / MMGS)

| Quantity | Value | Unit |
| :--- | ---: | :--- |
| **Total Mass** | `0.0986` | kg |
| **Volume** | `12.289` | cm³ (`12289.0` mm³) |
| **Surface Area** | `64.78` | cm² |
| **Center of Mass (X, Y, Z)** | `(-0.000, 0.000, 108.457)` | mm |
| **Principal Moments (Ix, Iy, Iz)** | `(1.742466e-05, 1.742466e-05, 2.156653e-05)` | kg·m² |
| **Principal Moments (Ix, Iy, Iz)** | `(17.42, 17.42, 21.57)` | kg·mm² |

### Inertia Tensor about Center of Mass [kg·m²]

| | X | Y | Z |
| :---: | ---: | ---: | ---: |
| **X** | `1.742466e-05` | `1.133189e-22` | `1.010661e-21` |
| **Y** | `1.133189e-22` | `1.742466e-05` | `2.104485e-21` |
| **Z** | `1.010661e-21` | `2.104485e-21` | `2.156653e-05` |

## CAD Model Verification — Rebuild & Sketches

- **Full Model Rebuild:** `OK`
- **Feature Errors:** `0`
- **Feature Warnings:** `0`
- **Fully Defined Sketches:** `1 / 1`
- **Default/Generic Feature Names:** `0`

### Sketch Constraint Status

| Sketch | Status | Result |
| :--- | :--- | :---: |
| `01_Tenuta_Meccanica_Schizzo` | Fully Defined | OK |

### FeatureManager Tree

| # | Feature Name | SolidWorks Type |
| :---: | :--- | :--- |
| 01 | `Annotazioni1` | `InkMarkupFolder` |
| 02 | `01_Tenuta_Meccanica_Schizzo` | `ProfileFeature` |
| 03 | `01_Tenuta_Meccanica_Rivoluzione` | `Revolution` |

## Exported Deliverables

| Format | File | Size | Verification |
| :--- | :--- | ---: | :--- |
| Native SolidWorks | `08_Tenuta_Meccanica.SLDPRT` | 82.4 KB | Saved |
| Neutral STEP AP214 | `08_Tenuta_Meccanica.STEP` | 20.1 KB | ISO-10303-21 AP214 OK |
| QA Spec Report | `08_Tenuta_Meccanica_SpecReport.md` | generated | OK |
