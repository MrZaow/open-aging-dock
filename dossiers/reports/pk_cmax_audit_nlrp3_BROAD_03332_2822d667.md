<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03332 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Pexmetinib (ARRY-614) -> NLRP3 (`nlrp3_BROAD_03332`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Evaluated orally in `2` Phase 1 MDS trials (`NCT00916227`, `NCT01496495`; `n=45`, `PMID:25480830`) using neat powder-in-capsule (`PIC`) at `400, 600, 900, 1,200 mg QD` or `200–300 mg BID` (**`300 mg BID` not tolerated**; `1,200 mg QD` MDS RP2D), and in Phase 1b/2 (`NCT04074967` + nivolumab/ipilimumab) at `200–800 mg QD` (**RP2D = `200 mg QD`**, reducible to `200 mg QOD`). No US FDA label (OpenFDA `404`).
- **PK Parameters (%F, Cmax, fu) & BBB**:
  - PIC dosing suffered **high interpatient PK variability and excessive pill burden** (`PMID:25480830`, `PMID:26491375`). A relative bioavailability study (`PMID:26491375`) showed liquid-filled capsules (`LFC`) and oral suspension (`LOS`) increased fasted `AUClast` **`~4-fold`** and **`~2-fold`** over PIC (`<5%` food effect for LFC).
  - Crucially, **quantitative human `%F`, plasma `Cmax` (`ng/mL`/`nM`), human `fu`, and BBB/CSF concentrations are unpublished** in retrieved EuropePMC/PubMed/CT.gov records (`MW 556.64`, `ALogP 6.07`, `PSA 106.23 A^2`, `HBD 3`, `2` Ro5 violations, `QED 0.22` strongly disfavor CNS penetration and free fraction).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL3991932`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, `2` Ro5 violations (`MW > 500`, `ALogP > 5`), `QED 0.22`.
- **Targets vs. NLRP3**: Potent dual **`p38-alpha` (`MAPK14`, `IC50 = 4.0 nM`, `Kd = 42 nM`)** and **`Tie2` (`TEK`, `CHEMBL4128`)** inhibitor, plus **`MK2` (`Kd = 67 nM`)**, **`MYLK` (`81 nM`)**, **`p38-beta` (`192 nM`)**, **`JNK3` (`195 nM`)**, **`ABL1/2` (`211–351 nM`)**, **`DDR1` (`363 nM`)**, and **`RIPK3`** (`PMID:38061556`). Zero `NLRP3` bioactivity (`31` potent ChEMBL records); docking `-10.291 kcal/mol` (`STABLE_BINDER`, `2.103 A`).
- **Safety**: Monotherapy (`PMID:25480830`) caused Grade 1–2 rash, diarrhea, dry skin, fatigue, anorexia (`300 mg BID` intolerable). In `NCT04074967` (`+ ICI`), DLTs included anaphylaxis (`800 mg`, `1/4`) and ALT elevation (`200 mg`, `1/11`), alongside high-grade anemia, colitis, and cardiac AEs (confounded by ICI).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `3` completed trials (`NCT00916227`, `NCT01496495`, `NCT04074967`); zero aging or `NLRP3` trials.
- **Conclusion**: Absence of published human `Cmax`, `%F`, `fu`, or BBB exposure—combined with `2` Ro5 violations (`ALogP 6.07`, `PSA 106.23`), erratic PIC absorption, `300 mg BID` intolerance, and `4 nM` p38-alpha / multi-kinase saturation—places pexmetinib in `PK_LOW_EXPOSURE`.