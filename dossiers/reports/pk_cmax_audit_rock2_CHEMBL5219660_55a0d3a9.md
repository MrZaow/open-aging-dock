<!-- task_key=pk_cmax_audit:rock2_CHEMBL5219660 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: JT-001 -> ROCK2 (`rock2_CHEMBL5219660`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Identity Disambiguation & Absence of Human PK
- **Code-Name Collision (`JT001` vs `VV116`)**: The input SMILES (`CHEMBL5219660`, `6,7-dihydro-5H-pyrazolo[5,1-b][1,3]oxazine-3-sulfonylurea`, `MW 402.48`) corresponds to the **preclinical NLRP3 inflammasome inhibitor JT001** (`PMID:37308266`; PubChem `NLRP3-IN-19`), NOT the SARS-CoV-2 nucleoside prodrug **deuremidevir hydrobromide (`VV116` / `Mindvy`)**, which independently uses the code `JT001` in COVID-19 trials (`NCT05582629`, `NCT06093230`, `PMID:35296780`, `PMID:42928460`). ChEMBL's `max_phase=3.0` and `drug_indication` links (`NCT05582629`, `NCT05242042`, `NCT05101135`) arise from this `JT-001` synonym collision (`oral=false`, `first_approval=None`).
- **Clinical Trials & OpenFDA**: OpenFDA label search for `JT-001` / `Jt001` returned `not_found_or_404`. ClinicalTrials.gov search for `JT001 AND NLRP3` returned `0` studies (`all 12 JT-001 CT.gov hits` belong to `VV116`/SGLT2 trials).
- **Preclinical-Only PK**: In `PMID:37308266`, oral JT001 inhibited peritoneal IL-1β in mice and attenuated hepatic inflammation/fibrosis in Muckle-Wells and NASH murine models at plasma concentrations matching mouse whole-blood potency. **Human clinical dose, `%F`, total & unbound `Cmax`, `fu`, `t1/2`, and human CSF/BBB PK are completely absent** (`MW 402.48`, `ALogP 2.15`, `PSA 102.32 Å²`, `HBD 2`).

## 2. ChEMBL Properties, Targets, and Safety Signals
- **ChEMBL (`CHEMBL5219660`)**: `max_phase=3.0` (artifact of `JT001` collision), `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.82`.
- **Targets vs. ROCK2**: Inhibits **NLRP3 (`CHEMBL1741208`)** at **`IC50 = 63.0 nM`** (`pChEMBL = 7.20`); hepatocyte cytotoxicity `IC50 > 100,000 nM`; `KCNH2` (`hERG`) inhibition `4.1%–9.7%`. Across `40` ChEMBL records, **zero experimental ROCK2 bioactivity** exists (docking `-10.389 kcal/mol`, `md_verdict: null`).

## 3. Audit Conclusion
- Without any verified human dosing or human plasma/unbound `Cmax` for the NLRP3 inhibitor `CHEMBL5219660` (and with zero ROCK2 potency data), clinical exposure cannot be established (`PK_LOW_EXPOSURE`).