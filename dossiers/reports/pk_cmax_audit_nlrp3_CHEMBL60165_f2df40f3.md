<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL60165 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `nlrp3_CHEMBL60165` (CHEMBL60165)
- **Target**: `nlrp3` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin (Catalog) | **Verdict**: **`PK_SAFETY_BLOCK`**
- **InChIKey**: `PNMIMCVHZJJGBT-UHFFFAOYSA-N` | **PubChem CID**: `44304131`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found.
- **OpenFDA (Label / FAERS)**: 0 label hits, 0 FAERS event hits.
- **EuropePMC (ID / InChIKey search)**: 0 direct hits (ChEMBL literature linked via curated document PMIDs/DOIs).
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `330.35` Da | **ALogP**: `2.26` | **TPSA**: `74.13` A2
- **HBD / HBA / RotB**: `1 / 4 / 1` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.8146`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `beta-keto/anhydride` | **ChEMBL Structural Alerts**: `Dundee:beta-keto/anhydride; MLSMR:Dye 11`

#### 3. ChEMBL & PubChem Bioactivity Evidence
  - `Cyclooxygenase` (`CHEMBL2095157`, Rattus norvegicus): `IC50 = 6200.0 nM`, pChEMBL=5.21 — In vitro inhibition of Prostaglandin G/H synthase pathway in rat basophilic leukemia (RBL-1) cells (PMID:2113951)
  - `Polyunsaturated fatty acid 5-lipoxygenase` (`CHEMBL312`, Rattus norvegicus): `IC50 = 20000.0 nM`, pChEMBL=4.70 — In vitro inhibition of 5-lipoxygenase pathway in rat basophilic leukemia (RBL-1) cells (PMID:2113951)

#### 4. Exposure Assessment & Next Steps
Preclinical tetracyclic 1,2-dihydro-1-oxopyrrolo[3,2,1-de]acridine/carba-analog carboxamide (`CHEMBL60165`, `CID:44304131`) from `PMID:2113951` (1990) with 0 human PK/trials. It carries an **RDKit Brenk `beta-keto/anhydride` reactive alert** and **2 ChEMBL structural alerts** (`Dundee: beta-keto/anhydride` and `MLSMR: Dye 11`), alongside dual off-target inhibition in RBL-1 cells of rat cyclooxygenase (`COX` `IC50 = 6200.0 nM`, `pChEMBL = 5.21`) and 5-lipoxygenase (`5-LOX` `IC50 = 20000.0 nM`, `pChEMBL = 4.70`). Its physicochemical profile (MW 330.35, ALogP 2.26, TPSA 74.13 A2, Ro5=0, QED 0.8146) does not mitigate the reactive beta-dicarbonyl and eicosanoid-enzyme liabilities.

**Recommendation**: **Safety block** (`PK_SAFETY_BLOCK`) — exclude from chronic NLRP3 progression due to the Brenk/Dundee beta-keto/anhydride reactive alert and dual COX/5-LOX off-target profile.