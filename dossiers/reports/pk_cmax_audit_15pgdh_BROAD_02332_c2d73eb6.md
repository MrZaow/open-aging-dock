<!-- task_key=pk_cmax_audit:15pgdh_BROAD_02332 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — JNJ-16259685 (`15pgdh_BROAD_02332`)

### 1. Verdict & Rationale
**Verdict: `PK_LOW_EXPOSURE`**
JNJ-16259685 (`CHEMBL254574`; stereochemical/parent ChEMBL entry `CHEMBL174588`) is a preclinical CNS tool compound (`CT=0`, `OpenFDA=0`) lacking any human PK data. Despite `STABLE_BINDER` MD behavior on 15-PGDH (`-10.123 kcal/mol`, `RMSD 2.294 Å`), preclinical ADMET reveals **ultra-rapid systemic clearance and a 19-minute half-life**, preventing sustained peripheral exposure.

### 2. Live API Evidence
- **ChEMBL (`CHEMBL254574` / `CHEMBL174588`)**: `MW 325.41`, `ALogP 3.95`, `PSA 48.42 Å²`, `HBD 0`, `HBA 4`, `Ro5=0`. Potency (`CHEMBL1144351`, `PMID:15771457`; `CHEMBL1141458`, `PMID:17489573`): `human mGluR1 IC50 = 0.55–1.21 nM`, `rat mGluR1 IC50 = 3.0–45.0 nM`. Rat IV PK (`2.5 mg/kg`, `CHEMBL1144351`): **`T1/2 = 0.32 hr`**, **`CL = 91.67 mL/min/kg`**, plus human liver microsome metabolic instability (`73–77 nM` entry). **0 15-PGDH assays**.
- **ClinicalTrials.gov v2**: `0` trials.
- **EuropePMC**: `PMID:15555631` (2004) reports `mGlu1a Ki = 0.34 nM` and central receptor occupancy `ED50 = 0.014–0.040 mg/kg` s.c. `PMID:21122808` (2011) documents profound rotarod motor-learning and motivational impairment at `0.3 mg/kg`. No human PK data published.
- **OpenFDA**: 0 drug labels, 0 FAERS events.

### 3. Target Engagement & Safety Window
Ultra-short preclinical `T1/2` (`0.32 h`), high clearance (`91.67 mL/min/kg`), absent human PK, and sub-nanomolar CNS mGluR1 motor/motivational liabilities preclude achieving systemic 15-PGDH coverage.