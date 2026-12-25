<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL36392 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Clinical Exposure Audit: `15pgdh_CHEMBL36392` (`CHEMBL36392`)

- **Verdict**: `PK_SAFETY_BLOCK` (Target: `15pgdh`, Source phase: `Catalog`)
- **Identifiers**: ChEMBL `CHEMBL36392` (parent `CHEMBL36392`, linked IDs: `CHEMBL36392`, `max_phase=None`), PubChem CID `10087225`
- **RDKit Physicochemical Profile**: MW=318.33 Da, ALogP=4.41, TPSA=63.6 A^2, HBD=1, HBA=3, RotB=5, Ro5_violations=0, QED=0.7078, PAINS=[None], Brenk=[None], InChIKey=SQQFOBWKPOREAO-UHFFFAOYSA-N
- **Human PK & Regulatory Status**: ClinicalTrials.gov v2 hits = `0` (CHEMBL36392:0); OpenFDA drug label hits = `0` (CHEMBL36392:status=404/total=0); EuropePMC literature search for `CHEMBL36392` = `0` clinical hits; Human `Cmax = N/A (0 human PK studies)`, `fu = N/A`, `%F = N/A`.

#### Verified ChEMBL Bioactivities & Safety/PK Evidence
- **ChEMBL Bioactivity (`CHEMBL1128677` / `PMID:7837223`, `CHEMBL1147727` / `PMID:16420060`)**: Potent human `3-oxo-5-alpha-steroid 4-dehydrogenase 2` (`SRD5A2`, `CHEMBL1856`) inhibitor with `Ki = 5.0 nM` (`pChEMBL = 8.30`, `CHEMBL805440`) and `IC50 = 53.0 nM` (`pChEMBL = 7.28`, `CHEMBL859578`, human prostate homogenate). Also tested on rat SRD5A1 (`53.0%` inhibition at `10 uM`, `CHEMBL859809`) and rat SRD5A2 (`33.0%`, `CHEMBL859581`).
- **PK & Literature Context**: In `PMID:16420060`, rat oral PK (`t1/2 = 5.5 h` after `40 mg/kg` PO) was reported for the 4-bromo analog (compound 12), not `PD181795` (`CHEMBL36392`). Zero human trials, human Cmax, fu, or %F exist for `CHEMBL36392` / `PD181795`, and single-digit nanomolar human SRD5A2 inhibition (`Ki = 5.0 nM`) imposes a decisive endocrine off-target safety block.
