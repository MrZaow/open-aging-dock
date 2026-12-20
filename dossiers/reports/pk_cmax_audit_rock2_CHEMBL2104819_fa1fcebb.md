<!-- task_key=pk_cmax_audit:rock2_CHEMBL2104819 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Letrazuril -> ROCK2 (`rock2_CHEMBL2104819`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Absence of Human PK Evidence
- **Clinical Development**: Discontinued investigational `p`-fluoro analog of diclazuril (`CHEMBL2104819`, `max_phase=2.0`, `oral=false`, `first_approval=None`, OpenFDA `not_found_or_404`). ClinicalTrials.gov lists only **`1` legacy study (`NCT00001018`)**, a completed Phase 1 PK/safety/dose-escalation trial (`N=32`) in AIDS-related cryptosporidial diarrhea with **no posted results**.
- **Human PK Parameters (%F, Cmax, fu, BBB)**: Recent systematic reviews of human cryptosporidiosis trials (`PMID:34562754`, `PMID:36761902`, `PMID:33705395`) note small HIV cohorts and lack of effective/proven clinical efficacy (with trials terminated for futility), while **zero quantitative human `Cmax`, `%F`, `fu`, `t1/2`, or BBB/CSF values** appear in retrieved EuropePMC abstracts (`MW 391.19`, `ALogP 3.02`, `PSA 91.54 Å²`, `HBD 1`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL2104819`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.74`.
- **Targets vs. ROCK2**: ChEMBL lists **`0` mechanisms, `0` drug warnings, `0` hERG records, and `0` ROCK2 potency** (`2` total records: SARS-CoV-2 `IC50 > 20,000 nM`; docking `-10.003 kcal/mol`, `md_verdict: null`).

## 3. Audit Conclusion
- Discontinued legacy status with `0` OpenFDA records, `0` published human `Cmax`/`%F`/`fu` PK metrics, and `0` verified ROCK2 bioactivity establishes `PK_LOW_EXPOSURE`.