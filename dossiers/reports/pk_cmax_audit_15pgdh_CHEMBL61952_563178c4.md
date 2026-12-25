<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL61952 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL61952 (CHEMBL61952)
- **Target**: `15pgdh` (15-hydroxyprostaglandin dehydrogenase) | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: ChEMBL `max_phase=None` (preclinical/catalog), ClinicalTrials.gov v2 hits=0, OpenFDA label hits=0, EuropePMC direct ID hits=0. Zero human PK studies exist: human `Cmax=N/A`, `fu=N/A`, `%F=N/A`, `t1/2=N/A`.
- **Physicochemical Profile (RDKit / PubChem CID:14459987)**: MW=360.34 Da, ALogP=4.33, TPSA=58.64 A^2, HBD=1, HBA=3, RotB=2, Ro5_violations=0, QED=0.6921, Alerts=[BRENK:beta-keto/anhydride]; PubChem XLogP=3.3.
- **Verified ChEMBL Bioactivities & Off-Targets**:
  - `Cyclooxygenase` (`Rattus norvegicus`): `IC50 = 500.0 nM` (`pChEMBL = 6.30`, doc `CHEMBL1125134`, `PMID:2113951`).
  - `Polyunsaturated fatty acid 5-lipoxygenase` (`Rattus norvegicus`): `IC50 = 600.0 nM` (`pChEMBL = 6.22`, `CHEMBL1125134`).
  - `Rattus norvegicus` foot edema assay: `Inhibition = 10.0%` (`CHEMBL1125134`, `PMID:2113951`).
- **PK Reachability & Exposure Assessment**: Zero human trials or PK (`Cmax=N/A`, `fu=N/A`, `%F=N/A`). Despite Ro5 compliance (ALogP 4.33, TPSA 58.64 A^2), weak in vivo rat edema efficacy (`10.0%`) suggests limited free oral exposure or rapid clearance.
- **Safety Block Rationale**: Potent sub-micromolar dual `COX` (`IC50 = 500 nM`) and `5-LOX` (`IC50 = 600 nM`) inhibition (`PMID:2113951`) plus `BRENK:beta-keto/anhydride` alert directly blocks PGE2 production, counteracting 15-PGDH inhibition and posing NSAID toxicity.
- **Verified Literature**: PMID:2113951