<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL61952 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `nlrp3_CHEMBL61952` (CHEMBL61952)
- **Target**: `nlrp3` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin (Catalog) | **Verdict**: **`PK_SAFETY_BLOCK`**
- **InChIKey**: `SWKDJILZEIQZET-UHFFFAOYSA-N` | **PubChem CID**: `14459987`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found.
- **OpenFDA (Label / FAERS)**: 0 label hits, 0 FAERS event hits.
- **EuropePMC (ID / InChIKey search)**: 0 direct hits (ChEMBL literature linked via curated document PMIDs/DOIs).
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `360.34` Da | **ALogP**: `4.33` | **TPSA**: `58.64` A2
- **HBD / HBA / RotB**: `1 / 3 / 2` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.6921`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `beta-keto/anhydride` | **ChEMBL Structural Alerts**: `Dundee:beta-keto/anhydride; MLSMR:Dye 11`

#### 3. ChEMBL & PubChem Bioactivity Evidence
  - `Cyclooxygenase` (`CHEMBL2095157`, Rattus norvegicus): `IC50 = 500.0 nM`, pChEMBL=6.30 — In vitro inhibition of Prostaglandin G/H synthase pathway in rat basophilic leukemia (RBL-1) cells (PMID:2113951)
  - `Polyunsaturated fatty acid 5-lipoxygenase` (`CHEMBL312`, Rattus norvegicus): `IC50 = 600.0 nM`, pChEMBL=6.22 — In vitro inhibition of 5-lipoxygenase pathway in rat basophilic leukemia (RBL-1) cells (PMID:2113951)
  - `Rattus norvegicus` (`CHEMBL376`, Rattus norvegicus): `Inhibition = 10.0 %` — % inhibition of rat foot edema (RFE) measured at the dose of 33 mg/kg po (PMID:2113951)

#### 4. Exposure Assessment & Next Steps
Preclinical tetracyclic pyrrolo[3,2,1-kl]phenoxazine-2-carboxamide (`CHEMBL61952`, `CID:14459987`) from `PMID:2113951` (1990) with 0 human PK/trials. It carries an **RDKit Brenk `beta-keto/anhydride` reactive alert** and **2 ChEMBL structural alerts** (`Dundee: beta-keto/anhydride` and `MLSMR: Dye 11`). In RBL-1 cells (`PMID:2113951`), it acts as a potent sub-micromolar dual inhibitor of rat cyclooxygenase (`COX` `IC50 = 500.0 nM`, `pChEMBL = 6.30`) and 5-lipoxygenase (`5-LOX` `IC50 = 600.0 nM`, `pChEMBL = 6.22`), yet showed only `10.0%` rat foot edema inhibition at `33 mg/kg` po, indicating poor oral exposure/efficacy on top of chronic COX/5-LOX GI/renal/CV toxicity risk.

**Recommendation**: **Safety block** (`PK_SAFETY_BLOCK`) — reactive beta-dicarbonyl core and potent dual COX/5-LOX off-target activity preclude safe chronic NLRP3 progression.