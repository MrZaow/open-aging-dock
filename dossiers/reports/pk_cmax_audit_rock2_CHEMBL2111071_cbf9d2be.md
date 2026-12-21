<!-- task_key=pk_cmax_audit:rock2_CHEMBL2111071 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Seperidol (Clofluperol / R 9298) -> ROCK2 (`rock2_CHEMBL2111071`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Regulatory & Clinical Status**: Unapproved, discontinued 1960s Janssen butyrophenone neuroleptic (`PMID:4972601` [1968]; `ChEMBL max_phase = 2.0`, `oral=false`, `parenteral=false`, `first_approval=None`; `OpenFDA` not found; `ClinicalTrials.gov` `0` studies).
- **Human PK Gaps**: Zero human pharmacokinetic parameters (`dose`, `%F`, `Cmax`, `t1/2`, `fu`) are available in EuropePMC or OpenFDA (`12` preclinical/review hits: `PMID:541776`, `PMID:5818759`, `PMID:6120222`, `PMID:6147806`, `PMID:6166945`, `PMID:6110713`, `PMID:32503821`).
- **BBB Penetration**: Highly lipophilic, low-PSA tertiary amine (**`ALogP = 5.44`**, `1` Ro5 violation, `MW 443.87`, `PSA 40.54 Å²`, `HBD 1`, `QED 0.48`) with documented brain distribution in rodents (`PMID:5818759`, `PMID:6166945`); human CSF PK is absent.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL2111071`)**: `black_box_warning=0`, `withdrawn_flag=false`, **`1` structural alert (`Ketone [MLSMR]`)**, **`0` bioactivity records** (`0` `ROCK2`, `0` `hERG`).
- **Pharmacology & Safety Blockers**: Structurally a trifluoromethyl-chloro analog of haloperidol (`PMID:32503821`, `PMID:6147806`). Preclinical studies confirm high-affinity striatal D2 dopamine and cortical 5-HT2 binding (`PMID:6166945`), α1-adrenoceptor antagonism (`PMID:6280800`), and potent pituitary-adrenal ACTH/corticosterone hyperstimulation (`PMID:6110713`, `PMID:6120222`). Carries severe butyrophenone antipsychotic risks (EPS, tardive dyskinesia, neuroleptic malignant syndrome, QTc prolongation, and elderly dementia mortality).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered CTGov trials, `0` aging trials.
- **Conclusion**: Discontinued `oral=false` butyrophenone neuroleptic with zero human PK, `Ketone` alert, `ALogP 5.44`, and high-risk central D2/5-HT2/α1 pharmacology dictates `PK_SAFETY_BLOCK`.