# Technical Specification & QA Report — 05_Coperchio_Posteriore

- **Document Type:** `Part (.SLDPRT)`
- **CAD Model Check:** **PASS**
- **Generation Date:** 2026-12-08 18:18:12
- **CAD Environment:** SolidWorks `34.3.2` (MMGS / SI units)

---

## 1. PDM / BOM Metadata

| Property | Value |
| :--- | :--- |
| **Part Code** | PMP-005 |
| **Description** | Back Pull-Out rear casing cover with Ø36 seal chamber |
| **Material** | EN-GJL-250 (SW: 0.6025 (EN-GJL-250)) |
| **Mass_kg** | 12.5275 |
| **Treatment** | EN-GJL-250 casting + CNC turning Ø259.6 spigot and seal chamber |
| **Author** | Aiman Ouardi |
| **Revision** | Rev.02 (Back Pull-Out) |

## 2. Design Notes & Design Intent

Removable Back Pull-Out rear casing cover (EN 733): Ø304 flange with 8× M10 holes on PCD 282, Ø259.6 centering spigot, and Ø36.0 mechanical seal chamber.

## Global Variables & Parametric Equations

| # | Type | Expression | Evaluated Value |
| :---: | :--- | :--- | ---: |
| 0 | Global Variable | `"D_Flangia_Cop" = 304.0mm` | 304.0000 |
| 1 | Global Variable | `"D_Centratura" = 259.6mm` | 259.6000 |
| 2 | Global Variable | `"D_Camera_Tenuta" = 36.0mm` | 36.0000 |
| 3 | Global Variable | `"PCD_Viti_M10" = 282.0mm` | 282.0000 |

## Physical Properties, Center of Mass & Inertia (SI / MMGS)

| Quantity | Value | Unit |
| :--- | ---: | :--- |
| **Total Mass** | `12.5275` | kg |
| **Volume** | `1727.938` | cm³ (`1727937.9` mm³) |
| **Surface Area** | `1776.21` | cm² |
| **Center of Mass (X, Y, Z)** | `(0.000, 0.000, 95.779)` | mm |
| **Principal Moments (Ix, Iy, Iz)** | `(6.273286e-02, 6.273286e-02, 1.235401e-01)` | kg·m² |
| **Principal Moments (Ix, Iy, Iz)** | `(62732.86, 62732.86, 123540.09)` | kg·mm² |

### Inertia Tensor about Center of Mass [kg·m²]

| | X | Y | Z |
| :---: | ---: | ---: | ---: |
| **X** | `6.273286e-02` | `-6.296912e-19` | `3.705045e-19` |
| **Y** | `-6.296912e-19` | `6.273286e-02` | `1.677081e-19` |
| **Z** | `3.705045e-19` | `1.677081e-19` | `1.235401e-01` |

## CAD Model Verification — Rebuild & Sketches

- **Full Model Rebuild:** `OK`
- **Feature Errors:** `0`
- **Feature Warnings:** `0`
- **Fully Defined Sketches:** `2 / 2`
- **Default/Generic Feature Names:** `0`

### Sketch Constraint Status

| Sketch | Status | Result |
| :--- | :--- | :---: |
| `01_Coperchio_Corpo_Schizzo` | Fully Defined | OK |
| `02_Fori_Flangia_M10_Schizzo` | Fully Defined | OK |

### FeatureManager Tree

| # | Feature Name | SolidWorks Type |
| :---: | :--- | :--- |
| 01 | `Annotazioni1` | `InkMarkupFolder` |
| 02 | `01_Coperchio_Corpo_Schizzo` | `ProfileFeature` |
| 03 | `01_Coperchio_Corpo_Rivoluzione` | `Revolution` |
| 04 | `02_Fori_Flangia_M10_Schizzo` | `ProfileFeature` |
| 05 | `02_Fori_Flangia_M10_Taglio` | `ICE` |
| 06 | `03_Smusso_Centratura_1p5x45` | `Chamfer` |

## Exported Deliverables

| Format | File | Size | Verification |
| :--- | :--- | ---: | :--- |
| Native SolidWorks | `05_Coperchio_Posteriore.SLDPRT` | 86.1 KB | Saved |
| Neutral STEP AP214 | `05_Coperchio_Posteriore.STEP` | 76.5 KB | ISO-10303-21 AP214 OK |
| QA Spec Report | `05_Coperchio_Posteriore_SpecReport.md` | generated | OK |
