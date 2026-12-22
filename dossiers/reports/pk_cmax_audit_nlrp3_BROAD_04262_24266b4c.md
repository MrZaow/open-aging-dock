<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04262 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — TC-I-2014 (`nlrp3_BROAD_04262`)

### 1. Verdict & Rationale
**Verdict: `PK_LOW_EXPOSURE`**
TC-I-2014 (`CHEMBL1650511`) is an unapproved preclinical TRPM8 antagonist (`CT=0`, `OpenFDA=0`) with **no human PK data** and unverified NLRP3 MD stability (`consensus -10.529 kcal/mol`, `md_verdict=null`). Extreme lipophilicity (`ALogP 7.09`) implies low unbound free exposure even at high rat total `Cmax`, while sub-nanomolar TRPM8 inhibition and `10–16 µM` CYP2C9/hERG liabilities block dose escalation.

### 2. Live API Evidence
- **ChEMBL (`CHEMBL1650511`)**: `MW 467.41`, **`ALogP 7.09`**, `PSA 50.27 Å²`, `HBD 1`, `HBA 3`, `Ro5=1`. Potency (`CHEMBL1649073`, `PMID:21128593`; `CHEMBL5252528`, `PMID:27437828`): `human TRPM8 IC50 = 0.413 nM` (cold) and `0.8–3.0 nM` (Ca2+); `rat IC50 = 4.0 nM`; `canine IC50 = 0.8 nM`. ADMET (`CHEMBL1649073`): HLM `92%`, rat `79%`, dog `59%` remaining at 10 min; rat `10 mg/kg PO` `F = 96%`, `Cmax = 2699.99 nM`; **`CYP2C9 IC50 = 10,000 nM`**; **`KCNH2 (hERG) IC50 = 16,000 nM`**. **0 NLRP3 assays**.
- **ClinicalTrials.gov v2**: `0` trials.
- **EuropePMC**: Characterized in preclinical pain/TRPM8 papers (`PMID:21128593`, `PMID:27437828`, `PMID:34445208`), with zero human PK studies.
- **OpenFDA**: 0 drug labels, 0 FAERS events.

### 3. Target Engagement & Safety Window
No human PK, very low predicted unbound fraction (`ALogP 7.09`), `0.41 nM` TRPM8 blockade, and `10–16 µM` CYP2C9/hERG liabilities preclude selective NLRP3 coverage.