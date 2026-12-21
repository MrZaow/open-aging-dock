<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL114536 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `15pgdh_CHEMBL114536` (`CHEMBL114536`)

- **Target**: `15pgdh` | **Source**: `ChEMBL37 · MacBook-Air-de-Robin` (Phase: `Catalog`)
- **Verdict**: **`PK_SAFETY_BLOCK`**
- **PubChem CID**: `10736249` | **Synonyms**: `CHEMBL114536`, `BDBM50091640`, `5-[4-(4-Benzyl-piperidin-1-yl)-but-1-ynyl]-1H-benzotriazole`

### 1. Human Clinical Trials, Regulatory & PK Data
- **ClinicalTrials.gov v2**: `0` registered trials for `CHEMBL114536` (or synonyms).
- **OpenFDA**: `0` approved drug labels or NDA/ANDA entries.
- **EuropePMC**: `0` direct hits for `CHEMBL114536` string; ChEMBL-linked literature reviewed via PMID:10978188.
- **Human PK / Exposure**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`). 0 human clinical trials, 0 OpenFDA labels, 0 human PK/Cmax/fu/%F.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `344.46` Da | **ALogP**: `3.65` | **TPSA**: `44.81` A^2
- **HBD**: `1` | **HBA**: `3` | **RotB**: `4`
- **Ro5 Violations**: `0` | **QED**: `0.7349`
- **PAINS Alerts**: `0` (`[]`) | **Brenk Alerts**: `1` (`['triple_bond']`)

### 3. ChEMBL & PubChem Bioactivity / Off-Target Evidence
- **ChEMBL Bioactivities** (3 records):
- `CHEMBL747069` -> `CHEMBL2015` (Glutamate receptor ionotropic, NMDA 1 [Homo sapiens]): **IC50 > 100000.0 nM** (`CHEMBL1133639` (PMID:10978188)) — Concentration required for 50% Inhibition of responses at cloned NR1A/2A NMDA expressed in Xenopus oocytes
- `CHEMBL747072` -> `CHEMBL2015` (Glutamate receptor ionotropic, NMDA 1 [Homo sapiens]): **IC50 = 220.0 nM**, pChEMBL=6.66 (`CHEMBL1133639` (PMID:10978188)) — Concentration required for 50% Inhibition of responses at cloned NR1A/2AB NMDA expressed in Xenopus oocytes
- `CHEMBL747075` -> `CHEMBL2015` (Glutamate receptor ionotropic, NMDA 1 [Homo sapiens]): **IC50 > 100000.0 nM** (`CHEMBL1133639` (PMID:10978188)) — Concentration required for 50% Inhibition of responses at cloned NR1A/2C NMDA expressed in Xenopus oocytes
- **PubChem BioAssays** (3 records: Active=1, Inactive=0, Unspecified/Inconclusive=2).

### 4. Linked Primary Literature
- `CHEMBL1133639` (PMID:10978188, DOI `10.1021/jm000023o`, J Med Chem 2000): Subtype-selective N-methyl-D-aspartate receptor antagonists: synthesis and biological evaluation of 1-(heteroarylalkynyl)-4-benzylpiperidines.

### 5. PK/Safety Synthesis
- Potent sub-uM CNS NMDA NR1A/2B antagonism (IC50=220.0 nM in CHEMBL747072) + Brenk alert (triple_bond).
- Docking consensus score `-11.491 kcal/mol` (`max_tanimoto=0.1558`) remains unvalidated for systemic human exposure; verdict **`PK_SAFETY_BLOCK`**.