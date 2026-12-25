<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL60993 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL60993 (CHEMBL60993)
- **Target**: `15pgdh` (15-hydroxyprostaglandin dehydrogenase) | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: ChEMBL `max_phase=None` (preclinical/catalog), ClinicalTrials.gov v2 hits=0, OpenFDA label hits=0, EuropePMC direct ID hits=0. Zero human PK studies exist: human `Cmax=N/A`, `fu=N/A`, `%F=N/A`, `t1/2=N/A`.
- **Physicochemical Profile (RDKit / PubChem CID:14783941)**: MW=358.34 Da, ALogP=2.99, TPSA=58.64 A^2, HBD=1, HBA=3, RotB=3, Ro5_violations=0, QED=0.8585, Alerts=[BRENK:beta-keto/anhydride]; PubChem XLogP=2.6.
- **Verified ChEMBL Bioactivities & Off-Targets**:
  - `Cyclooxygenase` (`Rattus norvegicus`): `IC50 = 3400.0 nM` (`pChEMBL = 5.47`, doc `CHEMBL1125134`, `PMID:2113951`).
  - `Polyunsaturated fatty acid 5-lipoxygenase` (`Rattus norvegicus`): `IC50 = 9300.0 nM` (`pChEMBL = 5.03`, `CHEMBL1125134`, `PMID:2113951`).
- **PK Reachability & Exposure Assessment**: Zero human trials or PK (`Cmax=N/A`, `fu=N/A`, `%F=N/A`). Balanced physicochemical properties (MW 358.34, ALogP 2.99, QED 0.8585) do not offset the lack of human PK and direct off-target pharmacology.
- **Safety Block Rationale**: Blocked by `BRENK:beta-keto/anhydride` alert and dual `COX` (`3.4 uM`) / `5-LOX` (`9.3 uM`) inhibition (`PMID:2113951`), which suppresses PGE2 biosynthesis (opposing 15-PGDH inhibition's therapeutic mechanism) alongside NSAID off-target risks.
- **Verified Literature**: PMID:2113951