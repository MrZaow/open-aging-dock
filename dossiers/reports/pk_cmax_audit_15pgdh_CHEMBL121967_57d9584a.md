<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL121967 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `15pgdh_CHEMBL121967` (`CHEMBL121967`)

- **Target**: `15pgdh` | **Source**: `ChEMBL37 · MacBook-Air-de-Robin` (Phase: `Catalog`)
- **Verdict**: **`PK_LOW_EXPOSURE`**
- **PubChem CID**: `10568740` | **Synonyms**: `CHEMBL121967`, `SCHEMBL8435196`, `BDBM50080807`, `7-(4-Benzyl-piperazin-1-ylmethyl)-chromen-2-one`

### 1. Human Clinical Trials, Regulatory & PK Data
- **ClinicalTrials.gov v2**: `0` registered trials for `CHEMBL121967` (or synonyms).
- **OpenFDA**: `0` approved drug labels or NDA/ANDA entries.
- **EuropePMC**: `0` direct hits for `CHEMBL121967` string; ChEMBL-linked literature reviewed via PMID:10479303.
- **Human PK / Exposure**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`). 0 human clinical trials, 0 OpenFDA labels, 0 human PK/Cmax/fu/%F.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `334.42` Da | **ALogP**: `3.11` | **TPSA**: `36.69` A^2
- **HBD**: `0` | **HBA**: `4` | **RotB**: `4`
- **Ro5 Violations**: `0` | **QED**: `0.6871`
- **PAINS Alerts**: `0` (`[]`) | **Brenk Alerts**: `1` (`['cumarine']`)

### 3. ChEMBL & PubChem Bioactivity / Off-Target Evidence
- **ChEMBL Bioactivities** (1 records):
- `CHEMBL671240` -> `CHEMBL219` (D(4) dopamine receptor [Homo sapiens]): **Ki = 2700.0 nM**, pChEMBL=5.57 (`CHEMBL1132384` (PMID:10479303)) — Binding affinity using [3H]spiperone displacement from cloned human Dopamine receptor D4.2 expressed in CHO-K1 cells
- **PubChem BioAssays** (1 records: Active=1, Inactive=0, Unspecified/Inconclusive=0).

### 4. Linked Primary Literature
- `CHEMBL1132384` (PMID:10479303, DOI `10.1021/jm990266k`, J Med Chem 1999): Design, synthesis, and evaluation of chromen-2-ones as potent and selective human dopamine D4 antagonists.

### 5. PK/Safety Synthesis
- PAINS=0, Brenk=1 (cumarine); micromolar D4.2 off-target (2.7 uM) and coumarin CYP metabolism require profiling.
- Docking consensus score `-10.765 kcal/mol` (`max_tanimoto=0.194`) remains unvalidated for systemic human exposure; verdict **`PK_LOW_EXPOSURE`**.