<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02045 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — GSK429286A (`nlrp3_BROAD_02045`)

### 1. Verdict & Rationale
**Verdict: `PK_LOW_EXPOSURE`**
GSK429286A (`CHEMBL375312`) is a preclinical dihydropyridone indazole-amide ROCK1 tool inhibitor (`CT=0`, `OpenFDA=0`) with **no human PK data**, rapid preclinical clearance (`T1/2 = 1.0 h`), nanomolar vascular smooth-muscle relaxation liability (`ROCK1 IC50 = 14 nM`), and **failed NLRP3 MD stability** (`UNSTABLE_EJECTED`, `RMSD 4.661 Å`).

### 2. Live API Evidence
- **ChEMBL (`CHEMBL375312`)**: `MW 432.38`, `ALogP 4.24`, `PSA 78.15 Å²`, `Ro5=0`. Potencies (`CHEMBL1139217`, `PMID:17201405`): `ROCK1 IC50 = 14.0 nM`, `Thoracic aorta IC50 = 190.0 nM`, `RSK1 IC50 = 780 nM`, `p70S6K IC50 = 1940 nM`. Rat PK (`1.8 mg/kg`, `CHEMBL1139217`): IV `Cmax = 3619.5 nM`, **`T1/2 = 1.0 hr`**, **`CL = 25.0 mL/min/kg`**, PO `F = 61.0%`. No cytotoxicity in PKIS2 microfilaria screen at `3.1 µM` (`CHEMBL3988181`). **0 NLRP3 assays**.
- **ClinicalTrials.gov v2**: `0` trials.
- **EuropePMC**: `PMID:17201405` (2007) describes antihypertensive/vascular ROCK1 pharmacology; `PMID:32192179` (2020) uses GSK429286A only as an LC-MS/MS internal standard; `PMID:39305209` (2024) tests airway inflammation in guinea pigs. No human PK exists.
- **OpenFDA**: 0 drug labels, 0 FAERS events.

### 3. Target Engagement & Safety Window
Absent human PK, short `1.0 h` rat half-life, `14 nM` ROCK1 hypotension risk, and `UNSTABLE_EJECTED` NLRP3 binding (`4.661 Å`) rule out productive NLRP3 target engagement.