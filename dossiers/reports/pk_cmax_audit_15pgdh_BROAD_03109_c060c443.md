<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03109 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: NVP-ADW742 -> 15-PGDH (`15pgdh_BROAD_03109`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status and PK Data Availability
- **Identity & Status**: Unapproved preclinical pyrrolopyrimidine `IGF1R` inhibitor (`BROAD_03109`, PubChem `CID 9825149`, `LSFLAQVDISHMNB-UHFFFAOYSA-N`, CAS `475488-23-4`, `CHEMBL1988370`, `max_phase=None`, `oral=false`). OpenFDA returned not found; ClinicalTrials.gov v2 returned `0` trials.
- **Human & Quantitative PK Gaps**: Zero human PK (`Cmax`, `%F`, `fu`, `t1/2`) and zero ChEMBL quantitative ADME/PK records exist. A 2026 C57BL/6 mouse dietary study (`Small-molecule IGF1R inhibitors extend healthspan in a mouse model`) confirmed oral systemic/CNS pharmacodynamics (`93`-day healthspan extension, `p = 0.02`), but did not report plasma `Cmax`/`%F` in the abstract and flagged **brain bioaccumulation**.

## 2. ChEMBL Properties, Kinase Polypharmacology, and Safety Blockers
- **ChEMBL (`CHEMBL1988370`)**: `MW 453.59`, `ALogP 5.31` (`1` Ro5 violation), `PSA 69.20 Å²`, `HBD 1`, `QED 0.41`, `80` bioactivities (`30` with `pChEMBL` in PubChem Kinome BioAssay `CHEMBL1201862`).
- **Targets vs. 15-PGDH**: Zero `15-PGDH` (`HPGD`) activity (`-9.959 kcal/mol`, `MARGINAL_BINDER`, `3.727 Å` RMSD). Broad kinome inhibition (`CHEMBL1201862`): **`FLT3 Ki = 25.12 nM`**, **`INSR` (insulin receptor) `Ki = 39.81 nM`**, **`IGF1R Ki = 199.53 nM`**, `LCK/BLK Ki = 199.53 nM`, `RPS6KB1 Ki = 251.19 nM`, `LYN Ki = 316.23 nM`, `FLT1 Ki = 398.11 nM`, `ROCK2 Ki = 1,000 nM`, `ROCK1 Ki = 1,584.89 nM`.
- **Safety Blockers**:
  1. **Cardiotoxicity & Brain Bioaccumulation**: The 2026 mouse longevity study explicitly concluded that ADMET/drug-likeness evaluation of `NVP-ADW742` revealed **"potential cardiotoxicity and brain bioaccumulation"** with side effects that may outweigh anti-aging benefits.
  2. **Metabolic & Hematopoietic Kinase Liability**: `39.8 nM` insulin receptor (`INSR`) and `25.1 nM` `FLT3` inhibition pose severe dysglycemia/metabolic and myelosuppressive risks, alongside `FYN/KDM4`-mediated TKI resistance (`PMID:40243589`, `PMID:40630213`, `PMID:42566421`).

## 3. Conclusion
- Absent human PK, `25–40 nM` `FLT3`/`INSR` off-target liabilities, and reported cardiotoxicity/brain bioaccumulation support `PK_SAFETY_BLOCK`.