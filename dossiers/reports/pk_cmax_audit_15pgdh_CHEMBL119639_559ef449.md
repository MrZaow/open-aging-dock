<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL119639 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `15pgdh_CHEMBL119639` (`CHEMBL119639`)

- **Target**: `15pgdh` | **Source**: `ChEMBL37 · MacBook-Air-de-Robin` (Phase: `Catalog`)
- **Verdict**: **`PK_SAFETY_BLOCK`**
- **PubChem CID**: `136056105` | **Synonyms**: `SCHEMBL7326059`, `BDBM50283430`, `(3,3-Diphenyl-propyl)-(3aS,7aS)-3a,4,5,6,7,7a-hexahydro-1H-benzoimidazol-2-yl-amine`

### 1. Human Clinical Trials, Regulatory & PK Data
- **ClinicalTrials.gov v2**: `0` registered trials for `CHEMBL119639` (or synonyms).
- **OpenFDA**: `0` approved drug labels or NDA/ANDA entries.
- **EuropePMC**: `0` direct hits for `CHEMBL119639` string; ChEMBL-linked literature reviewed via no linked PMID.
- **Human PK / Exposure**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`). 0 human clinical trials, 0 OpenFDA labels, 0 human PK/Cmax/fu/%F.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `333.48` Da | **ALogP**: `4.07` | **TPSA**: `36.42` A^2
- **HBD**: `2` | **HBA**: `3` | **RotB**: `5`
- **Ro5 Violations**: `0` | **QED**: `0.8652`
- **PAINS Alerts**: `0` (`[]`) | **Brenk Alerts**: `0` (`[]`)

### 3. ChEMBL & PubChem Bioactivity / Off-Target Evidence
- **ChEMBL Bioactivities** (2 records):
- `CHEMBL700066` -> `CHEMBL612545` (Unchecked): **Kd = 131.83 nM**, pChEMBL=6.88 (`CHEMBL1159134`) — Calcium channel-blocking effect was assessed in potassium ion depolarized guinea pig ileum strips by recording the contractile responses produced by varying ...
- `CHEMBL654396` -> `CHEMBL3762` (Voltage-dependent L-type calcium channel subunit alpha-1C [Rattus norvegicus]): **IC50 > 1000.0 nM** (`CHEMBL1159134`) — Binding of [3H]nitrendipine to calcium channel in rat heart membranes was determined
- **PubChem BioAssays** (0 records: Active=0, Inactive=0, Unspecified/Inconclusive=0).

### 4. Linked Primary Literature
- `CHEMBL1159134` (PMID:N/A, DOI `10.1016/S0960-894X(01)80143-8`, Bioorg Med Chem Lett 1994): Heterocyclic guanidines as calcium antagonists

### 5. PK/Safety Synthesis
- Potent sub-uM calcium channel block (Kd=131.83 nM in CHEMBL700066; rat heart L-type IC50>1000 nM in CHEMBL654396).
- Docking consensus score `-11.29 kcal/mol` (`max_tanimoto=0.1644`) remains unvalidated for systemic human exposure; verdict **`PK_SAFETY_BLOCK`**.