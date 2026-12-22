<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4435184 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — `15pgdh_CHEMBL4435184` (`CHEMBL4435184`)

- **Target**: `15pgdh` | **Source**: `ChEMBL37` (Phase: `Catalog`)
- **Verdict**: **`PK_LOW_EXPOSURE`**
- **PubChem CID**: `71725026` | **Synonyms**: `CHEMBL4435184`, `KUC113711N`, `BDBM50528052`, `KSC-355-100-020`

### 1. Human Clinical Trials, Regulatory & PK Data
- **ClinicalTrials.gov v2**: `0` registered trials for `CHEMBL4435184` (or synonyms).
- **OpenFDA**: `0` approved drug labels or NDA/ANDA entries.
- **EuropePMC**: `0` direct hits for `CHEMBL4435184` string; ChEMBL-linked literature reviewed via PMID:32342685.
- **Human PK / Exposure**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`). 0 human clinical trials, 0 OpenFDA labels, 0 human PK/Cmax/fu/%F.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `377.49` Da | **ALogP**: `3.57` | **TPSA**: `48.57` A^2
- **HBD**: `1` | **HBA**: `3` | **RotB**: `6`
- **Ro5 Violations**: `0` | **QED**: `0.7145`
- **PAINS Alerts**: `0` (`[]`) | **Brenk Alerts**: `0` (`[]`)

### 3. ChEMBL & PubChem Bioactivity / Off-Target Evidence
- **ChEMBL Bioactivities** (12 records):
- `CHEMBL4406524` -> `CHEMBL234` (D(3) dopamine receptor [Homo sapiens]): **EC50 = 1600.0 nM**, pChEMBL=5.80 (`CHEMBL4402608` (PMID:32342685)) — Agonist activity at human D3R expressed in CHOK1 cells assessed as induction of beta-arrestin recruitment measured after 90 mins by beta-galactosidase based ...
- `CHEMBL4406526` -> `CHEMBL217` (D(2) dopamine receptor [Homo sapiens]): **EC50 not calculable** (`CHEMBL4402608` (PMID:32342685)) — Agonist activity at human D2R expressed in CHOK1 cells assessed as induction of beta-arrestin recruitment measured after 90 mins by beta-galactosidase based ...
- `CHEMBL4406527` -> `CHEMBL217` (D(2) dopamine receptor [Homo sapiens]): **IC50 > 50000.0 nM** (`CHEMBL4402608` (PMID:32342685)) — Antagonist activity at human D2R expressed in CHOK1 cells assessed as inhibition of dopamine-induced beta-arrestin recruitment measured after 120 mins by bet...
- `CHEMBL4406531` -> `CHEMBL234` (D(3) dopamine receptor [Homo sapiens]): **Emax = 98.0 %** (`CHEMBL4402608` (PMID:32342685)) — Agonist activity at human D3R expressed in CHOK1 cells assessed as induction of beta-arrestin recruitment measured after 90 mins by beta-galactosidase based ...
- `CHEMBL4406532` -> `CHEMBL217` (D(2) dopamine receptor [Homo sapiens]): **Emax not calculable** (`CHEMBL4402608` (PMID:32342685)) — Agonist activity at human D2R expressed in CHOK1 cells assessed as induction of beta-arrestin recruitment measured after 90 mins by beta-galactosidase based ...
- `CHEMBL4406533` -> `CHEMBL217` (D(2) dopamine receptor [Homo sapiens]): **Imax not calculable** (`CHEMBL4402608` (PMID:32342685)) — Antagonist activity at human D2R expressed in CHOK1 cells assessed as inhibition of dopamine-induced beta-arrestin recruitment measured after 120 mins by bet...
- `CHEMBL5739213` -> `CHEMBL234` (D(3) dopamine receptor [Homo sapiens]): **EC50 = 1600.0 nM**, pChEMBL=5.80 (`CHEMBL5729677`) — D3 Radioligand Binding Assay: Compounds were tested for their ability to compete with the orthosteric radioligand [3H]methylspiperone for binding to the D3 D...
- `CHEMBL5739213` -> `CHEMBL234` (D(3) dopamine receptor [Homo sapiens]): **kon not calculable** (`CHEMBL5729677`) — D3 Radioligand Binding Assay: Compounds were tested for their ability to compete with the orthosteric radioligand [3H]methylspiperone for binding to the D3 D...
- `CHEMBL5739213` -> `CHEMBL234` (D(3) dopamine receptor [Homo sapiens]): **k_off not calculable** (`CHEMBL5729677`) — D3 Radioligand Binding Assay: Compounds were tested for their ability to compete with the orthosteric radioligand [3H]methylspiperone for binding to the D3 D...
- `CHEMBL5739214` -> `CHEMBL217` (D(2) dopamine receptor [Homo sapiens]): **IC50 > 50000.0 nM** (`CHEMBL5729677`) — D2 DAR Beta-Arrestin Recruitment Assay: For a secondary-screen and selectivity assays, DAR PathHunter® βarrestin GPCR cell lines from DiscoverX (Fremont, Cal...
- `CHEMBL5739214` -> `CHEMBL217` (D(2) dopamine receptor [Homo sapiens]): **kon not calculable** (`CHEMBL5729677`) — D2 DAR Beta-Arrestin Recruitment Assay: For a secondary-screen and selectivity assays, DAR PathHunter® βarrestin GPCR cell lines from DiscoverX (Fremont, Cal...
- `CHEMBL5739214` -> `CHEMBL217` (D(2) dopamine receptor [Homo sapiens]): **k_off not calculable** (`CHEMBL5729677`) — D2 DAR Beta-Arrestin Recruitment Assay: For a secondary-screen and selectivity assays, DAR PathHunter® βarrestin GPCR cell lines from DiscoverX (Fremont, Cal...
- **PubChem BioAssays** (8 records: Active=2, Inactive=1, Unspecified/Inconclusive=5).

### 4. Linked Primary Literature
- `CHEMBL4402608` (PMID:32342685, DOI `10.1021/acs.jmedchem.0c00424`, J Med Chem 2020): Discovery, Optimization, and Characterization of ML417: A Novel and Highly Selective D3 Dopamine Receptor Agonist.
- `CHEMBL5729677` (PMID:N/A, DOI `N/A`, Patent/Record 2023): Selective D3 dopamine receptor agonists and methods of their use

### 5. PK/Safety Synthesis
- PAINS=0, Brenk=0; weak 1.6 uM D3R agonism (selectivity counterscreen needed).
- Docking consensus score `-10.745 kcal/mol` (`max_tanimoto=0.2763`) remains unvalidated for systemic human exposure; verdict **`PK_LOW_EXPOSURE`**.