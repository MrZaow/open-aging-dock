<!-- task_key=pk_cmax_audit:ephx2_CHEMBL3317853 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `ephx2_CHEMBL3317853` (`CHEMBL3317853`)

- **Target**: `ephx2` | **Source**: `ChEMBL37 · MacBook-Air-de-Robin` (Phase: `Catalog`)
- **Verdict**: **`PK_LOW_EXPOSURE`**
- **PubChem CID**: `49852187` | **Synonyms**: `CHEMBL3317853`, `KUC108593N`, `BDBM50050535`, `KSC-19-197`

### 1. Human Clinical Trials, Regulatory & PK Data
- **ClinicalTrials.gov v2**: `0` registered trials for `CHEMBL3317853` (or synonyms).
- **OpenFDA**: `0` approved drug labels or NDA/ANDA entries.
- **EuropePMC**: `0` direct hits for `CHEMBL3317853` string; ChEMBL-linked literature reviewed via PMID:25017033.
- **Human PK / Exposure**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`). 0 human clinical trials, 0 OpenFDA labels, 0 human PK/Cmax/fu/%F; 1 Ro5 violation (ALogP 5.52).

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `398.38` Da | **ALogP**: `5.52` | **TPSA**: `58.2` A^2
- **HBD**: `2` | **HBA**: `2` | **RotB**: `4`
- **Ro5 Violations**: `1` | **QED**: `0.6081`
- **PAINS Alerts**: `0` (`[]`) | **Brenk Alerts**: `0` (`[]`)

### 3. ChEMBL & PubChem Bioactivity / Off-Target Evidence
- **ChEMBL Bioactivities** (3 records):
- `CHEMBL3367859` -> `CHEMBL2321613` (Potassium channel subfamily K member 3 [Homo sapiens]): **Inhibition = 20.2 %** (`CHEMBL3351482` (PMID:25017033)) — Inhibition of TASK-1 (unknown origin) expressed in CHO cells at 3 uM by thallium flux assay
- `CHEMBL3367860` -> `CHEMBL2321613` (Potassium channel subfamily K member 3 [Homo sapiens]): **IC50 > 3000.0 nM** (`CHEMBL3351482` (PMID:25017033)) — Inhibition of TASK-1 (unknown origin) expressed in CHO cells by thallium flux assay
- `CHEMBL3367861` -> `CHEMBL2321614` (Potassium channel subfamily K member 9 [Homo sapiens]): **IC50 > 30000.0 nM** (`CHEMBL3351482` (PMID:25017033)) — Inhibition of TASK-3 (unknown origin) expressed in CHO cells by thallium flux assay
- **PubChem BioAssays** (14 records: Active=0, Inactive=11, Unspecified/Inconclusive=3).

### 4. Linked Primary Literature
- `CHEMBL3351482` (PMID:25017033, DOI `10.1016/j.bmcl.2014.06.032`, Bioorg Med Chem Lett 2014): Potent and selective inhibitors of the TASK-1 potassium channel through chemical optimization of a bis-amide scaffold.

### 5. PK/Safety Synthesis
- PAINS=0, Brenk=0; no sub-3 uM off-targets identified.
- Docking consensus score `-11.13 kcal/mol` (`max_tanimoto=0.2881`) remains unvalidated for systemic human exposure; verdict **`PK_LOW_EXPOSURE`**.