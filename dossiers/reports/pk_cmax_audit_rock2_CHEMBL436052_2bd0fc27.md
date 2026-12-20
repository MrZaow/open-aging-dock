<!-- task_key=pk_cmax_audit:rock2_CHEMBL436052 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Axamozide -> ROCK2 (`rock2_CHEMBL436052`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Regulatory & Clinical Status**: Unapproved, dormant 1980s benzimidazolone neuroleptic (`ChEMBL max_phase = 2.0`, `oral=false`, `parenteral=false`, `first_approval=None`; `OpenFDA` not found; `ClinicalTrials.gov` `0` studies).
- **Human PK Gaps**: Zero human pharmacokinetic publications exist in EuropePMC (`0` hits for `"Axamozide"` / `"Axamozida"`). Consequently, human clinical dose, `%F`, total and unbound `Cmax`, `t1/2`, `Vd`, and `fu` are completely unestablished. ChEMBL records only `1987` preclinical *J Med Chem* data (`PMID:2883318`, `CHEMBL1123926`: mouse `ED50 = 0.09–0.21 mg/kg`, rat `ED50 > 40.0 mg/kg`).
- **BBB Penetration**: Physicochemical properties (`MW 399.88`, `ALogP 3.46`, `PSA 59.49 Å²`, `HBD 1`, `HBA 5`, `0` Ro5 violations, `QED 0.73`) are consistent with passive CNS penetration required for central D2 neuroleptic activity, but human CSF/brain data are absent.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL436052`)**: `black_box_warning=0`, `withdrawn_flag=false`, `0` ChEMBL structural alerts, `5` total bioactivity records.
- **Primary Target vs. ROCK2**: Confirmed potent **D(2) dopamine receptor (`CHEMBL3998`) antagonist (`Ki = 30.0 nM`, `pChEMBL = 7.52`, `PMID:2883318`)**. Zero experimental `ROCK2` or `hERG` bioactivity records exist in ChEMBL.
- **Safety Blockers**: The benzimidazolone-piperidinyl-benzodioxan D2 antagonist scaffold carries neuroleptic class liabilities—extrapyramidal symptoms (EPS), tardive dyskinesia, neuroleptic malignant syndrome, orthostatic hypotension, and increased mortality in elderly dementia patients—while lacking any human safety or PK dataset.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` total trials, `0` aging trials.
- **Conclusion**: Complete absence of human PK (`Cmax`/`%F`/`fu`), `oral=false` metadata, and `30.0 nM` dopamine D2 neuroleptic off-target pharmacology mandate `PK_SAFETY_BLOCK`.