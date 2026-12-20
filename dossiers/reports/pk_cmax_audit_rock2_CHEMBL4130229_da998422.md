<!-- task_key=pk_cmax_audit:rock2_CHEMBL4130229 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Vodobatinib -> ROCK2 (`rock2_CHEMBL4130229`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral PK, and Human CSF Exposure
- **Clinical Development & Regimen**: Unapproved, discontinued Phase 2 oral 3rd-generation Bcr-Abl1 TKI (`K0706`, `SCO-088`, `CHEMBL4130229`, `max_phase=2.0`, OpenFDA not found). Tested at `12–240 mg` PO QD in CML (`MTD = 204 mg`, `RP2D = 174 mg`, `NCT02629692`, `PMID:39929221`) and `192 mg` / `384 mg` PO QD in Parkinson's disease (`NCT03655236` PROSEEK) and DLB (`NCT03996460`). All three Phase 2 trials were **terminated** (inefficacy/outcomes in PD/DLB; administrative in CML).
- **Bioavailability, PPB & Clearance (`PMID:42320588`, `PMID:41802502`)**: Exhibits poor enteric aqueous solubility (`2.5 µM` buffer; low crystalline oral bioavailability), `~70%` CYP3A4 metabolism, low MDCK-MDR1 efflux liability, and **extensive plasma protein binding (`>99.8%` across species, `fu < 0.002`)**. Numerical human plasma `Cmax`, `%F`, and `t1/2` were not printed in retrieved abstracts (ChEMBL preclinical rat `Cp = 4,798 ng/mL`, `Ct = 1,901 ng/g`, `BPR = 0.4`).
- **Human CSF PK (`PMID:36717298`)**: Oral `48, 192, and 384 mg/day` x7 days in healthy subjects yielded mean **`Cmax,CSF = 1.8`, `11.6`, and `12.2 nM`**, with `Cavg,CSF` `6–8×` above c-Abl `IC50` (`0.9 nM`, i.e. `~5.4–7.2 nM`), capping free CNS levels well below micromolar ROCK2 thresholds.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL4130229`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 453.93`, `ALogP 4.98`, `PSA 71.09 Å²`, `HBD 2`, `0` Ro5 violations, `QED 0.33`.
- **Primary Target vs. ROCK2**: Picomolar **Bcr-Abl fusion (`CHEMBL2096618`) / c-Abl inhibitor (`IC50 = 0.9 nM`, `pChEMBL = 9.05`; `BCR/ABL1 IC50 = 165 nM`; `DDR1` `87.5%` inhibition)**. Zero `ROCK2` bioactivity across `10` ChEMBL records; docking `-11.48 kcal/mol` (`md_verdict: null`).
- **Safety & Neurotoxicity Blockers**:
  1. **CML Hematologic/Cardiopulmonary Toxicity (`NCT02629692`, `n=78`, `PMID:39929221`)**: `240 mg` DLTs (Gr 3 dyspnea, Gr 2 fluid overload); **`60%` Grade ≥3 TEAEs** (thrombocytopenia `18%`, neutropenia `13%`, anemia `12%`, increased lipase `10%`), and `1` treatment-related death.
  2. **PROSEEK PD Neuroaxonal Injury Signal (`NCT03655236`, `n=513`, `PMID:41634026`)**: High dose-related early withdrawals, outcomes favored placebo, and **serum neurofilament light chain (NfL) increased significantly in both `192 mg` and `384 mg` groups**.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `7` total trials (`NCT02629692`, `NCT03655236`, `NCT03996460` terminated; `NCT02970019`, `NCT03316820` completed).
- **Conclusion**: `60%` Gr ≥3 hematologic/lipase toxicity, PROSEEK NfL elevation with high withdrawals, `>99.8%` PPB (`Cmax,CSF 12.2 nM`), and terminated Phase 2 trials mandate `PK_SAFETY_BLOCK`.