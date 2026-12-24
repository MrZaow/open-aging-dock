<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL114453 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit: `15pgdh_CHEMBL114453` (`CHEMBL114453`)

### 1. Clinical & Human PK Status
- **ChEMBL Development Phase**: `max_phase = None` (`pref_name = None`, PubChem CID `10068815`)
- **ClinicalTrials.gov v2**: `0` registered trials (`NCT` count = 0)
- **OpenFDA Drug Labels**: `0` approved FDA labels
- **Human PK Parameters**: 0 human clinical PK, Cmax, or fu records; ChEMBL records preclinical oral bioavailability `F = 65.0 %` (`CHEMBL1140446`, `PMID:16220969` / `PMID:10576696`). No hERG assay is recorded in ChEMBL.

### 2. RDKit Physicochemical & Structural Alerts
- **InChIKey**: `VDHDMUDOZMDKBK-UHFFFAOYSA-N`
- **Descriptors**: `MW = 387.52`, `ALogP = 4.65`, `TPSA = 32.7 A^2`, `HBD = 1`, `HBA = 3`, `RotB = 5`, `Ro5 violations = 0`, `QED = 0.6914`
- **PAINS / Brenk Alerts**: PAINS = `None`; Brenk = `None`

### 3. Verified ChEMBL Bioactivities & EuropePMC Literature
- `5-hydroxytryptamine receptor 1A` [Homo sapiens]: `Ki = 8.3 nM` (pChEMBL=8.08) (`CHEMBL1131886, PMID:10576696`)
- `5-hydroxytryptamine receptor 1A` [Homo sapiens]: `EC50 = 37.0 nM` (pChEMBL=7.43) (`CHEMBL1131886, PMID:10576696`)
- `5-hydroxytryptamine receptor 1A` [Homo sapiens]: `Efficacy = 87.0 %` (`CHEMBL1131886, PMID:10576696`)
- `Sodium-dependent serotonin transporter` [Rattus norvegicus]: `Ki = 10.0 nM` (pChEMBL=8.00) (`CHEMBL1131886, PMID:10576696`)
- `5-hydroxytryptamine receptor 1A` [Homo sapiens]: `Ki = 8.3 nM` (pChEMBL=8.08) (`CHEMBL1140446, PMID:16220969`)
- `Sodium-dependent serotonin transporter` [Homo sapiens]: `Ki = 10.0 nM` (pChEMBL=8.00) (`CHEMBL1140446, PMID:16220969`)
- `ADMET`: `F = 65.0 %` (`CHEMBL1140446, PMID:16220969`)

**EuropePMC References**:
- `PMID:16220969` (2005): Designed multiple ligands. An emerging drug discovery paradigm.
- `PMID:10576696` (1999): Parallel synthesis of 3-aryloxy-2-propanolamines and evaluation as dual affinity 5-HT(1A) and 5-HT re-uptake ligands.

### 4. PK-Guided Safety Verdict (`PK_SAFETY_BLOCK`)
Potent dual human serotonergic off-target activity—5-HT1A agonism (`Ki = 8.3 nM`, `pChEMBL = 8.08`, `EC50 = 37.0 nM`, `Efficacy = 87.0 %`) and SERT inhibition (`Ki = 10.0 nM`, `pChEMBL = 8.00`, `CHEMBL1131886` / `CHEMBL1140446`, `PMID:10576696`, `PMID:16220969`)—paired with preclinical oral bioavailability (`F = 65.0 %`) creates severe CNS, falls, and GI-bleeding risk.