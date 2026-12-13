# Technical Specification & QA Report — Pompa_Centrifuga

- **Document Type:** `Assembly (.SLDASM)`
- **CAD Model Check:** **PASS**
- **Generation Date:** 2026-12-10 20:30:40
- **CAD Environment:** SolidWorks `34.3.2` (MMGS / SI units)

---

## 1. PDM / BOM Metadata

| Property | Value |
| :--- | :--- |
| **Part Code** | ASM-PMP-001 |
| **Description** | Back Pull-Out centrifugal pump EN 733 Q=0.013 m³/s H=20 m n=1455 rpm (z=8) |
| **Material** | Multi-Material (EN-GJL-250 / CuSn6 / AISI 316 / 100Cr6 / C45) |
| **Mass_kg** | 48.1055 |
| **Treatment** | As per individual components |
| **Author** | Aiman Ouardi |
| **Revision** | Rev.02 (Back Pull-Out) |

## 2. Design Notes & Design Intent

Complete industrial Back Pull-Out centrifugal pump assembly (EN 733 / ISO 2858) generated from the universal parametric calculator (Q=0.013 m³/s, H=20.0 m, s=3.0%, f=50.0 Hz -> n=1455 rpm, P=3.86 kW, z=8). Comprises 11 unique parts + 1 impeller sub-assembly (26 total instances): rear-opening volute casing, rear cover, bearing housing with support foot, 2× ISO 6204-2Z ball bearings, DIN 24960 mechanical seal, AISI 316 stepped shaft, shrouded CuSn6 impeller sub-assembly (8 blades), hydrodynamic lock nut, 2× DIN 6885 parallel keys, and 8× ISO 4762 M10×25 socket head cap screws.

## Bill of Materials (BOM)

| Part Code | Component / Description | Qty | Material | Unit Mass (kg) | Treatment |
| :--- | :--- | :---: | :--- | ---: | :--- |
| `PMP-010` | Parallel key UNI 6604 / DIN 6885 A 6x6x32 | 2 | C45 (SW: 1.0503 (C45)) | 0.0085 | Ground C45 steel |
| `PMP-007` | Deep-groove ball bearing ISO 6204-2Z (Ø20xØ47x14 mm) | 2 | 42CrMo4 (SW: 1.7225 (42CrMo4)) | 0.1407 | Hardened 100Cr6 steel, 2Z shields greased for life |
| `PMP-011` | Socket head cap screw ISO 4762 M10x25 rear cover fastener | 8 | AISI 304 | 0.0290 | Stainless steel A2-70 (AISI 304) |
| `PMP-008` | Standardized mechanical seal DIN 24960 / EN 12756 for Ø24 shaft | 1 | AISI 316 (SW: AISI 316L) | 0.0986 | SiC / Carbon faces with AISI 316 body and FKM elastomers |
| `PMP-006` | Bearing housing / lantern frame with 2x ISO 6204 seats and rear foot | 1 | EN-GJL-250 (SW: 0.6025 (EN-GJL-250)) | 4.4847 | EN-GJL-250 casting + CNC boring Ø47 H7 bearing seats |
| `PMP-005` | Back Pull-Out rear casing cover with Ø36 seal chamber | 1 | EN-GJL-250 (SW: 0.6025 (EN-GJL-250)) | 12.5275 | EN-GJL-250 casting + CNC turning Ø259.6 spigot and seal chamber |
| `PMP-009` | Hydrodynamic M14 impeller nose lock nut | 1 | CuSn6 (SW: 2.1020 (CuSn6)) | 0.0358 | CNC-turned CuSn6 bronze with internal M14 thread |
| `PMP-001` | Back Pull-Out spiral volute casing with DN100/DN65 flanges, Ø260 opening, and foot | 1 | EN-GJL-250 (SW: 0.6025 (EN-GJL-250)) | 21.9436 | Sand casting + CNC machining of flanges, wear face, and rear cover spigot |
| `PMP-003` | Shrouded impeller Ø253 (hub + back shroud + front shroud) | 1 | CuSn6 (SW: 2.1020 (CuSn6)) | 7.3542 | Profile turning + ISO 1940 G6.3 dynamic balancing |
| `PMP-002` | Stepped centrifugal pump shaft Ø18 with DIN 6885 keyways | 1 | AISI 316 (SW: AISI 316L) | 0.5516 | Ground bearing and mechanical seal journals |
| `PMP-004` | Backward-curved impeller blade (t=3 mm, β1b=22.53°, β2b=28.11°) | 8 | CuSn6 (SW: 2.1020 (CuSn6)) | 0.0724 | Brazed to impeller + hydrodynamic edge finishing |

## Physical Properties, Center of Mass & Inertia (SI / MMGS)

| Quantity | Value | Unit |
| :--- | ---: | :--- |
| **Total Mass** | `48.1055` | kg |
| **Volume** | `6427.056` | cm³ (`6427055.6` mm³) |
| **Surface Area** | `12390.24` | cm² |
| **Center of Mass (X, Y, Z)** | `(-22.344, 0.344, 17.714)` | mm |
| **Principal Moments (Ix, Iy, Iz)** | `(3.873740e-01, 6.501445e-01, 7.948123e-01)` | kg·m² |
| **Principal Moments (Ix, Iy, Iz)** | `(387374.05, 650144.47, 794812.32)` | kg·mm² |

### Inertia Tensor about Center of Mass [kg·m²]

| | X | Y | Z |
| :---: | ---: | ---: | ---: |
| **X** | `5.839079e-01` | `1.144009e-01` | `-3.665167e-03` |
| **Y** | `1.144009e-01` | `4.565337e-01` | `-3.009190e-02` |
| **Z** | `-3.665167e-03` | `-3.009190e-02` | `7.918893e-01` |

## CAD Model Verification — Rebuild & Sketches

- **Full Model Rebuild:** `OK`
- **Feature Errors:** `0`
- **Feature Warnings:** `0`
- **Fully Defined Sketches:** `0 / 0`
- **Default/Generic Feature Names:** `0`

### FeatureManager Tree

| # | Feature Name | SolidWorks Type |
| :---: | :--- | :--- |
| 01 | `Annotazioni1` | `InkMarkupFolder` |

## Assembly Interference Check

- **Result:** **PASS (0 interferences)**
- **Total Interference Volume:** `0.0000` mm³ (`0.000000` cm³)

## Exported Deliverables

| Format | File | Size | Verification |
| :--- | :--- | ---: | :--- |
| Native SolidWorks | `Pompa_Centrifuga.SLDASM` | 518.2 KB | Saved |
| Neutral STEP AP214 | `Pompa_Centrifuga.STEP` | 1652.7 KB | ISO-10303-21 AP214 OK |
| QA Spec Report | `Pompa_Centrifuga_SpecReport.md` | generated | OK |
