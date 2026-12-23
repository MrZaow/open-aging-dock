<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL123458 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL123458 (`15pgdh_CHEMBL123458`)

### 1. Clinical & Human PK Coverage
- **ChEMBL Molecule Status:** `max_phase = null`, `oral = false`, `withdrawn_flag = false`, `pref_name = null` (`CHEMBL123458`).
- **ClinicalTrials.gov v2:** 0 matching clinical trials.
- **OpenFDA Drug Labels:** 0 matching approved/OTC drug labels for `CHEMBL123458`.
- **Human PK Parameters:** 0 human PK records (Cmax = N/A, fu = N/A, oral %F = N/A, t1/2 = N/A).
- **PubChem PUG-REST:** CID 15617861 (`InChIKey`: `BUMNBIOTNUDKBB-UHFFFAOYSA-N`).

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / MW:** `C17H12Cl2O` | `MW = 303.19 g/mol`
- **Lipophilicity & Polarity:** `ALogP = 5.44` | `TPSA = 20.23 A^2`
- **H-Bonding & Flexibility:** `HBD = 1` | `HBA = 1` | `RotB = 2`
- **Drug-Likeness:** `Ro5 violations = 1` | `QED = 0.6678`
- **PAINS / Brenk Alerts:** PAINS: None (0) | Brenk: None (0)

### 3. Preclinical Bioactivity, Off-Target & ADMET Evidence
- **Potent Off-Target & Pathway Liability:** ChEMBL records potent inhibition of rat RBL-1 5-lipoxygenase (`CHEMBL312`) with `IC50 = 180.0 nM` (`pChEMBL = 6.75`, `CHEMBL1124955`, `PMID:2104936`; also `CHEMBL3044746`) and `58.0%` inhibition of mouse arachidonic acid ear edema (`CHEMBL375`) at 100 ug/ear. Beyond sub-micromolar 5-LOX off-target potency, blocking 5-LOX shunts arachidonate into COX/prostaglandin synthesis, elevating PGE2 and confounding 15-PGDH pharmacology.
- **Physicochemical & PK Gap:** High lipophilicity (`ALogP = 5.44`, 1 Ro5 violation) and low `TPSA = 20.23 A^2`; zero human PK/Cmax/fu/%F data.

### 4. Verdict Rationale
- **Assigned Verdict:** `PK_SAFETY_BLOCK` (target `15pgdh`, docking consensus `-10.123 kcal/mol`).