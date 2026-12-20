<!-- task_key=pk_cmax_audit:cd38_BROAD_03913 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: SB-243213 -> CD38 (`cd38_BROAD_03913`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status and Human PK Gaps
- **Development & Trials**: Legacy GSK/SmithKline CNS tool compound (`5-methyl-N-[6-[(2-methyl-3-pyridyl)oxy]-3-pyridyl]-6-(trifluoromethyl)indoline-1-carboxamide`; OpenFDA not found, **`0` ClinicalTrials.gov trials**, `max_phase=None` in ChEMBL despite Phase 1 input annotation).
- **Human PK Gaps**: **Zero human `Cmax`, `AUC`, oral `%F`, `t1/2`, `fu`/PPB, or human CSF PK** exist in EuropePMC or ClinicalTrials.gov. Published literature (`PMID:33198169`, `PMID:33156577`, `PMID:29541541`) consists exclusively of rodent CNS pharmacodynamic studies (`1 mg/kg` i.p./systemic dosing in rats and mice).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL14460`)**: `max_phase=None`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 428.41`, **`ALogP 5.50`** (`1` Ro5 violation), `PSA 67.35 Å²`, `HBD 1`, `QED 0.60`.
- **Off-Target 5-HT2 Potency vs. CD38**: Sub-nanomolar **5-HT2C receptor (`CHEMBL225`) inverse agonist/antagonist (`IC50 = 0.7 nM`, `Ki = 1.0 nM`, `pChEMBL = 9.00–9.15`)**, with secondary activity at **5-HT2A (`IC50 = 32.4 nM`, `Ki = 158.5 nM`)** and **5-HT2B (`Ki = 100.0 nM`)**. Zero `hERG` records, zero FDA/ChEMBL drug warnings, and zero experimental `CD38` bioactivity across `14` ChEMBL records (`STABLE_BINDER` docking `-10.898 kcal/mol`, `RMSD 1.428 Å`).

## 3. ClinicalTrials.gov & Rationale
- **Trials**: `0` trials on ClinicalTrials.gov (`ct_all=0`, `ct_aging=0`).
- **Conclusion**: Unregistered, non-clinical-evidence tool inverse agonist (`0` CT.gov trials, zero published human `Cmax`/`%F`/`fu`/`CSF`, `ALogP 5.50`, and `0.7 nM` 5-HT2C off-target potency) -> `PK_LOW_EXPOSURE`.