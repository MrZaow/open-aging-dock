<!-- task_key=pk_cmax_audit:ephx2_CHEMBL117669 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `ephx2_CHEMBL117669` (`CHEMBL117669`)

- **Target**: `ephx2` | **Source**: `ChEMBL37 · MacBook-Air-de-Robin` (Phase: `Catalog`)
- **Verdict**: **`PK_LOW_EXPOSURE`**
- **PubChem CID**: `44343631` | **Synonyms**: `CHEMBL117669`, `BDBM50148364`, `2-{(E)-1-Methyl-3-[4-(3-trifluoromethyl-benzyloxy)-phenyl]-allyl}-[1,2,4]oxadiazolidine-3,5-dione`

### 1. Human Clinical Trials, Regulatory & PK Data
- **ClinicalTrials.gov v2**: `0` registered trials for `CHEMBL117669` (or synonyms).
- **OpenFDA**: `0` approved drug labels or NDA/ANDA entries.
- **EuropePMC**: `0` direct hits for `CHEMBL117669` string; ChEMBL-linked literature reviewed via PMID:15177456.
- **Human PK / Exposure**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`). 0 human clinical trials, 0 OpenFDA labels, 0 human PK/Cmax/fu/%F.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `406.36` Da | **ALogP**: `4.0` | **TPSA**: `77.23` A^2
- **HBD**: `1` | **HBA**: `4` | **RotB**: `6`
- **Ro5 Violations**: `0` | **QED**: `0.6713`
- **PAINS Alerts**: `0` (`[]`) | **Brenk Alerts**: `0` (`[]`)

### 3. ChEMBL & PubChem Bioactivity / Off-Target Evidence
- **ChEMBL Bioactivities** (1 records):
- `CHEMBL812494` -> `CHEMBL1873` (Tissue-type plasminogen activator [Homo sapiens]): **IC50 = 5800.0 nM**, pChEMBL=5.24 (`CHEMBL1147467` (PMID:15177456)) — Inhibitory activity against tissue type plasminogen activator
- **PubChem BioAssays** (1 records: Active=1, Inactive=0, Unspecified/Inconclusive=0).

### 4. Linked Primary Literature
- `CHEMBL1147467` (PMID:15177456, DOI `10.1016/j.bmcl.2004.04.058`, Bioorg Med Chem Lett 2004): Design and synthesis of oxadiazolidinediones as inhibitors of plasminogen activator inhibitor-1.

### 5. PK/Safety Synthesis
- PAINS=0, Brenk=0; micromolar tPA off-target (5.8 uM) and oxadiazolidinedione N-O metabolic stability untested.
- Docking consensus score `-11.181 kcal/mol` (`max_tanimoto=0.1529`) remains unvalidated for systemic human exposure; verdict **`PK_LOW_EXPOSURE`**.