<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04209 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: TAK-632 (`CHEMBL3125890`) -> NLRP3 (`nlrp3_BROAD_04209`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Development Status, Preclinical PK, and Human PK Gaps
- **Clinical & Regulatory Status**: Preclinical oncology kinase inhibitor (`CHEMBL3125890`, InChIKey `OJFKUJDRGJSAQB-UHFFFAOYSA-N`, `max_phase=null`, `oral=false`, `parenteral=false`; **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**).
- **Human vs. Preclinical PK (`CHEMBL3125890`, `PMID:23906342`)**: **Zero human clinical dosing, plasma `Cmax`, `%F`, `fu`, `t1/2`, or CSF/BBB PK** exist. In preclinical PK (`PMID:23906342`), oral bioavailability was **`%F = 51.7%` in rats** (`CL = 6.67 mL/min/kg`, `Vdss = 1.872 L/kg`, `MRT = 6.27 h`, `AUC = 32,470 ng·h/mL`) and **`%F = 108.0%` in dogs** (`CL = 11.73 mL/min/kg`, `Vdss = 1.568 L/kg`, `MRT = 7.12 h`, `AUC = 15,480 ng·h/mL`), despite very poor aqueous solubility (`<0.02 µg/mL` in buffer).
- **Physicochemical Liabilities**: Violates two Lipinski rules—**`MW 554.53`**, **`ALogP = 6.65`**, `PSA = 104.11 Å²`, `HBA = 6`, `HBD = 2`, **`2` Ro5 violations**, **`QED = 0.25`**.

## 2. ChEMBL Potency, Multi-Kinase Cytotoxicity, and Safety Blockers
- **ChEMBL (`CHEMBL3125890`)**: **Zero `NLRP3` bioactivity** (docking `-10.248 kcal/mol`, `md_verdict: null`) and zero `hERG` records.
- **Verified Potencies & Cytotoxicity (`PMID:23906342`, `PMID:30825190`, `PMID:31734178`)**:
  - **Pan-RAF**: **`RAF1 (CRAF)` `Kd = 0.52 nM`**, `IC50 = 1.4–1.5 nM` (`pChEMBL = 8.82–8.85`); **`BRAF` `Kd = 1.6 nM`**, `IC50 = 2.2–8.3 nM` (`pChEMBL = 8.08–8.66`).
  - **Cell-Cycle / Angiogenic Kinases**: **`Aurora B` `IC50 = 66 nM`**, **`PDGFRβ` `120 nM`**, **`FGFR3` `280 nM`**, **`GSK3β` `500 nM`**, **`CDK2/Cyclin A2` `580 nM`**, **`p38α` `600 nM`**, **`TIE2` `740 nM`**, **`CDK1/Cyclin B1` `790 nM`**, plus **human `DHODH` pyrimidine-biosynthesis inhibition** (`PMID:31734178`) and **`RIPK1/RIPK3` necroptosis inhibition** (`HT-29 EC50 = 1,440 nM`, `PMID:30825190`, `PMID:31095385`).
  - **Cytotoxic Potency**: **`A-375` `GI50 = 66.0 nM`**, `NON-PROTEIN TARGET GI50 = 200.0 nM` (`PMID:23906342`).

## 3. Audit Conclusion
- `0.5–8.3 nM` pan-RAF, `66 nM` Aurora B, `580–790 nM` CDK1/2, `120 nM` PDGFRβ, and `DHODH` multi-kinase cytotoxic oncology agent (`GI50 66–200 nM`) with `2` Ro5 violations and zero human PK (`PK_SAFETY_BLOCK`).