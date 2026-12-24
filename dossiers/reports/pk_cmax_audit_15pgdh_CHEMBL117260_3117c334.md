<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL117260 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL117260 (`15pgdh_CHEMBL117260`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 9863010)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (exact ID / InChIKey / synonyms):** 0 hits for `CHEMBL117260`/InChIKey; 3 hits for `TCS 46B` (PMID:39805913, PMID:22950043, PMID:33081223)
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 345.45 Da | **ALogP:** 3.575 | **TPSA:** 52.15 A^2
- **HBD / HBA / RotB:** 2 / 3 / 3 | **Formal Charge:** 0 | **Ro5 Violations:** 0 | **QED:** 0.7136
- **PAINS:** 0 | **Brenk:** triple_bond | **ChEMBL Structural Alerts:** triple bond (Dundee)
- **InChIKey:** `JJEXWPHPFZLTCU-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL2015` (NMDA 1 receptor, *Homo sapiens*): NR1A/2B `IC50 = 5.3 nM` (`pChEMBL = 8.28`, `CHEMBL747072`), NR1A/2A `IC50 = 35000.0 nM`, NR1A/2C `IC50 > 100000.0 nM` [doc `CHEMBL1133639`]
- `CHEMBL1907603` (GRIN1/GRIN2B, *Homo sapiens*): ratio IC50 to ifenprodil `0.048` and `0.1` [doc `CHEMBL1221329`]
- `CHEMBL1907610` (Alpha-1 adrenergic receptor, *Rattus norvegicus*): `IC50 = 500.0 nM` (`pChEMBL = 6.30`, `CHEMBL645247`); `CHEMBL339` (D2): `IC50 = 2600.0 nM`; `CHEMBL376` (6-OHDA rat oral MED): `10.0 mg kg-1` (`CHEMBL788289`)
- **Verified Literature:** PMID:10978188 (2000, `CHEMBL1133639`), PMID:20692832 (2010, `CHEMBL1221329`), PMID:39805913 (2025)

### 4. PK / Safety Assessment
CHEMBL117260 (`TCS 46B`, PubChem CID 9863010; ChEMBL `max_phase`: null) has 0 ClinicalTrials.gov studies, 0 OpenFDA labels (HTTP 404), and 0 human PK/Cmax/fu/%F data. RDKit Brenk (`triple_bond`) and ChEMBL Dundee (`triple bond`) flag its internal propargyl-amine alkyne. In ChEMBL (`CHEMBL1133639`, PMID:10978188; `CHEMBL1221329`, PMID:20692832), it is a potent, CNS-active (oral MED 10.0 mg/kg in 6-OHDA rats) human NMDA NR1A/2B antagonist (`IC50 = 5.3 nM`, `pChEMBL = 8.28`) with sub-micromolar rat alpha-1 adrenergic affinity (`IC50 = 500.0 nM`). Severe neuropsychiatric and hemodynamic off-target liabilities block advancement.
