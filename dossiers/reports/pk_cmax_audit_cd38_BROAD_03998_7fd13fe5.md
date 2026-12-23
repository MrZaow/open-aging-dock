<!-- task_key=pk_cmax_audit:cd38_BROAD_03998 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: SEW-2871 (`BROAD_03998`) -> CD38 (`cd38_BROAD_03998`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status, Physicochemistry, and PK Profile
- **Identity & Regulatory**: Preclinical selective S1PR1 agonist (`CHEMBL224720` via InChIKey `OYMNPJXKQVTQTR-UHFFFAOYSA-N`, PubChem `CID 4077460`, `max_phase=null`, `oral=false`). **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**.
- **Human PK Gaps & Rodent Lymphatic Absorption**: **Zero human `Cmax`, `%F`, `fu`, `t1/2`, or CSF PK** exist. In thoracic lymph duct-cannulated rats (`PMID:43067424`), intraduodenal `SEW2871` exhibited `38.8%` chylomicron-independent lymphatic recovery, and oral/IP rodent studies used `0.25–20 mg/kg` (`PMID:40458876`, `38302080`, `24611843`). Physicochemistry shows severe lipophilicity (**`ALogP = 7.17`**, `MW 440.37`, `PSA 38.92 Å²`, `1` Ro5 violation, **`QED = 0.32`**).

## 2. ChEMBL Bioactivity and Immunosuppressive Safety Blocker
- **On/Off-Target Potency (`CHEMBL224720`, `180` activities)**: **Zero `CD38` bioactivity** in ChEMBL (docking `-10.628 kcal/mol`, `md_verdict: STABLE_BINDER`, `RMSD = 2.188 Å`). Potently activates **S1PR1** (`EC50 = 13.0 nM`, `pChEMBL = 7.89`, `PMID:30409535`; `IC50 = 37.0 nM`, `PMID:15615513`), with `>100-fold` selectivity over `S1PR5` (`IC50 = 4,600 nM`).
- **Immunosuppressive / Class Safety Blocker (`PMID:25948069`, `24611843`, `43067424`, `40438602`)**: Oral `SEW2871` (`20 mg/kg`) **depletes circulating `CD4+CD45+` T lymphocytes** by sequestering lymphocytes in lymphoid tissues (`PMID:25948069`, `24611843`, `43067424`), creating severe immunosuppression and infection risks alongside S1PR1-class bradycardia/AV conduction liabilities (`PMID:40438602`).

## 3. Audit Conclusion
- `13 nM` S1PR1-driven systemic T-cell lymphopenia/immunosuppression, `ALogP 7.17`, zero human PK, and zero `CD38` potency enforce `PK_SAFETY_BLOCK`.