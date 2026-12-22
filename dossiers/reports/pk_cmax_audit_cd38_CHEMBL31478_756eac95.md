<!-- task_key=pk_cmax_audit:cd38_CHEMBL31478 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `cd38_CHEMBL31478` (`CHEMBL31478`)

- **Target**: `cd38` | **Source**: `ChEMBL37 · MacBook-Air-de-Robin` (Phase: `Catalog`)
- **Verdict**: **`PK_LOW_EXPOSURE`**
- **PubChem CID**: `44279363` | **Synonyms**: `CHEMBL31478`

### 1. Human Clinical Trials, Regulatory & PK Data
- **ClinicalTrials.gov v2**: `0` registered trials for `CHEMBL31478` (or synonyms).
- **OpenFDA**: `0` approved drug labels or NDA/ANDA entries.
- **EuropePMC**: `0` direct hits for `CHEMBL31478` string; ChEMBL-linked literature reviewed via PMID:11378363.
- **Human PK / Exposure**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`). 0 human clinical trials, 0 OpenFDA labels, 0 human PK/Cmax/fu/%F.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `350.47` Da | **ALogP**: `4.01` | **TPSA**: `41.49` A^2
- **HBD**: `0` | **HBA**: `5` | **RotB**: `2`
- **Ro5 Violations**: `0` | **QED**: `0.8184`
- **PAINS Alerts**: `0` (`[]`) | **Brenk Alerts**: `0` (`[]`)

### 3. ChEMBL & PubChem Bioactivity / Off-Target Evidence
- **ChEMBL Bioactivities** (3 records):
- `CHEMBL760702` -> `CHEMBL369` (Cavia porcellus [Cavia porcellus]): **IC50 not calculable** (`CHEMBL1134079` (PMID:11378363)) — In vitro for the antiplatelet activity against guinea pig platelet rich plasma aggregated by collagen; Not calculable because maximum inhibition of aggregati...
- `CHEMBL760547` -> `CHEMBL369` (Cavia porcellus [Cavia porcellus]): **IC50 not calculable** (`CHEMBL1134079` (PMID:11378363)) — In vitro antiplatelet activity against guinea pig platelet rich plasma aggregated by ADP; Not calculable because maximum inhibition of aggregation is lower t...
- `CHEMBL760546` -> `CHEMBL369` (Cavia porcellus [Cavia porcellus]): **IC50 not calculable** (`CHEMBL1134079` (PMID:11378363)) — In vitro antiplatelet activity against guinea pig platelet rich plasma aggregated by AA; Not calculable because maximum inhibition of aggregation is lower th...
- **PubChem BioAssays** (3 records: Active=0, Inactive=0, Unspecified/Inconclusive=3).

### 4. Linked Primary Literature
- `CHEMBL1134079` (PMID:11378363, DOI `10.1016/s0960-894x(01)00221-9`, Bioorg Med Chem Lett 2001): Synthesis and pharmacological evaluation of 2,5-cycloamino-5H-[1]benzopyrano[4,3-d]pyrimidines endowed with in vitro antiplatelet activity.

### 5. PK/Safety Synthesis
- PAINS=0, Brenk=0; no active off-target liabilities reported.
- Docking consensus score `-10.761 kcal/mol` (`max_tanimoto=0.1486`) remains unvalidated for systemic human exposure; verdict **`PK_LOW_EXPOSURE`**.