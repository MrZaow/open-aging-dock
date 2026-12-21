<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL113750 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `15pgdh_CHEMBL113750` (`CHEMBL113750`)

- **Target**: `15pgdh` | **Source**: `ChEMBL37 · MacBook-Air-de-Robin` (Phase: `Catalog`)
- **Verdict**: **`PK_LOW_EXPOSURE`**
- **PubChem CID**: `10640029` | **Synonyms**: `CHEMBL113750`, `BDBM50091638`, `5-[3-(4-Benzyl-piperidin-1-yl)-prop-1-ynyl]-1H-indole`

### 1. Human Clinical Trials, Regulatory & PK Data
- **ClinicalTrials.gov v2**: `0` registered trials for `CHEMBL113750` (or synonyms).
- **OpenFDA**: `0` approved drug labels or NDA/ANDA entries.
- **EuropePMC**: `0` direct hits for `CHEMBL113750` string; ChEMBL-linked literature reviewed via PMID:10978188.
- **Human PK / Exposure**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`). 0 human clinical trials, 0 OpenFDA labels, 0 human PK/Cmax/fu/%F.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `328.46` Da | **ALogP**: `4.47` | **TPSA**: `19.03` A^2
- **HBD**: `1` | **HBA**: `1` | **RotB**: `3`
- **Ro5 Violations**: `0` | **QED**: `0.7027`
- **PAINS Alerts**: `0` (`[]`) | **Brenk Alerts**: `1` (`['triple_bond']`)

### 3. ChEMBL & PubChem Bioactivity / Off-Target Evidence
- **ChEMBL Bioactivities** (3 records):
- `CHEMBL747069` -> `CHEMBL2015` (Glutamate receptor ionotropic, NMDA 1 [Homo sapiens]): **IC50 > 100000.0 nM** (`CHEMBL1133639` (PMID:10978188)) — Concentration required for 50% Inhibition of responses at cloned NR1A/2A NMDA expressed in Xenopus oocytes
- `CHEMBL747072` -> `CHEMBL2015` (Glutamate receptor ionotropic, NMDA 1 [Homo sapiens]): **IC50 = 15000.0 nM**, pChEMBL=4.82 (`CHEMBL1133639` (PMID:10978188)) — Concentration required for 50% Inhibition of responses at cloned NR1A/2AB NMDA expressed in Xenopus oocytes
- `CHEMBL747075` -> `CHEMBL2015` (Glutamate receptor ionotropic, NMDA 1 [Homo sapiens]): **IC50 > 100000.0 nM** (`CHEMBL1133639` (PMID:10978188)) — Concentration required for 50% Inhibition of responses at cloned NR1A/2C NMDA expressed in Xenopus oocytes
- **PubChem BioAssays** (4 records: Active=1, Inactive=0, Unspecified/Inconclusive=3).

### 4. Linked Primary Literature
- `CHEMBL1133639` (PMID:10978188, DOI `10.1021/jm000023o`, J Med Chem 2000): Subtype-selective N-methyl-D-aspartate receptor antagonists: synthesis and biological evaluation of 1-(heteroarylalkynyl)-4-benzylpiperidines.

### 5. PK/Safety Synthesis
- PAINS=0, Brenk=1 (triple_bond); low TPSA (19.03 A^2) with ALogP 4.47 warrants CYP/CNS off-target profiling.
- Docking consensus score `-10.968 kcal/mol` (`max_tanimoto=0.1519`) remains unvalidated for systemic human exposure; verdict **`PK_LOW_EXPOSURE`**.