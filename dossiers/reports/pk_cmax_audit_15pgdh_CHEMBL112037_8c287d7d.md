<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL112037 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit: `15pgdh_CHEMBL112037` (`CHEMBL112037`)

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase = None` (`pref_name = None`, PubChem CID `15723897`)
- **ClinicalTrials.gov v2**: `0` registered trials (`NCT` count = 0)
- **OpenFDA Drug Labels**: `0` approved FDA labels
- **Human PK Parameters**: 0 human clinical PK, Cmax, fu, or human %F records. No hERG assay is recorded in ChEMBL.

### 2. RDKit Physicochemical & Structural Alerts
- **InChIKey**: `ZDMWBBFQNAAKPP-UHFFFAOYSA-N`
- **Descriptors**: `MW = 330.48`, `ALogP = 4.59`, `TPSA = 6.48 A^2`, `HBD = 0`, `HBA = 2`, `RotB = 5`, `Ro5 violations = 0`, `QED = 0.6747`
- **PAINS / Brenk Alerts**: PAINS = `None`; Brenk = `None`

### 3. Verified ChEMBL Bioactivities & EuropePMC Literature
- `Sigma non-opioid intracellular receptor 1` [Homo sapiens]: `Ki = 4.0 nM` (pChEMBL=8.40) (`CHEMBL1125220, PMID:1662725`)
- `D(1A) dopamine receptor` [Rattus norvegicus]: `IC50 = 3000.0 nM` (pChEMBL=5.52) (`CHEMBL1125220, PMID:1662725`)
- `D(2) dopamine receptor` [Rattus norvegicus]: `IC50 = 160.0 nM` (pChEMBL=6.80) (`CHEMBL1125220, PMID:1662725`)
- `Glutamate receptor ionotropic, NMDA 2C` [Rattus norvegicus]: `IC50 > 10000.0 nM` (`CHEMBL1125220, PMID:1662725`)

**EuropePMC References**:
- `PMID:1662725` (1991): Novel 1-phenylpiperazine and 4-phenylpiperidine derivatives as high-affinity sigma ligands.

### 4. PK-Guided Safety Verdict (`PK_SAFETY_BLOCK`)
High-affinity sigma receptor binding (`Ki = 4.0 nM`, `pChEMBL = 8.40`, `[3H]DTG` assay, `CHEMBL1125220`, `PMID:1662725`) coupled with dopamine D2 inhibition (`IC50 = 160.0 nM`, `pChEMBL = 6.80`) and D1A (`IC50 = 3000.0 nM`), alongside very low TPSA (`6.48 A^2`) and high lipophilicity (`ALogP = 4.59`), predicts high brain penetration and CNS toxicity.