<!-- task_key=pk_cmax_audit:cd38_BROAD_04262 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — TC-I-2014 (`cd38_BROAD_04262`)

### 1. Verdict & Rationale
**Verdict: `PK_LOW_EXPOSURE`**
TC-I-2014 (`CHEMBL1650511`) is a preclinical benzimidazole TRPM8 ion-channel antagonist (`CT=0`, `OpenFDA=0`) with **no human PK data**. Although rat oral bioavailability is high (`F=96%`), extreme lipophilicity (`ALogP 7.09`) severely restricts unbound free fraction (`fu`), sub-nanomolar TRPM8 blockade (`IC50 0.41 nM`) occurs far below micromolar levels, `hERG`/`CYP2C9` liabilities emerge at `10–16 µM`, and CD38 MD is unstable (`MARGINAL_BINDER`, `RMSD 3.094 Å`).

### 2. Live API Evidence
- **ChEMBL (`CHEMBL1650511`)**: `MW 467.41`, **`ALogP 7.09`**, `PSA 50.27 Å²`, `HBD 1`, `HBA 3`, `Ro5=1`. Potency (`CHEMBL1649073`, `PMID:21128593`; `CHEMBL5252528`, `PMID:27437828`): `human TRPM8 IC50 = 0.413 nM` (cold) and `0.8–3.0 nM` (Ca2+); `rat IC50 = 4.0 nM`; `canine IC50 = 0.8 nM`. ADMET (`CHEMBL1649073`): HLM stability `92%` (10 min), rat `79%`, dog `59%`; rat `10 mg/kg PO` `F = 96%`, `Cmax = 2699.99 nM`; **`CYP2C9 IC50 = 10,000 nM`**; **`KCNH2 (hERG) IC50 = 16,000 nM`** (`CYP3A4 > 10 µM`). **0 CD38 assays**.
- **ClinicalTrials.gov v2**: `0` trials.
- **EuropePMC**: Preclinical cold-allodynia/pain TRPM8 pharmacology (`PMID:21128593`, `PMID:27437828`, `PMID:34445208`), with zero human PK.
- **OpenFDA**: 0 drug labels, 0 FAERS events.

### 3. Target Engagement & Safety Window
Absent human PK, high `ALogP` (`7.09`) limiting free drug, `0.41 nM` TRPM8 thermoregulatory blockade, `10–16 µM` CYP2C9/hERG ceilings, and `3.094 Å` CD38 RMSD prevent viable CD38 exposure.