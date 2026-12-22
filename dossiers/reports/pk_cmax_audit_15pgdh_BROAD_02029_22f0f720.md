<!-- task_key=pk_cmax_audit:15pgdh_BROAD_02029 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: GSK2578215A (`BROAD_02029`) -> 15-PGDH (`15pgdh_BROAD_02029`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory Status, Physicochemistry, and PK / BBB Gaps
- **Identity & Regulatory**: Preclinical benzamide tool (`CHEMBL2204495` via InChIKey `WCIGMFCFPXZRMQ-UHFFFAOYSA-N`, PubChem `CID 68107965`, `max_phase=null`, `oral=false`). **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**.
- **Human PK & Proven Preclinical Brain Exclusion (`PMID:22863203` / `PMC4208292`)**: **Zero human clinical dosing, plasma `Cmax`, oral `%F`, `fu`, `t1/2`, or CSF PK** exist. In the discovery study (`PMID:22863203`), despite `~10 nM` biochemical potency (`8.9 nM` in ChEMBL), cellular LRRK2 Ser910/Ser935 inhibition required **`0.3–1.0 µM`**, and a high **`100 mg/kg` IP** dose in mice inhibited LRRK2 in spleen and kidney **but failed to inhibit LRRK2 in the brain**, establishing poor BBB penetration alongside high lipophilicity (`MW 399.43`, **`ALogP = 5.11`**, `1` Ro5 violation, `PSA 64.11 Å²`, `QED 0.46`).

## 2. ChEMBL Bioactivity and Safety Context
- **On/Off-Target Potency (`CHEMBL2204495`, `848` activities)**: **Zero `15-PGDH` bioactivity** in ChEMBL (docking `-10.614 kcal/mol`, `md_verdict: null`). Only `pChEMBL`-qualified hit is **LRRK2** (`CHEMBL1075104`, **`IC50 = 8.9 nM`**, `pChEMBL = 8.05`, `PMID:22863203`).
- **Safety Context**: High-dose/chronic LRRK2 kinase inhibition carries class-level endolysosomal and pulmonary/renal vacuolation monitoring flags (`PMID:41782203`, `40629324`), though GSK2578215A itself has no documented hERG or cytotoxic ChEMBL flags.

## 3. Audit Conclusion
- Preclinical tool with zero human PK, `ALogP 5.11`, documented mouse BBB failure at `100 mg/kg` IP (`PMID:22863203`), and zero `15-PGDH` potency (`PK_LOW_EXPOSURE`).