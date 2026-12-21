<!-- task_key=pk_cmax_audit:rock2_CHEMBL4650333 | type=pk_cmax_audit | verdict=PK_PULSE_ONLY | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Seralutinib -> ROCK2 (`rock2_CHEMBL4650333`)

## Verdict: `PK_PULSE_ONLY`

## 1. Dosing, Route, and Human Plasma Exposure
- **Clinical Regimen & Route**: **Inhaled dry-powder** kinase inhibitor (`GB002`, `PK-10571`, `CHEMBL4650333`, `max_phase=3.0`, `oral=false`, OpenFDA label not found, `8` FAERS events). Dosed at `3.75–90 mg` single/multiple inhaled doses in Phase 1 (`NCT03473236`, `PMID:42869242`) and `60–90 mg BID` in Phase 2/3 PAH trials (`NCT04456998` TORREY, `NCT04816604` OLE, `NCT05934526` PROSERA, `NCT06274801`; `NCT07181382` PH-ILD suspended by sponsor).
- **Pulsed Systemic PK (`NCT03473236` & `PMID:42869242`)**:
  - Rapid pulmonary absorption (`median Tmax = 5 min` [`0.05–0.0833 h`]) followed by rapid systemic clearance (**`t1/2 = 3.08–5.75 h`**), reaching steady state by Day 3 with **minimal plasma accumulation** after BID/TID dosing.
  - Phase 1a SAD **`Cmax`** (`NCT03473236`): `19.4 ng/mL` (`41.3 nM` at MW `469.55`) at `3.75 mg`, `51.7 ng/mL` (`110.1 nM`) at `7.5 mg`, `161 ng/mL` (`342.9 nM`) at `15 mg`, `184 ng/mL` (`391.9 nM`) at `30 mg`, and **`377 ng/mL` (`802.9 nM` total)** at `48 mg` (`AUClast = 423 h·ng/mL`). Human `%F` and plasma protein binding `fu` are unpublished.
- **BBB & Physicochemistry**: Lipophilic (`MW 469.55`, **`ALogP 5.29`**, `1` Ro5 violation, `PSA 98.26 Å²`, `HBD 2`, `QED 0.36`); zero human CNS/CSF PK data.

## 2. ChEMBL Targets, DDI, and Clinical Safety
- **Targets vs. ROCK2**: Inhibits **PDGFRα/β (`CHEMBL2095189`), CSF1R (`CHEMBL1844`), and c-KIT (`CHEMBL1936`)** (`PMID:35680144`, `PMID:38705167`). Zero experimental `ROCK2` bioactivity in ChEMBL; docking `-10.284 kcal/mol`.
- **DDI & Safety**: Moderate **CYP3A inhibitor** (`3.03-fold` midazolam AUC increase) and weak CYP1A2/P-gp inhibitor; itraconazole increases seralutinib AUC `1.84-fold` (`PMID:39711098`). Well tolerated in 82 healthy volunteers (`0` SAEs in `PMID:42869242`), but in PAH OLE (`NCT04816604`, `90 mg BID`, `PMID:40788460`), `27.0%` (`20/74`) discontinued for TEAEs (`12.2%` cough), and TORREY (`NCT04456998`) recorded SAEs in `10/44` vs `6/42` placebo.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `8` trials (`GB002`, `0` aging-filtered); PAH/PH-ILD focused.
- **Conclusion**: Ultra-rapid inhaled peak (`Tmax 5 min`, `t1/2 3.08–5.75 h`, minimal accumulation) paired with `3.03x` CYP3A4 DDI, PDGFR/CSF1R/c-KIT activity, and `27%` OLE discontinuations restricts systemic exposure to `PK_PULSE_ONLY`.