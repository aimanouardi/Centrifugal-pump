# Technical Specification & QA Report — 01_Voluta

- **Document Type:** `Part (.SLDPRT)`
- **CAD Model Check:** **PASS**
- **Generation Date:** 2026-12-07 20:25:33
- **CAD Environment:** SolidWorks `34.3.2` (MMGS / SI units)

---

## 1. PDM / BOM Metadata

| Property | Value |
| :--- | :--- |
| **Part Code** | PMP-001 |
| **Description** | Back Pull-Out spiral volute casing with DN100/DN65 flanges, Ø260 opening, and foot |
| **Material** | EN-GJL-250 (SW: 0.6025 (EN-GJL-250)) |
| **Mass_kg** | 21.9436 |
| **Treatment** | Sand casting + CNC machining of flanges, wear face, and rear cover spigot |
| **Author** | Aiman Ouardi |
| **Revision** | Rev.02 (Back Pull-Out) |

## 2. Design Notes & Design Intent

Back Pull-Out spiral volute casing (EN 733): d3=278.0 mm, b3=13.8 mm, cutwater θ3=32.08°, circular cross-sections up to Ø46.23 mm throat. DN100 PN16 suction flange, tangential DN65 PN16 discharge flange, Ø260 mm rear opening with Ø304 flange (8× M10 on PCD 282) for rotor assembly extraction.

## Global Variables & Parametric Equations

| # | Type | Expression | Evaluated Value |
| :---: | :--- | :--- | ---: |
| 0 | Global Variable | `"D0_Aspirazione" = 98.0mm` | 98.0000 |
| 1 | Global Variable | `"D3_Voluta" = 278.0mm` | 278.0000 |
| 2 | Global Variable | `"B3_Voluta" = 13.8mm` | 13.8000 |
| 3 | Global Variable | `"B360_Gola" = 46.23mm` | 46.2300 |
| 4 | Global Variable | `"Spessore_Parete" = 7.0mm` | 7.0000 |
| 5 | Global Variable | `"Z_Exit" = 63.54mm` | 63.5400 |
| 6 | Global Variable | `"D_Flangia_Asp" = 220.0mm` | 220.0000 |
| 7 | Global Variable | `"D_Flangia_Mand" = 185.0mm` | 185.0000 |
| 8 | Global Variable | `"D_Mandata_DN65" = 65.0mm` | 65.0000 |
| 9 | Dimension Equation | `"D1@06_Flangia_Aspirazione_Schizzo" = "D_Flangia_Asp"` | 220.0000 |
| 10 | Dimension Equation | `"D1@07_Flangia_Mandata_Schizzo" = "D_Flangia_Mand"` | 185.0000 |
| 11 | Dimension Equation | `"D1@13_Diffusore_Int_Uscita_Schizzo" = "D_Mandata_DN65"` | 65.0000 |

## Physical Properties, Center of Mass & Inertia (SI / MMGS)

| Quantity | Value | Unit |
| :--- | ---: | :--- |
| **Total Mass** | `21.9436` | kg |
| **Volume** | `3026.708` | cm³ (`3026707.7` mm³) |
| **Surface Area** | `6178.86` | cm² |
| **Center of Mass (X, Y, Z)** | `(33.656, 8.717, 38.033)` | mm |
| **Principal Moments (Ix, Iy, Iz)** | `(2.126524e-01, 4.412685e-01, 5.478470e-01)` | kg·m² |
| **Principal Moments (Ix, Iy, Iz)** | `(212652.35, 441268.51, 547847.03)` | kg·mm² |

### Inertia Tensor about Center of Mass [kg·m²]

| | X | Y | Z |
| :---: | ---: | ---: | ---: |
| **X** | `3.727913e-01` | `1.056322e-01` | `1.864015e-02` |
| **Y** | `1.056322e-01` | `2.832819e-01` | `5.447594e-03` |
| **Z** | `1.864015e-02` | `5.447594e-03` | `5.456947e-01` |

## CAD Model Verification — Rebuild & Sketches

- **Full Model Rebuild:** `OK`
- **Feature Errors:** `0`
- **Feature Warnings:** `0`
- **Fully Defined Sketches:** `34 / 34`
- **Default/Generic Feature Names:** `0`

### Sketch Constraint Status

| Sketch | Status | Result |
| :--- | :--- | :---: |
| `01_Cassa_Centrale_Schizzo` | Fully Defined | OK |
| `02_VolEst_S00_032deg_Schizzo` | Fully Defined | OK |
| `02_VolEst_S01_045deg_Schizzo` | Fully Defined | OK |
| `02_VolEst_S02_090deg_Schizzo` | Fully Defined | OK |
| `02_VolEst_S03_135deg_Schizzo` | Fully Defined | OK |
| `02_VolEst_S04_180deg_Schizzo` | Fully Defined | OK |
| `02_VolEst_S05_225deg_Schizzo` | Fully Defined | OK |
| `02_VolEst_S06_270deg_Schizzo` | Fully Defined | OK |
| `02_VolEst_S07_315deg_Schizzo` | Fully Defined | OK |
| `02_VolEst_S08_360deg_Schizzo` | Fully Defined | OK |
| `02_VolEst_CL_Schizzo` | Fully Defined | OK |
| `05_Diffusore_Est_Base_Schizzo` | Fully Defined | OK |
| `05_Diffusore_Est_Uscita_Schizzo` | Fully Defined | OK |
| `06_Flangia_Aspirazione_Schizzo` | Fully Defined | OK |
| `07_Flangia_Mandata_Schizzo` | Fully Defined | OK |
| `08_Piedino_Base_Schizzo` | Fully Defined | OK |
| `08b_Piedino_Colonna_Schizzo` | Fully Defined | OK |
| `09_Camera_Girante_Schizzo` | Fully Defined | OK |
| `10_VolInt_S00_032deg_Schizzo` | Fully Defined | OK |
| `10_VolInt_S01_045deg_Schizzo` | Fully Defined | OK |
| `10_VolInt_S02_090deg_Schizzo` | Fully Defined | OK |
| `10_VolInt_S03_135deg_Schizzo` | Fully Defined | OK |
| `10_VolInt_S04_180deg_Schizzo` | Fully Defined | OK |
| `10_VolInt_S05_225deg_Schizzo` | Fully Defined | OK |
| `10_VolInt_S06_270deg_Schizzo` | Fully Defined | OK |
| `10_VolInt_S07_315deg_Schizzo` | Fully Defined | OK |
| `10_VolInt_S08_360deg_Schizzo` | Fully Defined | OK |
| `10_VolInt_CL_Schizzo` | Fully Defined | OK |
| `13_Diffusore_Int_Gola_Schizzo` | Fully Defined | OK |
| `13_Diffusore_Int_Uscita_Schizzo` | Fully Defined | OK |
| `14_Fori_Flangia_Aspirazione_Schizzo` | Fully Defined | OK |
| `15_Fori_Flangia_Mandata_Schizzo` | Fully Defined | OK |
| `16_Fori_Piedino_Schizzo` | Fully Defined | OK |
| `17_Fori_Flangia_Post_M10_Schizzo` | Fully Defined | OK |

### FeatureManager Tree

| # | Feature Name | SolidWorks Type |
| :---: | :--- | :--- |
| 01 | `Annotazioni1` | `InkMarkupFolder` |
| 02 | `00_Asse_Z` | `RefAxis` |
| 03 | `01_Cassa_Centrale_Schizzo` | `ProfileFeature` |
| 04 | `01_Cassa_Centrale_Rivoluzione` | `Revolution` |
| 05 | `02_VolEst_S00_032deg_Schizzo` | `ProfileFeature` |
| 06 | `02_VolEst_S01_045deg_Schizzo` | `ProfileFeature` |
| 07 | `02_VolEst_S02_090deg_Schizzo` | `ProfileFeature` |
| 08 | `02_VolEst_S03_135deg_Schizzo` | `ProfileFeature` |
| 09 | `02_VolEst_S04_180deg_Schizzo` | `ProfileFeature` |
| 10 | `02_VolEst_S05_225deg_Schizzo` | `ProfileFeature` |
| 11 | `02_VolEst_S06_270deg_Schizzo` | `ProfileFeature` |
| 12 | `02_VolEst_S07_315deg_Schizzo` | `ProfileFeature` |
| 13 | `02_VolEst_S08_360deg_Schizzo` | `ProfileFeature` |
| 14 | `02_VolEst_CL_Schizzo` | `ProfileFeature` |
| 15 | `02_Chiocciola_Est_Loft` | `Blend` |
| 16 | `05_Diffusore_Est_Base_Schizzo` | `ProfileFeature` |
| 17 | `05_Diffusore_Est_Uscita_Schizzo` | `ProfileFeature` |
| 18 | `05_Diffusore_Mandata_Est_Loft` | `Blend` |
| 19 | `06_Flangia_Aspirazione_Schizzo` | `ProfileFeature` |
| 20 | `06_Flangia_Aspirazione_Estrusione` | `ICE` |
| 21 | `07_Flangia_Mandata_Schizzo` | `ProfileFeature` |
| 22 | `07_Flangia_Mandata_Estrusione` | `ICE` |
| 23 | `08_Piedino_Base_Schizzo` | `ProfileFeature` |
| 24 | `08_Piedino_Base_Estrusione` | `ICE` |
| 25 | `08b_Piedino_Colonna_Schizzo` | `ProfileFeature` |
| 26 | `08b_Piedino_Colonna_Estrusione` | `ICE` |
| 27 | `09_Camera_Girante_Schizzo` | `ProfileFeature` |
| 28 | `09_Camera_Girante_TaglioRiv` | `RevCut` |
| 29 | `10_VolInt_S00_032deg_Schizzo` | `ProfileFeature` |
| 30 | `10_VolInt_S01_045deg_Schizzo` | `ProfileFeature` |
| 31 | `10_VolInt_S02_090deg_Schizzo` | `ProfileFeature` |
| 32 | `10_VolInt_S03_135deg_Schizzo` | `ProfileFeature` |
| 33 | `10_VolInt_S04_180deg_Schizzo` | `ProfileFeature` |
| 34 | `10_VolInt_S05_225deg_Schizzo` | `ProfileFeature` |
| 35 | `10_VolInt_S06_270deg_Schizzo` | `ProfileFeature` |
| 36 | `10_VolInt_S07_315deg_Schizzo` | `ProfileFeature` |
| 37 | `10_VolInt_S08_360deg_Schizzo` | `ProfileFeature` |
| 38 | `10_VolInt_CL_Schizzo` | `ProfileFeature` |
| 39 | `10_Chiocciola_Int_TaglioLoft` | `BlendCut` |
| 40 | `13_Diffusore_Int_Gola_Schizzo` | `ProfileFeature` |
| 41 | `13_Diffusore_Int_Uscita_Schizzo` | `ProfileFeature` |
| 42 | `13_Diffusore_Mandata_Int_TaglioLoft` | `BlendCut` |
| 43 | `14_Fori_Flangia_Aspirazione_Schizzo` | `ProfileFeature` |
| 44 | `14_Fori_Flangia_Aspirazione_M16` | `ICE` |
| 45 | `15_Fori_Flangia_Mandata_Schizzo` | `ProfileFeature` |
| 46 | `15_Fori_Flangia_Mandata_M16` | `ICE` |
| 47 | `16_Fori_Piedino_Schizzo` | `ProfileFeature` |
| 48 | `16_Fori_Piedino_M12` | `ICE` |
| 49 | `17_Fori_Flangia_Post_M10_Schizzo` | `ProfileFeature` |
| 50 | `17_Fori_Flangia_Post_M10` | `ICE` |
| 51 | `18_Smussi_Imbocchi_2x45` | `Chamfer` |

## Exported Deliverables

| Format | File | Size | Verification |
| :--- | :--- | ---: | :--- |
| Native SolidWorks | `01_Voluta.SLDPRT` | 523.5 KB | Saved |
| Neutral STEP AP214 | `01_Voluta.STEP` | 1009.4 KB | ISO-10303-21 AP214 OK |
| QA Spec Report | `01_Voluta_SpecReport.md` | generated | OK |
