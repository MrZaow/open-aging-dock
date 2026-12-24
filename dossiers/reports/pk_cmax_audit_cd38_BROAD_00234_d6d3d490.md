<!-- task_key=pk_cmax_audit:cd38_BROAD_00234 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: AGN-195183 (`NRX195183` / `IRX195183` / `VTP-195183`) -> CD38 (`cd38_BROAD_00234`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Development, Dosing, and Human PK Gaps
- **Clinical Status & Regimen**: Investigational oral CYP26-resistant retinoid (`CHEMBL107430`, `max_phase=2.0`; **OpenFDA returned not found**). Evaluated across **`4` registered trials** under synonyms (`NCT00675870` Phase 2 APL `n=65`, `UNKNOWN`; `NCT00670150` Phase 2 APL `30 mg/m² PO daily`, `WITHDRAWN`; `NCT00234169` Phase 1/2 PBPC mobilization with `VTP195183`, `n=30`, `COMPLETED` without results; `NCT02749708` Phase 1/2 R/R MDS/AML with `IRX5183`/`IRX195183`, `TERMINATED` without posted results).
- **Human Exposure & PK (`PMID:33194741` / `PMC7645224`)**: In `NCT02749708` (`n=11`), oral `IRX195183` at **`50 mg/day` or `75 mg/day` PO** achieved biologically active plasma levels sufficient for patient plasma (`4/4` at `50 mg/day`) to differentiate NB4 leukemia cells *ex vivo*. However, **quantitative human `Cmax`, oral `%F`, plasma `fu`, `t1/2`, and CSF/BBB PK were not published** (`MW 437.87`, `ALogP 5.62`, `PSA 86.63 Å²`, `HBD 3`, `1` Ro5 violation, `QED 0.58`).

## 2. ChEMBL Potency, Target Paradox, and Safety Blockers
- **ChEMBL (`CHEMBL107430`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `29` bioactivity records. Weak CYP inhibition (`CYP3A4/2D6/2C19/2C9/1A2 IC50 = 25,000 nM`, `PMID:29288071`).
- **On-Target RARα Potency vs. CD38 Paradox**: Potent selective **RARα agonist** (`CHEMBL2055`, **`Kd = 3.0 nM`**, `pChEMBL = 8.52`, `EC50 = 200 nM`; `RARβ/γ Kd > 1,000,000 nM`, `PMID:12372520`) and antiproliferative in breast cancer cells (`T47D IC50 = 1.4 nM`, `SK-BR-3 IC50 = 11.0 nM`, `PMID:12372520`). Zero experimental `CD38` inhibition in ChEMBL (docking `-10.525 kcal/mol`, `STABLE_BINDER`, `RMSD 1.089 Å`); clinically, **`IRX195183` upregulated CD38 expression on leukemic blasts in `2` patients** (`PMID:33194741`), opposing a CD38-inhibitory geroprotection goal.
- **Safety Blockers**: In `NCT02749708` (`PMID:33194741`), `50–75 mg/day` caused **Grade 3 hypertriglyceridemia in `3/11` (`27%`)**, fatigue, dyspnea, and edema, with `NCT02749708` subsequently `TERMINATED` and `NCT00670150` `WITHDRAWN`. Systemic RARα agonism carries retinoid metabolic dysregulation, mucocutaneous/hepatic toxicity, and teratogenicity (`PMID:39133222`).

## 3. Audit Conclusion
- `3.0 nM` RARα agonism, `1.4 nM` cell-cycle arrest, `27%` Grade 3 hypertriglyceridemia, terminated clinical trials, missing quantitative human PK, and paradoxical CD38 upregulation enforce `PK_SAFETY_BLOCK`.