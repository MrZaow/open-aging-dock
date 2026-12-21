<!-- task_key=pk_cmax_audit:rock2_CHEMBL1742436 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Seganserin -> ROCK2 (`rock2_CHEMBL1742436`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Status & Regulatory**: Historical Janssen 5-HT2 receptor antagonist (`R-56413`, `CHEMBL1742436`, `max_phase=2.0`, `oral=false`, `first_approval=None`). Unapproved (`OpenFDA` `404`, `0` FAERS, **`0` CT.gov trials**, `0` ChEMBL clinical indications).
- **Human PD vs. Missing PK**: Two clinical sleep-EEG papers (`PMID:2576000` in 1989; reviewed in `PMID:20467592` and `PMID:8734905`) demonstrated that seganserin increases human nighttime slow-wave sleep (SWS) and NREM delta/theta EEG power (`PMID:2576000`), confirming human CNS engagement. However, **exact human doses (`mg`), `%F`, total/unbound `Cmax`, `AUC`, `t1/2`, and plasma protein binding `%` (`fu`) were completely absent** from all retrieved EuropePMC abstracts (`16` title/abstract hits for `seganserin`/`R 56413`), ChEMBL, and CT.gov.
- **BBB / Physicochemical Profile**: `MW 471.55`, **`ALogP 5.42`**, **`PSA 37.61 Å²`**, `HBD 0`, `1` Ro5 violation (`ALogP > 5`), `QED 0.39`. High lipophilicity and low PSA explain central SWS activity, while `ALogP 5.42` predicts extensive plasma/brain protein binding (low `fu`). Zero human CSF measurements exist.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL1742436`)**: `black_box_warning=0`, `withdrawn_flag=false`, **`0` experimental bioactivity records (`total_pchembl_activities = 0`)**.
- **Pharmacology vs. ROCK2**: Central **5-HT2A/2C** antagonist (`PMID:2576000`, `PMID:20467592`) with weaker competitive **α1-adrenoceptor** antagonism (`PMID:2872314`, `PMID:3801767`) that lowered blood pressure in anesthetized rats at `1–3 mg/kg` (`PMID:3801767`, `PMID:2993926`). Zero experimental `ROCK2` bioactivity in ChEMBL; docking `-10.53 kcal/mol`.
- **Safety**: No human clinical safety trials or toxicity warnings were retrieved, though development was abandoned decades ago and α1/5-HT2 blockade carries hypotensive/sedative liabilities.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` CT.gov trials.
- **Conclusion**: Complete lack of quantitative human PK (`%F`, `Cmax`, `fu`, `t1/2`, dose) across all four live APIs, high lipophilicity (`ALogP 5.42`), abandoned development, and zero experimental `ROCK2` potency compel `PK_LOW_EXPOSURE`.