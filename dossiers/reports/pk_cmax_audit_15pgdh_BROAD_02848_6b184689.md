<!-- task_key=pk_cmax_audit:15pgdh_BROAD_02848 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: ML365 (`BROAD_02848`) -> 15-PGDH (`15pgdh_BROAD_02848`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory Status, Physicochemistry, and PK Profile
- **Identity & Regulatory**: Preclinical bis-amide chemical probe (`CHEMBL1081188` via InChIKey `UTAJHKSGYJSZBR-UHFFFAOYSA-N`, PubChem `CID 46785920`, `max_phase=null`, `oral=false`). **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**.
- **Human PK Gaps & Preclinical Dosing**: **Zero human clinical dosing, plasma `Cmax`, oral `%F`, `fu`, `t1/2`, or CSF PK** exist. Preclinically, `PMID:38663469` administered **`10 mg/kg` IP** in aged C57BL/6 mice (`30 min` pre-laparotomy), reporting reduced hippocampal NLRP3/IL-1β expression and improved cognitive performance without direct plasma or brain concentration quantification (`MW 360.41`, `ALogP 4.51`, `PSA 67.43 Å²`, `0` Ro5 violations, `QED 0.70`).

## 2. ChEMBL Bioactivity and Safety Context
- **On/Off-Target Potency (`CHEMBL1081188`, `61` activities)**: **Zero `15-PGDH` bioactivity** in ChEMBL (docking `-10.237 kcal/mol`, `md_verdict: STABLE_BINDER`, `RMSD = 0.993 Å`). Potently inhibits **TASK-1 (`KCNK3`)** (`IC50 = 4.0 nM`, `pChEMBL = 8.40`, `PMID:25017033`), **TASK-3 (`KCNK9`)** (`IC50 = 390 nM`, `pChEMBL = 6.41`), and **mGluR5** (`IC50 = 1,350 nM`, `PMID:19875287`), and modulates TWIK2 (`PMID:34341510`).
- **Safety Context**: Clean on **hERG (`CHEMBL240`: `IC50 > 30,000 nM`, `PMID:25017033`)** with no ChEMBL cytotoxicity flags, though systemic `4.0 nM` TASK-1 blockade warrants pulmonary arterial/carotid-body chemoreflex caution (`PMID:42075790`, `42178502`).

## 3. Audit Conclusion
- Preclinical tool lacking human PK/Cmax/%F/fu data and `15-PGDH` bioactivity (`PK_LOW_EXPOSURE`).