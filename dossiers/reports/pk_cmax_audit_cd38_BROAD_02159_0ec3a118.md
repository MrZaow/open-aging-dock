<!-- task_key=pk_cmax_audit:cd38_BROAD_02159 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: I-BRD9 (`BROAD_02159`) -> CD38 (`cd38_BROAD_02159`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory Status, Physicochemistry, and Human PK Gaps
- **Identity & Regulatory**: Preclinical selective BRD9 chemical probe (`CHEMBL3769507` via InChIKey `WRUWGLUCNBMGPS-UHFFFAOYSA-N`, PubChem `CID 91668541`, `max_phase=null`, `oral=false`). **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**.
- **Human PK Gaps**: **Zero human clinical dosing, plasma `Cmax`, oral `%F`, `fu`, `t1/2`, or CSF/BBB PK** exist in EuropePMC. Moderate molecular weight (`MW 497.56`, `ALogP 4.26`, `PSA 92.02 Å²`, `0` Ro5 violations, `QED 0.42`) and sulfone/amidino polarity further limit passive CNS distribution.

## 2. ChEMBL Bioactivity and Safety Context
- **On/Off-Target Potency (`CHEMBL3769507`, `305` activities)**: **Zero `CD38` bioactivity** in ChEMBL (docking `-10.794 kcal/mol`, `md_verdict: STABLE_BINDER`, `RMSD = 2.797 Å`). Potently binds **BRD9** (`Kd = 1.995 nM`, `Ki = 1.995 nM`, `pChEMBL = 8.70`, `IC50 = 10.4 nM`, `PMID:25856009`, `32410449`), with secondary affinity for **CECR2** (`Kd = 140 nM`), **BRD7** (`Kd = 148 nM`), and **CBP/p300** (`Kd = 740–770 nM`), plus growth inhibition in rhabdoid/AML lines (`G-401 IC50 = 8.0 nM` `PMID:28714904`; `MV4-11 384.8 nM`; `Kasumi-1 453.5 nM`). A `CHEMBL240` (`hERG`) entry lists `% Inhibition` with no numerical value.

## 3. Audit Conclusion
- Preclinical epigenetic probe lacking human PK/Cmax/%F/fu data and `CD38` bioactivity (`PK_LOW_EXPOSURE`).