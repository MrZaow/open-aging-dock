<!-- task_key=pk_cmax_audit:rock2_CHEMBL5095076 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Paltimatrectinib (`PBI-200`) -> ROCK2 (`rock2_CHEMBL5095076`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Development Status and Human PK Gaps
- **Clinical Development**: Discontinued investigational oral **tropomyosin receptor kinase (`TRK`) inhibitor** (`PBI-200`, `CHEMBL5095076`, `max_phase=2.0`; OpenFDA returned not found). Five trials are registered under `PBI-200`:
  - **`NCT04901806`** (Phase 1/2 in NTRK-fusion solid and primary brain tumors, `n=29`, continuous 28-day oral cycles): **`TERMINATED`** (*"Sponsor terminated development of PBI-200"*).
  - Four Phase 1 healthy-volunteer PK studies (`NCT05160389` food effect `n=16`, `NCT05238337` `[14C]` AME `n=6`, `NCT05692570` ritonavir/cobicistat CYP3A DDI `n=21`, `NCT05690932` formulation bridging `n=33`) completed **without posted results**.
- **Human PK Gaps**: **Zero quantitative human `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or CSF/BBB PK** values were published in EuropePMC or ClinicalTrials.gov (`NCT05692570` indicates **CYP3A-mediated metabolism** with anticipated exposure increase upon ritonavir/cobicistat co-administration). Physicochemical properties (`MW 434.37`, `ALogP 4.55`, `PSA 51.25 Å²`, `HBD 0`) favor passive membrane/BBB permeability.

## 2. ChEMBL Properties and Pan-TRK Safety Blocker
- **ChEMBL (`CHEMBL5095076`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `MW 434.37`, `ALogP 4.55`, `PSA 51.25`, `0` Ro5 violations, `QED 0.44`. **Zero ChEMBL bioactivity or ROCK2 records** exist (docking `-10.093 kcal/mol`, `md_verdict: null`).
- **Safety Blockers (On-Target TRK Neurotoxicity)**: Clinical pan-TRK (`TRKA/B/C`) inhibitors intended for NTRK-fusion CNS/solid tumors disrupt physiological neurotrophin signaling, causing **on-target CNS neurotoxicity** (dizziness, ataxia, cognitive/mood disturbances), **weight gain**, **skeletal fractures**, and **withdrawal pain** (`PMID:39410015`, `PMID:35334340`, `PMID:37869783`). Combined with sponsor termination of `PBI-200` development and complete absence of human PK or ROCK2 potency, chronic geroprotective dosing is blocked.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `5` trials under `PBI-200` (`0` aging trials).
- **Conclusion**: Sponsor-terminated oncology pan-TRK development, class CNS/neurotrophin toxicity, CYP3A DDI sensitivity, and zero published PK or ROCK2 data enforce `PK_SAFETY_BLOCK`.