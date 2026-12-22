<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL17809 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `15pgdh_CHEMBL17809` (`CHEMBL17809`)

- **Target**: `15pgdh` | **Source**: `ChEMBL37` (Phase: `Catalog`)
- **Verdict**: **`PK_LOW_EXPOSURE`**
- **PubChem CID**: `14548131` | **Synonyms**: `CHEMBL17809`

### 1. Human Clinical Trials, Regulatory & PK Data
- **ClinicalTrials.gov v2**: `0` registered trials for `CHEMBL17809` (or synonyms).
- **OpenFDA**: `0` approved drug labels or NDA/ANDA entries.
- **EuropePMC**: `0` direct hits for `CHEMBL17809` string; ChEMBL-linked literature reviewed via PMID:2498516.
- **Human PK / Exposure**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`). 0 human clinical trials, 0 OpenFDA labels, 0 human PK/Cmax/fu/%F.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `382.36` Da | **ALogP**: `4.08` | **TPSA**: `68.29` A^2
- **HBD**: `1` | **HBA**: `4` | **RotB**: `5`
- **Ro5 Violations**: `0` | **QED**: `0.7222`
- **PAINS Alerts**: `0` (`[]`) | **Brenk Alerts**: `0` (`[]`)

### 3. ChEMBL & PubChem Bioactivity / Off-Target Evidence
- **ChEMBL Bioactivities** (1 records):
- `CHEMBL685980` -> `CHEMBL2094254` (Cysteinyl leukotriene receptor [Homo sapiens]): **Inhibition = -3.0 %** (`CHEMBL1124479` (PMID:2498516)) — Inhibition of Leukotriene D4 induced bronchoconstriction when compound was administered intraduodenally at a dose of 25 mg/kg in guinea pig
- **PubChem BioAssays** (2 records: Active=0, Inactive=0, Unspecified/Inconclusive=2).

### 4. Linked Primary Literature
- `CHEMBL1124479` (PMID:2498516, DOI `10.1021/jm00126a006`, J Med Chem 1989): N-[(arylmethoxy)phenyl] and N-[(arylmethoxy)naphthyl] sulfonamides: potent orally active leukotriene D4 antagonists of novel structure.

### 5. PK/Safety Synthesis
- PAINS=0, Brenk=0; no potent off-target liabilities reported.
- Docking consensus score `-10.317 kcal/mol` (`max_tanimoto=0.2432`) remains unvalidated for systemic human exposure; verdict **`PK_LOW_EXPOSURE`**.