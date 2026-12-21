<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00741 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: BMS-599626 (AC480) -> NLRP3 (`nlrp3_BROAD_00741`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Exposure, and PK Profile
- **Clinical Dosing Regimen**: Orally administered in Phase 1 solid-tumor trials at **`100–660 mg/day` QD** (`NCT00207012`, `PMID:21576284`, `n=45`; **`MTD = 600 mg/day`**), `100–880 mg` 21d/28d (`NCT00095537`), and **`300 mg PO BID`** in recurrent glioma (`NCT00979173`, `n=5`, `hasResults=false`). IV formulation (`NCT01245543`) was withdrawn after clinical discontinuation (`2015`). OpenFDA label: not found.
- **Human & Preclinical PK**: In `PMID:21576284`, human `Cmax` and exposure increased with dose (exact human `Cmax`, `%F`, `t1/2`, `fu`, and glioma intratumoral concentrations were not published in retrieved abstracts). Preclinical ChEMBL (`CHEMBL1645462`) PK: mouse `120 mg/kg PO` **`F = 83.0%`**, `Cmax = 18.0 µM`, `Tmax = 1.0 h`, `t1/2 = 2.7 h`; rat `10 mg/kg PO` `Cmax = 600 nM`, `t1/2 = 2.8 h`.
- **BBB/Efflux**: Tested in recurrent glioma (`NCT00979173`), and potently inhibits the **ABCG2 (`BCRP`)** efflux transporter at **`300 nM`** (`PMID:32899268`), though human brain/CSF levels remain unpublished (`MW 530.56`, `ALogP 3.86`, `PSA 119.63 Å²`, `HBD 3`, `1` Ro5 violation).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL1645462`)**: `max_phase=1.0`, `black_box_warning=0`, `withdrawn_flag=false`, `QED 0.29`.
- **Targets vs. NLRP3**: Potent selective **pan-HER / ErbB** kinase inhibitor: **EGFR (`CHEMBL203`) `Kd = 3.0 nM`, `IC50 = 20–32 nM`**; **HER2 (`CHEMBL1824`) `IC50 = 22–30 nM`**; **HER4 (`CHEMBL3009`) `IC50 = 190 nM`**; **`hERG` (`KCNH2`, `CHEMBL240`) `IC50 = 4,000 nM`** (`pChEMBL = 5.40`). Zero `NLRP3` bioactivity (`18` ChEMBL records); docking `-10.342 kcal/mol` (`STABLE_BINDER`, `RMSD 1.417 Å`).
- **Safety Blockers (`PMID:21576284`)**: Dose-limiting toxicities at `660 mg/day` were **Grade 3 hepatic transaminase elevation (`2` patients)** and **QTc interval prolongation (`1` patient)** (consistent with `4.0 µM` hERG potency), plus frequent **diarrhea (`30%`)**, **asthenia (`30%`)**, **skin rash/cutaneous toxicity (`30%`)**, and **anorexia (`13%`)** from `3–30 nM` systemic EGFR/HER2 blockade.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `5` BMS-599626 trials (`NCT00095537`, `NCT00207012`, `NCT00979173`, `NCT00093730`, `NCT01245543` withdrawn/discontinued 2015); `0` aging/NLRP3 studies.
- **Conclusion**: Grade 3 hepatotoxicity and QTc prolongation DLTs (`hERG 4.0 µM`), `30%` EGFR/HER2 toxicities, and discontinued clinical status enforce `PK_SAFETY_BLOCK`.