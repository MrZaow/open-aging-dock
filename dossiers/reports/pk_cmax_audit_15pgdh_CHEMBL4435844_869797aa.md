<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4435844 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `15pgdh_CHEMBL4435844` (`CHEMBL4435844`)

- **Target**: `15pgdh` | **Source**: `ChEMBL37` (Phase: `Catalog`)
- **Verdict**: **`PK_LOW_EXPOSURE`**
- **PubChem CID**: `155511477` | **Synonyms**: `CHEMBL4435844`, `BDBM50506881`

### 1. Human Clinical Trials, Regulatory & PK Data
- **ClinicalTrials.gov v2**: `0` registered trials for `CHEMBL4435844` (or synonyms).
- **OpenFDA**: `0` approved drug labels or NDA/ANDA entries.
- **EuropePMC**: `0` direct hits for `CHEMBL4435844` string; ChEMBL-linked literature reviewed via PMID:30384046.
- **Human PK / Exposure**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`). 0 human clinical trials, 0 OpenFDA labels, 0 human PK/Cmax/fu/%F.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `349.43` Da | **ALogP**: `3.85` | **TPSA**: `42.68` A^2
- **HBD**: `0` | **HBA**: `4` | **RotB**: `4`
- **Ro5 Violations**: `0` | **QED**: `0.6712`
- **PAINS Alerts**: `0` (`[]`) | **Brenk Alerts**: `1` (`['cumarine']`)

### 3. ChEMBL & PubChem Bioactivity / Off-Target Evidence
- **ChEMBL Bioactivities** (3 records):
- `CHEMBL4327488` -> `CHEMBL612545` (Unchecked): **Ratio IC50 > 7.0** (`CHEMBL4325869` (PMID:30384046)) — Selectivity index, ratio of IC50 for MRP1 (unknown origin) expressed in MDCK cells to IC50 for MDR1 (unknown origin) expressed in MDCK cells
- `CHEMBL4327487` -> `CHEMBL3004` (Multidrug resistance-associated protein 1 [Homo sapiens]): **IC50 > 100000.0 nM** (`CHEMBL4325869` (PMID:30384046)) — Inhibition of MRP1 (unknown origin) expressed in MDCK cells assessed as reduction in calcein-AM efflux preincubated for 30 mins followed by calcein-AM additi...
- `CHEMBL4327486` -> `CHEMBL4302` (ATP-dependent translocase ABCB1 [Homo sapiens]): **IC50 = 15000.0 nM**, pChEMBL=4.82 (`CHEMBL4325869` (PMID:30384046)) — Inhibition of MDR1 (unknown origin) expressed in MDCK cells assessed as reduction in calcein-AM efflux preincubated for 30 mins followed by calcein-AM additi...
- **PubChem BioAssays** (3 records: Active=0, Inactive=0, Unspecified/Inconclusive=3).

### 4. Linked Primary Literature
- `CHEMBL4325869` (PMID:30384046, DOI `10.1016/j.ejmech.2018.10.043`, Eur J Med Chem 2019): 1,2,3,4-Tetrahydroisoquinoline/2H-chromen-2-one conjugates as nanomolar P-glycoprotein inhibitors: Molecular determinants for affinity and selectivity over multidrug resistance associated protein 1.

### 5. PK/Safety Synthesis
- PAINS=0, Brenk=1 (cumarine); 15 uM P-gp inhibition and coumarin core require metabolic/efflux profiling.
- Docking consensus score `-10.518 kcal/mol` (`max_tanimoto=0.2667`) remains unvalidated for systemic human exposure; verdict **`PK_LOW_EXPOSURE`**.