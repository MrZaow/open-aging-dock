<!-- task_key=pk_cmax_audit:15pgdh_BROAD_04102 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: SR-2640 -> 15-PGDH (`15pgdh_BROAD_04102`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Dosing, Oral Absorption, and Human PK Gaps
- **Development & Regimen**: Legacy, discontinued Phase 2 leukotriene D4/E4 antagonist (`2-[3-(2-quinolinylmethoxy)phenylamino]benzoic acid` / `QMPB`; OpenFDA not found, `0` ClinicalTrials.gov entries). Tested orally in two small 1991 trials: `250 mg` TID for 6 weeks in `8` ulcerative colitis patients (`PMID:1677467`) and oral single-dose LTD4 inhalation challenge in `9` asthmatics (`PMID:1928658`), where it acted as a **"weak LTD4-antagonist in asthmatics"** (`48%` rightward shift).
- **PK & Bioavailability Gaps**: In preclinical/human disposition (`PMID:2161166`, 1990), oral absorption in dogs was `50%` for the potassium salt but only **`7%` for the zwitterion**, with rapid biliary `O-ester β-glucuronide` excretion, minimal renal clearance, and pronounced enterohepatic circulation; serum and fecal concentrations were lower in ulcerative colitis patients than healthy volunteers (`PMID:1677467`). **Zero quantitative human `Cmax`, `AUC`, absolute `%F`, `t1/2`, `fu`/PPB, or BBB/CSF data** were reported in retrieved abstracts.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL18132`)**: `max_phase=None` (legacy literature Phase 2), `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 370.41`, **`ALogP 5.26`** (`1` Ro5 violation), `PSA 71.45 Å²`, `HBD 2`, `QED 0.48`.
- **Targets vs. 15-PGDH**: Selective **CysLT1 (`LTD4`) antagonist** (`IC50 = 23.0 nM`, `pChEMBL = 7.64`; guinea-pig lung `IC50 = 23 nM`, `PMID:2854067`), with micromolar CYP/eicosanoid inhibition (`CYP1A2 AC50 = 1,000 nM`, `CYP3A4 1,585 nM`, `COX 2,000 nM`, `CYP2C19 5,012 nM`, `5-LOX 10,000 nM`). Zero `hERG` data and zero `15-PGDH` bioactivity across `14` ChEMBL records (`STABLE_BINDER` docking `-10.609 kcal/mol`, `RMSD 1.778 Å`).
- **Safety**: Well tolerated in `8` UC patients over 6 weeks (`PMID:1677467`), with no clinical boxed warnings or DILI reports identified.

## 3. ClinicalTrials.gov & Rationale
- **Trials**: `0` trials on ClinicalTrials.gov (`ct_all=0`, `ct_aging=0`).
- **Conclusion**: Discontinued legacy compound lacking any human `Cmax`, `%F`, `fu`, `t1/2`, or BBB quantification, exhibiting weak clinical PD (`PMID:1928658`), `7%` zwitterion absorption in dogs, and lipophilic Ro5 violation (`ALogP 5.26`) -> `PK_LOW_EXPOSURE`.