<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4301159 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Clinical Exposure Audit: `15pgdh_CHEMBL4301159` (`CHEMBL4301159`)

- **Verdict**: `PK_SAFETY_BLOCK` (Target: `15pgdh`, Source phase: `Catalog`)
- **Identifiers**: ChEMBL `CHEMBL4301159` (parent `CHEMBL4301159`, linked IDs: `CHEMBL4294340`, `max_phase=None`), PubChem CID `14280771`
- **RDKit Physicochemical Profile**: MW=293.41 Da, ALogP=3.82, TPSA=20.31 A^2, HBD=0, HBA=2, RotB=5, Ro5_violations=0, QED=0.781, PAINS=[None], Brenk=[None], InChIKey=NDKYSUZJLPCDEG-UHFFFAOYSA-N
- **Human PK & Regulatory Status**: ClinicalTrials.gov v2 hits = `0` (CHEMBL4301159:0); OpenFDA drug label hits = `0` (CHEMBL4301159:status=404/total=0); EuropePMC literature search for `CHEMBL4301159` = `0` clinical hits; Human `Cmax = N/A (0 human PK studies)`, `fu = N/A`, `%F = N/A`.

#### Verified ChEMBL Bioactivities & Safety/PK Evidence
- **ChEMBL Bioactivity (under salt `CHEMBL4294340`, `CHEMBL4265931`, `PMID:30223122`)**: Potent CNS ligand displacing `[3H](+)-pentazocine` at `Sigma non-opioid intracellular receptor 1` (`CHEMBL4153`, guinea pig brain, `Ki = 75.0 nM`, `pChEMBL = 7.12`, `CHEMBL4267897`) and `[3H]-ifenprodil` at `GluN1a/GluN2B` NMDA receptor (`CHEMBL612545` Unchecked, `Ki = 215.0 nM`, `pChEMBL = 6.67`, `CHEMBL4267902`). Also binds `Sigma-2` (`CHEMBL4105864`, `Ki = 2300.0 nM`) and shows `5.65%` AChE inhibition at `50 uM` (`CHEMBL4078`).
- **PK & Safety Interpretation**: High CNS permeability profile (`MW = 293.41`, `TPSA = 20.31 A^2`, `ALogP = 3.82`) coupled with `75.0 nM` Sigma-1 and `215.0 nM` GluN2B off-target engagement creates major neuropharmacological off-target risk. Zero human PK, Cmax, fu, or %F exist.
