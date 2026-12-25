<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL55019 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL55019 (CHEMBL55019)
- **Target**: `15pgdh` (15-hydroxyprostaglandin dehydrogenase) | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: ChEMBL `max_phase=None` (preclinical/catalog), ClinicalTrials.gov v2 hits=0, OpenFDA label hits=0, EuropePMC direct ID hits=0. Zero human PK studies exist: human `Cmax=N/A`, `fu=N/A`, `%F=N/A`, `t1/2=N/A`.
- **Physicochemical Profile (RDKit / PubChem CID:14456684)**: MW=406.51 Da, ALogP=4.72, TPSA=72.2 A^2, HBD=1, HBA=5, RotB=7, Ro5_violations=0, QED=0.6147, Alerts=[BRENK:thioester]; PubChem XLogP=5.1.
- **Verified ChEMBL Bioactivities & Off-Targets**:
  - `Mus musculus` blood glucose normalization: `37.0%` (doc `CHEMBL1126043`, `PMID:1588563`).
- **PK Reachability & Exposure Assessment**: Zero human trials or PK (`Cmax=N/A`, `fu=N/A`, `%F=N/A`). Ro5-compliant (0 violations) with high lipophilicity (ALogP 4.72), indicating potential high plasma protein binding and CYP metabolism without human exposure validation.
- **Safety Block Rationale**: Blocked by `BRENK:thioester` (thiazolidine-2,4-dione glitazone warhead) and documented in vivo mouse euglycemic activity (`37.0%` normalization, `PMID:1588563`), bringing classic TZD PPARg off-target metabolic, CHF, and bone-loss liabilities.
- **Verified Literature**: PMID:1588563