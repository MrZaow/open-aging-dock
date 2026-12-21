<!-- task_key=pk_cmax_audit:rock2_CHEMBL5314516 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Emidurdar (SCO-101 / Endovion / NS-3728) -> ROCK2 (`rock2_CHEMBL5314516`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Tested orally at `5–200 mg` in 4 healthy volunteer Phase 1 trials (`N=92`, `PMID:32628359` / `PMC7539971`) and pulsed at `50–250 mg/day` for Days 1–6 q14d (`MTD = 200 mg`) with gemcitabine/nab-paclitaxel in PDAC (`PANTAX`, `NCT04652206`, `PMID:40272619` / `PMC12048447`) and FOLFIRI in mCRC (`NCT04247256`; OpenFDA `not_found_or_404`).
- **Verified Human Plasma PK (`PMID:32628359`, `MW = 495.18 g/mol`)**:
  - **Nonlinear Exposure & Clearance**: Single doses (`5–200 mg`) yielded median `Cmax = 240` (`5 mg`), `1,475` (`25 mg`), `3,725` (`50 mg`), `8,395` (`100 mg`), and **`13,100 ng/mL` (`200 mg` = `26.5 µM`)**, with `Tmax = 4–5 h`, `t1/2 = 12.9–17.2 h`, and decreasing `CL/F` (`1,218` to `578–645 mL/h`). High-fat food reduced `100 mg` `Cmax` `-26%` and `AUCinf` `-29%`.
  - **Repeated Dosing (Day 14, Trial 2)**: `10 mg` `Cmax = 543 ng/mL`; `50 mg` `5,140 ng/mL`; **`150 mg` `18,050 ng/mL` (`36.5 µM`; range `10,600–37,600 ng/mL`, `CL/F = 329 mL/h`, `t1/2 = 17.0 h`)**. In PANTAX (`PMID:40272619`), 6-day dosing produced `2–3×` accumulation (`33%` of `Cmax` remained on Day 9 at `200–250 mg`).
  - **Missing %F, fu, & BBB**: Absolute `%F`, `fu`, and human CSF PK are unpublished (`ALogP = 5.31`, `1` Ro5 violation, `PSA = 95.59 Å²`, `HBD = 3`, `QED = 0.43`); high lipophilicity and VRAC-class albumin binding (`PMID:43080860`) imply low `fu`.

## 2. ChEMBL Properties, Off-Targets, and Safety Blockers
- **ChEMBL (`CHEMBL5314516`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, **`0` bioactivity records** (`0` `ROCK2` or `hERG`; docking `-10.04 kcal/mol`).
- **Safety Blockers**:
  1. **UGT1A1 Inhibition & Hyperbilirubinemia**: Inhibits **UGT1A1 (`IC50 = 0.6 µM`)**, forcing discontinuation in sickle-cell trials (`PMID:32628359`: clinical jaundice in `2/6` at `150 mg/day` x14d) and causing **transient blood bilirubin elevation in `12/22` (`55%`)** PDAC patients (`3/22` clinical jaundice; `150 mg` bilirubin DLT `24 µmol/L`; `PMID:40272619`).
  2. **Hematologic DLTs & Off-Targets**: `250 mg` produced `2` Grade 4 thrombocytopenia DLTs (`PMID:40272619`); also inhibits **ABCG2/BCRP** (`PMID:40332396`), **SRPK1** (`PMID:38775167`), and **LRRC8A/VRAC** (class mitochondrial uncoupling/cytotoxicity in `PMID:43080860`).

## 3. Audit Conclusion
- Despite high total `Cmax` (`26.5–36.5 µM`), potent UGT1A1-mediated hyperbilirubinemia/jaundice (`33%–55%`), Grade 4 thrombocytopenia DLTs, ABCG2/SRPK1/VRAC off-targets, and unpublished `fu`/`%F`/`BBB` enforce `PK_SAFETY_BLOCK`.