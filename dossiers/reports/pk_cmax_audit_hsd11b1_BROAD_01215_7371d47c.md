<!-- task_key=pk_cmax_audit:hsd11b1_BROAD_01215 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Cortodoxone (11-Deoxycortisol) -> 11β-HSD1 (`hsd11b1_BROAD_01215`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Formulation Route, Endogenous/Topical PK, and CSF Exposure
- **Clinical Status & Route**: Cortodoxone (`11-deoxycortisol`) is **not an approved or investigational systemic oral drug** (`oral=False`, `parenteral=False` in ChEMBL; `OpenFDA` 404). Phase 3 trials in ClinicalTrials.gov (`NCT02608450`, `NCT02682264`) evaluate its ester prodrug **clascoterone** (`CB-03-01` 1% topical cream for acne/rosacea; PMID:42653799, PMID:42555080).
- **Systemic Exposure & Bioavailability**: Topical `CB-03-01` (`NCT03665194`, `N=56` across 3 PK studies, PMID:40552433) produces **low systemic exposure**, with clascoterone/metabolites excreted in urine at `≤1%` of the administered dose. Endogenous human plasma `11-deoxycortisol` is low (`<5 nmol/L` LOQ at baseline in UHPLC-MS/MS, PMID:20851063), surging to `≥197 nmol/L` (`68.3 ng/mL`) only under pharmacologic `CYP11B1` blockade in the overnight metyrapone test (PMID:42525124). Oral `%F`, exogenous `Cmax`, and human plasma protein binding `%` are absent.
- **BBB / CSF Penetration**: Endogenous `11-deoxycortisol` crosses into human CSF and is quantifiable by LC-MS/MS (PMID:41138917; mildly elevated in female AD CSF `FC = 1.01`, `p = 0.03`, PMID:42458616).

## 2. ChEMBL Properties, Potency, and Safety
- **ChEMBL (`CHEMBL253144`, `CORTODOXONE`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=False`, `MW 346.47`, `ALogP 2.81`, `PSA 74.60`, `0` Ro5 violations, `QED 0.81`.
- **Targets vs. 11β-HSD1**: High-affinity binding to **Corticosteroid-binding globulin (`Ki = 13.18 nM`)**, **CYP3A4 (`25.1 nM`)**, **SHBG (`Kd = 36.31 nM`)**, plus HTS screen hits (`RecQ BLM 2.8 nM`, `LMNA 5.0 nM`). Zero experimental `HSD11B1` inhibition in ChEMBL (`91` records) or EuropePMC (`PMID:42402373` tracks endogenous follicular fluid enrichment `FF/plasma > 10` as a `CYP11B1` precursor).
- **Safety**: Rapidly hydroxylated to cortisol by `CYP11B1` (PMID:9814482; pathological excess causes mineralocorticoid hypertension in `11β-OHD`, PMID:43169324); topical clascoterone shows minimal systemic AE risk (PMID:40552433).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `14` total trials (`NCT02608450`, `NCT03665194`), all topical dermatology or adrenal axis diagnostics.
- **Conclusion**: Absence of any systemic oral formulation, `≤1%` systemic absorption from topical clascoterone, baseline `<5 nM` endogenous levels, rapid `CYP11B1`/`CYP3A4` clearance, and zero `HSD11B1` potency enforce `PK_LOW_EXPOSURE`.