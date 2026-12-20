<!-- task_key=pk_cmax_audit:rock2_CHEMBL6068412 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Pebezertinib -> ROCK2 (`rock2_CHEMBL6068412`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Development Status, and Low Unbound Human/Brain Exposure
- **Clinical Development & Regimen**: Unapproved, discontinued Phase 1/2 oral covalent mutant-EGFR inhibitor (`BLU-451` / `BLU203139`, `CHEMBL6068412`, `max_phase=2.0`, OpenFDA not found). CONCERTO (`NCT05241873`, `n=103`, `100 mg` tablets QD/BID in 21-day cycles) was **`TERMINATED`** (`"Sponsor decision, not related to safety concerns"`).
- **Human Unbound Plasma Exposure (`PMID:42126003` / `PMC13728808`)**: In CONCERTO Phase 1 patients dosed at `400 mg BID` (Case 1) or `200 mg BID` -> `400/300 mg QD` (Case 2), steady-state Day 15 **unbound plasma trough concentrations (`Cmin,ss,u`) were only `2.85 ng/mL` (`5.73 nM` at MW `497.46`) and `2.0 ng/mL` (`4.02 nM`)**, respectively. Quantitative total `Cmax`, `%F`, and `t1/2` were not disclosed.
- **Brain vs. CSF Partitioning (`PMID:42126003`)**: Although `BLU-451` achieved `Kp,u,CSF = 0.86` (PO) and clinical brain-metastasis shrinkage (`-67%` in Case 1), it was **extensively bound to rat brain tissue (`fu,brain = 0.001`)**, yielding very low **`Kp,uu,brain = 0.026` (rat PO `30 mg/kg`)**, `0.016` (rat IV), and `0.035` (mouse PO `20 mg/kg`). Poor physicochemical profile (`MW 497.46`, `ALogP 5.65` [`1` Ro5 violation], `PSA 96.76 Å²`, `QED 0.23`).

## 2. ChEMBL Properties, Potency, and Caveats
- **ChEMBL (`CHEMBL6068412`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `MW 497.46`, `ALogP 5.65`, `PSA 96.76`, `1` Ro5 violation, `QED 0.23`.
- **Targets vs. ROCK2**: Zero ChEMBL bioactivity (`tot_act=0`); docking `-10.688 kcal/mol` (`md_verdict: null`). `PMID:42126003` reports potent covalent inhibition of mutant EGFR (`L858R IC50 = 3.4 nM`, `ex19del = 3.0 nM`, `D770insNPG = 8.6 nM`) and WT EGFR (`IC50 = 81 nM`), plus an electrophilic acrylamide warhead and a Grade 2 total bilirubin rise forcing dose reduction (`400 -> 300 mg QD`) in Case 2.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `1` terminated trial (`NCT05241873`), `0` in aging searches; zero `ROCK2` endpoints.
- **Conclusion**: Low single-digit-nM human free plasma trough (`4.02–5.73 nM`), `fu,brain = 0.001` (`Kp,uu,brain = 0.026`), `QED 0.23`, and covalent EGFR off-target/bilirubin caveats fail to support micromolar `ROCK2` engagement (`PK_LOW_EXPOSURE`).