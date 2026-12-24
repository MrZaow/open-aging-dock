<!-- task_key=pk_cmax_audit:15pgdh_BROAD_00219 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: ADX-47273 -> 15-PGDH (`15pgdh_BROAD_00219`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status, Physicochemical Profile, and Human PK Gaps
- **Clinical & Regulatory Status**: Preclinical tool compound (`CHEMBL381055`, `max_phase=null`, `oral=false`, `parenteral=false`; **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**).
- **Human PK (`%F`, `Cmax`, `fu`, BBB)**: **Zero human clinical dosing, plasma `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or human CSF PK** data exist in EuropePMC or ClinicalTrials.gov. Preclinical rodent CNS studies used oral (`100 mg/kg PO`, `PMID:29315577`) or intraperitoneal (`30 mg/kg IP`, `PMID:29030082`; `3–10 mg/kg IP`, `PMID:19765575`) dosing, confirming rodent brain target engagement without published quantitative plasma `Cmax`/`%F`/`fu`.
- **Physicochemical Profile**: `MW 369.37`, `ALogP 4.03`, `PSA 59.23 Å²`, `HBA 4`, `HBD 0`, `0` Ro5 violations, `QED 0.70`.

## 2. ChEMBL Bioactivity and Safety Context
- **ChEMBL (`CHEMBL381055`)**: `23` total bioactivity records (`black_box_warning=0`, `withdrawn_flag=false`); **zero `15-PGDH` bioactivity** (docking `-10.966 kcal/mol`, `STABLE_BINDER`, `RMSD 1.275 Å`) and zero `hERG` records.
- **Verified Off-Target Potencies**: Potent **mGluR5 positive allosteric modulator (PAM)**: rat mGluR5 `EC50 = 55.0 nM` (`pChEMBL = 7.26`) and human mGluR5 `EC50 = 157.0 nM` (`pChEMBL = 6.80`, `PMID:24050755`; `170 nM` and `MPEP Ki = 4.3 µM` in `PMID:18753411`; `280 nM` in primary rat neurons `PMID:20371241`). Also activates human mitochondrial **ClpP (`CHEMBL4523305`, `EC50 = 1,200 nM`, `pChEMBL = 5.92`)** with weak HCCLM3 antiproliferative activity (`IC50 = 66,400 nM`, `pChEMBL = 4.18`, `PMID:38905539`).
- **Safety Context**: Non-cytotoxic at sub-µM (`66.4 µM` HCCLM3), but chronic systemic mGluR5/NMDAR co-potentiation carries CNS excitotoxicity/seizure class concerns (`PMID:38928227`).

## 3. Audit Conclusion
- Preclinical CNS tool lacking human PK, clinical trials, and `15-PGDH` bioactivity, with `55–157 nM` mGluR5 PAM and `1.2 µM` hClpP off-target activities (`PK_LOW_EXPOSURE`).