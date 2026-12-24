<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL51777 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `nlrp3_CHEMBL51777` (CHEMBL51777)
- **Target**: `nlrp3` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin (Catalog) | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `HAFQUPCULBPLGU-ZOERYWIQSA-N` | **PubChem CID**: `44295179`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found.
- **OpenFDA (Label / FAERS)**: 0 label hits, 0 FAERS event hits.
- **EuropePMC (ID / InChIKey search)**: 0 direct hits (ChEMBL literature linked via curated document PMIDs/DOIs).
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `422.54` Da | **ALogP**: `4.34` | **TPSA**: `55.56` A2
- **HBD / HBA / RotB**: `1 / 3 / 5` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.78`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. ChEMBL & PubChem Bioactivity Evidence
  - `Sodium channel alpha subunits; brain (Types I, II, III)` (`CHEMBL2095171`, Rattus norvegicus): `IC50 = 2600.0 nM`, pChEMBL=5.58 — Binding of [3H]batrachotoxin (BTX) to rat brain sodium channel (PMID:10406642)
  - `Sodium channel alpha subunits; brain (Types I, II, III)` (`CHEMBL2095171`, Rattus norvegicus): `IC50 > 300000.0 nM` — Binding of [3H]saxitoxin (STX) to rat brain sodium channel (PMID:10406642)
  - `Mus musculus` (`CHEMBL375`, Mus musculus): `ED50 = 18.1 mg.kg-1` — Anticonvulsant activity in mice by intraperitoneal administration measured at 30 mins before maximum electroshock seizure induction (PMID:10406642)
  - `Mus musculus` (`CHEMBL375`, Mus musculus): `ED50 = 50.8 mg.kg-1` — Anticonvulsant activity in mice by peroral administration measured at 60 mins before maximum electroshock seizure induction (PMID:10406642)
  - `Mus musculus` (`CHEMBL375`, Mus musculus): `ED50 = 176.0 mg.kg-1` — Psychomotor side-effect in mice by rotarod test by intraperitoneal administration at 60 mins (PMID:10406642)
  - `ADMET` (`CHEMBL612558`, N/A): `TI = 10.0 ` — Therapeutic index TI (ED50 rotorod/MES) of the compound (PMID:10406642)

#### 4. Exposure Assessment & Next Steps
Preclinical dextromethorphan/alpha-aminoamide hybrid (`CHEMBL51777`, `CID:44295179`, `BDBM50215534`) from `PMID:10406642` (1999). In ChEMBL, it shows weak micromolar binding to rat brain sodium channels at the `[3H]batrachotoxin` (BTX) site (`IC50 = 2600.0 nM`, `pChEMBL = 5.58`) and inactivity at the `[3H]saxitoxin` site (`IC50 > 300000.0 nM`). In mice, it demonstrates oral and intraperitoneal anticonvulsant activity (MES `ED50 = 50.8 mg/kg` po at 60 min; `ED50 = 18.1 mg/kg` ip at 30 min) versus rotarod psychomotor impairment (`ED50 = 176.0 mg/kg` ip, `TI = 10.0`), confirming systemic/CNS absorption in rodents. Physicochemical properties are Ro5-compliant (MW 422.54, ALogP 4.34, TPSA 55.56 A2, QED 0.7800, 0 PAINS/Brenk/ChEMBL alerts), but 0 human PK/Cmax/fu/%F or hERG/NLRP3 data exist.

**Recommendation**: Measure human NLRP3 IL-1beta IC50, hERG patch-clamp IC50 (given basic morphinan-like amine and Na+ channel motif), human hepatocyte CLint, and plasma fu.