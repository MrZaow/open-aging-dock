<!-- task_key=pk_cmax_audit:rock2_CHEMBL5095063 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Envonalkib (TQ-B3139) -> ROCK2 (`rock2_CHEMBL5095063`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `600 mg` orally twice daily (`1,200 mg/day` RP2D in Phase I `NCT03099330`, `PMID:35940055`, and Phase III `NCT04009317`, `PMID:37574511`, `PMID:42830869`; `OpenFDA` not found).
- **Bioavailability (%F) & Clearance**: In a healthy human `[14C]` mass-balance study (`600 mg` single oral dose, `PMID:38507062`), median radioactivity `Tmax = 4 h` and mean plasma `t1/2 = 65.2 h`; `93.93%` of radioactivity was recovered over `504 h` (`78.71%` feces, `15.23%` urine). Envonalkib underwent extensive metabolism (`15` metabolites; unchanged parent accounted for `20.37%` and O-dealkylated `M315` for `33.33%` of plasma radioactivity). Quantitative human `Cmax` (`ng/mL`), absolute `%F`, and `PPB%` (`fu`) were not printed in retrieved abstracts.
- **BBB Penetration**: Clinically brain-penetrant in *ALK*-positive NSCLC brain metastases, achieving **`70%` (`7/10`) intracranial ORR** in Phase I (`PMID:35940055`) and **`78.95%` IRC-assessed CNS-ORR** vs `23.81%` crizotinib in Phase III (`PMID:37574511`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL5095063`)**: Phase `2.0` (`3.0` in literature), `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 506.41`, `ALogP 5.12` (**`2` Ro5 violations**), `PSA 85.53 Å²`, `QED 0.45`, `halogenated ring [Dundee]` alert.
- **Primary Targets vs. ROCK2**: Low-nanomolar dual **ALK (`IC50 = 1.96 nM`, `pChEMBL = 8.71`, `CHEMBL4247`)** and **c-MET / HGFR (`IC50 = 12.7 nM`, `pChEMBL = 7.90`)** kinase inhibitor. Zero `ROCK2` or `hERG` records in ChEMBL (`5` total records).
- **Safety Blockers**: In Phase III (`NCT04009317`, `N=131` envonalkib, `PMID:37574511`), **Grade ≥3 treatment-related adverse events occurred in `55.73%`** of patients (vs `42.86%` crizotinib). In Phase I (`PMID:35940055`, `N=63`), `93.4%` experienced TRAEs—chiefly vomiting (`79.3%`), diarrhea (`76.1%`), and nausea (`68.2%`)—with DLTs at `600–800 mg BID`.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `5` trials (`NCT04009317`, `NCT04398940`, `NCT03099330`, `NCT04675060`, `NCT04056572`), `0` aging trials.
- **Conclusion**: High Grade ≥3 toxicity (`55.73%`), `1.96 nM` ALK / `12.7 nM` c-MET oncology kinase inhibition, `2` Ro5 violations, and unpublished `Cmax`/`%F`/`fu` require `PK_SAFETY_BLOCK`.