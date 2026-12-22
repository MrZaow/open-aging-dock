<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL15001 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `15pgdh_CHEMBL15001` (`CHEMBL15001`)

- **Target**: `15pgdh` | **Source**: `ChEMBL37` (Phase: `Catalog`)
- **Verdict**: **`PK_LOW_EXPOSURE`**
- **PubChem CID**: `54681225` | **Synonyms**: `CHEMBL15001`, `SCHEMBL6964536`, `WMSBSVNHGFBMSQ-UHFFFAOYSA-N`, `BDBM50287037`, `3-(3-Methylbenzylthio)-4-hydroxy-6-phenylpyran-2-one`, `4-hydroxy-3-(m-tolylmethylsulfanyl)-6-phenyl-pyran-2-one`

### 1. Human Clinical Trials, Regulatory & PK Data
- **ClinicalTrials.gov v2**: `0` registered trials for `CHEMBL15001` (or synonyms).
- **OpenFDA**: `0` approved drug labels or NDA/ANDA entries.
- **EuropePMC**: `0` direct hits for `CHEMBL15001` string; ChEMBL-linked literature reviewed via no linked PMID.
- **Human PK / Exposure**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`). 0 human clinical trials, 0 OpenFDA labels, 0 human PK/Cmax/fu/%F.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `324.4` Da | **ALogP**: `4.61` | **TPSA**: `50.44` A^2
- **HBD**: `1` | **HBA**: `4` | **RotB**: `4`
- **Ro5 Violations**: `0` | **QED**: `0.7119`
- **PAINS Alerts**: `0` (`[]`) | **Brenk Alerts**: `0` (`[]`)

### 3. ChEMBL & PubChem Bioactivity / Off-Target Evidence
- **ChEMBL Bioactivities** (1 records):
- `CHEMBL763239` -> `CHEMBL243` (Human immunodeficiency virus type 1 protease [Human immunodeficiency virus 1]): **IC50 = 8540.0 nM**, pChEMBL=5.07 (`CHEMBL1149949`) — In vitro inhibitory activity against HIV-1 protease(PR).
- **PubChem BioAssays** (3 records: Active=1, Inactive=0, Unspecified/Inconclusive=2).

### 4. Linked Primary Literature
- `CHEMBL1149949` (PMID:N/A, DOI `10.1016/0960-894X(96)00185-0`, Bioorg Med Chem Lett 1996): Nonpeptidic HIV protease inhibitors: 3-(S-benzyl substituted)-4-hydroxy-6-(phenyl substituted)-2H-pyran-2-one with an inverse mode of binding

### 5. PK/Safety Synthesis
- PAINS=0, Brenk=0; 8.54 uM viral protease hit only, no human off-targets reported.
- Docking consensus score `-10.479 kcal/mol` (`max_tanimoto=0.2083`) remains unvalidated for systemic human exposure; verdict **`PK_LOW_EXPOSURE`**.