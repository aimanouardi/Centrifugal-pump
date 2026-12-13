# Technical Specification & QA Report — 07_Cuscinetto_6204

- **Document Type:** `Part (.SLDPRT)`
- **CAD Model Check:** **PASS**
- **Generation Date:** 2026-12-09 17:35:19
- **CAD Environment:** SolidWorks `34.3.2` (MMGS / SI units)

---

## 1. PDM / BOM Metadata

| Property | Value |
| :--- | :--- |
| **Part Code** | PMP-007 |
| **Description** | Deep-groove ball bearing ISO 6204-2Z (Ø20xØ47x14 mm) |
| **Material** | 42CrMo4 (SW: 1.7225 (42CrMo4)) |
| **Mass_kg** | 0.1407 |
| **Treatment** | Hardened 100Cr6 steel, 2Z shields greased for life |
| **Author** | Aiman Ouardi |
| **Revision** | Rev.02 (Back Pull-Out) |

## 2. Design Notes & Design Intent

Standardized ISO 6204-2Z deep-groove ball bearing (C=13.5 kN, C0=6.55 kN), instanced ×2.

## Global Variables & Parametric Equations

| # | Type | Expression | Evaluated Value |
| :---: | :--- | :--- | ---: |
| 0 | Global Variable | `"ID_Cuscinetto" = 20.0mm` | 20.0000 |
| 1 | Global Variable | `"OD_Cuscinetto" = 47.0mm` | 47.0000 |
| 2 | Global Variable | `"B_Cuscinetto" = 14.0mm` | 14.0000 |

## Physical Properties, Center of Mass & Inertia (SI / MMGS)

| Quantity | Value | Unit |
| :--- | ---: | :--- |
| **Total Mass** | `0.1407` | kg |
| **Volume** | `18.037` | cm³ (`18036.6` mm³) |
| **Surface Area** | `62.01` | cm² |
| **Center of Mass (X, Y, Z)** | `(0.000, 0.000, 7.000)` | mm |
| **Principal Moments (Ix, Iy, Iz)** | `(2.513498e-05, 2.513498e-05, 4.633675e-05)` | kg·m² |
| **Principal Moments (Ix, Iy, Iz)** | `(25.13, 25.13, 46.34)` | kg·mm² |

### Inertia Tensor about Center of Mass [kg·m²]

| | X | Y | Z |
| :---: | ---: | ---: | ---: |
| **X** | `2.513498e-05` | `1.247044e-21` | `2.417448e-22` |
| **Y** | `1.247044e-21` | `2.513498e-05` | `-4.500921e-22` |
| **Z** | `2.417448e-22` | `-4.500921e-22` | `4.633675e-05` |

## CAD Model Verification — Rebuild & Sketches

- **Full Model Rebuild:** `OK`
- **Feature Errors:** `0`
- **Feature Warnings:** `0`
- **Fully Defined Sketches:** `1 / 1`
- **Default/Generic Feature Names:** `0`

### Sketch Constraint Status

| Sketch | Status | Result |
| :--- | :--- | :---: |
| `01_Cuscinetto_6204_Schizzo` | Fully Defined | OK |

### FeatureManager Tree

| # | Feature Name | SolidWorks Type |
| :---: | :--- | :--- |
| 01 | `Annotazioni1` | `InkMarkupFolder` |
| 02 | `01_Cuscinetto_6204_Schizzo` | `ProfileFeature` |
| 03 | `01_Cuscinetto_6204_Rivoluzione` | `Revolution` |
| 04 | `02_Smussi_Foro_ISO6204_1x45` | `Chamfer` |

## Exported Deliverables

| Format | File | Size | Verification |
| :--- | :--- | ---: | :--- |
| Native SolidWorks | `07_Cuscinetto_6204.SLDPRT` | 104.7 KB | Saved |
| Neutral STEP AP214 | `07_Cuscinetto_6204.STEP` | 44.2 KB | ISO-10303-21 AP214 OK |
| QA Spec Report | `07_Cuscinetto_6204_SpecReport.md` | generated | OK |
