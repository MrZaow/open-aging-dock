<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04396 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Tivantinib -> NLRP3 (`nlrp3_BROAD_04396`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Regulatory & Clinical Regimen**: Investigational oral small molecule (`ARQ 197`), **never FDA-approved** (`OpenFDA 404`). Dosed orally at **`120 mg`, `240 mg`, or `360 mg` BID** in adults (`NCT01755767`, PMID:34804015, PMID:29625879, PMID:34164713, PMID:28865153) and `240 mg/m2 BID` in children (PMID:28449393).
- **PK Gaps & Variability**: Quantitative adult `%F`, `Cmax`, `t1/2`, and plasma protein binding `%` were not retrieved in OpenFDA (`404`) or queried EuropePMC abstracts. Pediatric Phase 1 (`ADVL1111`, PMID:28449393) documented **`20-fold` interpatient variability in `Cmax` and `AUC_0-8h`**; in adults, `360 mg BID` reduced P-gp substrate digoxin `AUC` by `31%` and `Cmax` by `25%` without inhibiting CYP1A2/2C9/2C19/3A4 (PMID:28865153).
- **BBB / CNS**: `ALogP 3.59`, `PSA 66.89 Å²`; quantitative human CSF PK was absent, and `1` Grade `4` intracranial hemorrhage occurred among `15` pediatric CNS tumor patients at `240 mg/m2 BID` (PMID:28449393).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL2103882`)**: Phase `3`, `oral=false` (metadata gap; oral tablets/capsules dosed clinically), `black_box_warning=0`, `withdrawn_flag=false`, `MW 369.42`, `ALogP 3.59`, `PSA 66.89`, `0` Ro5 violations, `QED 0.53`.
- **Targets vs. NLRP3**: Annotated `c-MET` (`CHEMBL3717`) inhibitor (`Ki = 335 nM`, `IC50 = 360 nM`), yet ChEMBL shows **20-fold stronger affinity for mitochondrial `OPA1` (`Kd = 17.0 nM`, `pChEMBL = 7.77`)**, **`Heme oxygenase 2` (`Kd = 119 nM`)**, and **`eIF5B` (`Kd = 232 nM`)**, plus **direct tubulin/microtubule cytotoxicity** confirmed in patient skin biopsies (PMID:34164713, PMID:35117769). **Zero experimental `NLRP3` bioactivity** in ChEMBL (`306` records); docking `-10.972 kcal/mol` (`STABLE_BINDER`, RMSD `1.195 Å`).
- **Safety & Clinical Failure Blockers**: Failed both Phase 3 HCC trials (`METIV-HCC` `NCT01755767` `OS HR 0.97`, `p = 0.81` and `JET-HCC`, PMID:29625879, PMID:34804015), with **`56%` Grade >=3 TEAEs** (neutropenia, anemia, ascites, hepatic failure; `22%` 30-day mortality), Grade 3 hypertension (PMID:34164713), `20-fold` PK variability, and **high predicted ABCB11/BSEP cholestatic DILI risk** (PMID:43042125).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `46` total trials (`NCT01755767`, `NCT01656265`, `NCT01178411`), `1` matching aging term (`NCT01468922`); zero `NLRP3` trials.
- **Conclusion**: Cytotoxic tubulin/microtubule poison, `17 nM` mitochondrial `OPA1` binding, `56%` Grade >=3 AEs in failed Phase 3 trials, and BSEP DILI risk mandate `PK_SAFETY_BLOCK`.