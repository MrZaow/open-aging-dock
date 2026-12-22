<!-- task_key=pk_cmax_audit:cd38_CHEMBL59397 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `cd38_CHEMBL59397` (`CHEMBL59397`)

- **Target**: `cd38` | **Source**: `ChEMBL37 · MacBook-Air-de-Robin` (Phase: `Catalog`)
- **Verdict**: **`PK_LOW_EXPOSURE`**
- **PubChem CID**: `14969530` | **Synonyms**: `CHEMBL59397`, `SCHEMBL27302473`, `BDBM50045159`, `4-[4-(2-Oxo-3,4-dihydro-2H-quinolin-1-yl)-piperidine-1-carbonyl]-benzamide`

### 1. Human Clinical Trials, Regulatory & PK Data
- **ClinicalTrials.gov v2**: `0` registered trials for `CHEMBL59397` (or synonyms).
- **OpenFDA**: `0` approved drug labels or NDA/ANDA entries.
- **EuropePMC**: `0` direct hits for `CHEMBL59397` string; ChEMBL-linked literature reviewed via PMID:8393113.
- **Human PK / Exposure**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`). 0 human clinical trials, 0 OpenFDA labels, 0 human PK/Cmax/fu/%F.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `377.44` Da | **ALogP**: `2.37` | **TPSA**: `83.71` A^2
- **HBD**: `1` | **HBA**: `3` | **RotB**: `3`
- **Ro5 Violations**: `0` | **QED**: `0.8913`
- **PAINS Alerts**: `0` (`[]`) | **Brenk Alerts**: `0` (`[]`)

### 3. ChEMBL & PubChem Bioactivity / Off-Target Evidence
- **ChEMBL Bioactivities** (2 records):
- `CHEMBL821118` -> `CHEMBL2868` (Vasopressin V1a receptor [Rattus norvegicus]): **IC50 = 11000.0 nM**, pChEMBL=4.96 (`CHEMBL1126733` (PMID:8393113)) — Ability to displace [3H]- Arginine Vasopressin (AVP) from its specific binding sites in rat liver (V1 receptor)
- `CHEMBL817092` -> `CHEMBL3766` (Vasopressin V2 receptor [Rattus norvegicus]): **IC50 > 100000.0 nM** (`CHEMBL1126733` (PMID:8393113)) — Ability to displace [3H]- Arginine Vasopressin (AVP) from its specific binding sites in rat liver (V2 receptor)
- **PubChem BioAssays** (2 records: Active=0, Inactive=0, Unspecified/Inconclusive=2).

### 4. Linked Primary Literature
- `CHEMBL1126733` (PMID:8393113, DOI `10.1021/jm00066a010`, J Med Chem 1993): Orally active, nonpeptide vasopressin V1 antagonists. A novel series of 1-(1-substituted 4-piperidyl)-3,4-dihdyro-2(1H)-quinolinone.

### 5. PK/Safety Synthesis
- PAINS=0, Brenk=0; clean Ro5/QED (0.8913) profile with only weak 11 uM V1a binding.
- Docking consensus score `-10.579 kcal/mol` (`max_tanimoto=0.1875`) remains unvalidated for systemic human exposure; verdict **`PK_LOW_EXPOSURE`**.