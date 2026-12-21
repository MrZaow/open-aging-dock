<!-- task_key=pk_cmax_audit:cd38_CHEMBL125343 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `cd38_CHEMBL125343` (`CHEMBL125343`)

- **Target**: `cd38` | **Source**: `ChEMBL37 · MacBook-Air-de-Robin` (Phase: `Catalog`)
- **Verdict**: **`PK_LOW_EXPOSURE`**
- **PubChem CID**: `44351048` | **Synonyms**: `CHEMBL125343`, `BDBM50001388`, `7,7-dimethyl-1-[3-phenylspiro[1H-indene-1,4''-(hexahydropyridine)]-1-ylsulfonylmethyl]-(1S,4R)-bicyclo[2.2.1]heptan-2-one`

### 1. Human Clinical Trials, Regulatory & PK Data
- **ClinicalTrials.gov v2**: `0` registered trials for `CHEMBL125343` (or synonyms).
- **OpenFDA**: `0` approved drug labels or NDA/ANDA entries.
- **EuropePMC**: `0` direct hits for `CHEMBL125343` string; ChEMBL-linked literature reviewed via PMID:1331449.
- **Human PK / Exposure**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`). 0 human clinical trials, 0 OpenFDA labels, 0 human PK/Cmax/fu/%F; 1 Ro5 violation (ALogP 5.19).

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `475.65` Da | **ALogP**: `5.19` | **TPSA**: `54.45` A^2
- **HBD**: `0` | **HBA**: `3` | **RotB**: `4`
- **Ro5 Violations**: `1` | **QED**: `0.6115`
- **PAINS Alerts**: `0` (`[]`) | **Brenk Alerts**: `0` (`[]`)

### 3. ChEMBL & PubChem Bioactivity / Off-Target Evidence
- **ChEMBL Bioactivities** (3 records):
- `CHEMBL760423` -> `CHEMBL3996` (Oxytocin receptor [Rattus norvegicus]): **IC50 > 10000.0 nM** (`CHEMBL1125325` (PMID:1331449)) — Half-maximal inhibition of binding of [3H]oxytocin to OT receptor in rat uterine tissue
- `CHEMBL812859` -> `CHEMBL2096622` (Vasopressin receptor [Rattus norvegicus]): **IC50 > 100000.0 nM** (`CHEMBL1125325` (PMID:1331449)) — Half-maximal inhibition of binding of [3H]vasopressin to vasopressin receptor 1 in rat liver
- `CHEMBL817093` -> `CHEMBL2096622` (Vasopressin receptor [Rattus norvegicus]): **IC50 > 100000.0 nM** (`CHEMBL1125325` (PMID:1331449)) — Half-maximal inhibition of binding of [3H]- vasopressin to the vasopressin receptor 2 in rat kidney
- **PubChem BioAssays** (7 records: Active=0, Inactive=0, Unspecified/Inconclusive=7).

### 4. Linked Primary Literature
- `CHEMBL1125325` (PMID:1331449, DOI `10.1021/jm00099a020`, J Med Chem 1992): Orally active, nonpeptide oxytocin antagonists.

### 5. PK/Safety Synthesis
- PAINS=0, Brenk=0; all tested off-target assays inactive.
- Docking consensus score `-11.672 kcal/mol` (`max_tanimoto=0.129`) remains unvalidated for systemic human exposure; verdict **`PK_LOW_EXPOSURE`**.