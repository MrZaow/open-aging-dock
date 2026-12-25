<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL51813 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL51813 (CHEMBL51813)
- **Target**: `15pgdh` (15-hydroxyprostaglandin dehydrogenase) | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: ChEMBL `max_phase=None` (preclinical/catalog), ClinicalTrials.gov v2 hits=0, OpenFDA label hits=0, EuropePMC direct ID hits=0. Zero human PK studies exist: human `Cmax=N/A`, `fu=N/A`, `%F=N/A`, `t1/2=N/A`.
- **Physicochemical Profile (RDKit / PubChem CID:14459948)**: MW=351.43 Da, ALogP=3.79, TPSA=63.24 A^2, HBD=1, HBA=4, RotB=5, Ro5_violations=0, QED=0.6576, Alerts=[BRENK:Michael_acceptor_1; BRENK:thioester]; PubChem XLogP=4.2.
- **Verified ChEMBL Bioactivities & Off-Targets**:
  - `Mus musculus` blood glucose normalization: `21.0%` (doc `CHEMBL1126043`, `PMID:1588563`, ob/ob mouse euglycemic TZD series).
- **PK Reachability & Exposure Assessment**: Zero human trials or PK (`Cmax=N/A`, `fu=N/A`, `%F=N/A`). Although Ro5-compliant (0 violations, TPSA 63.24 A^2), the electrophilic enone Michael acceptor is prone to rapid glutathione/thiol conjugation and metabolic clearance.
- **Safety Block Rationale**: RDKit flags two Brenk structural alerts (`BRENK:Michael_acceptor_1` for the unhindered chalcone enone and `BRENK:thioester` for the thiazolidine-2,4-dione ring), conferring covalent thiol reactivity, PAINS-like assay interference, and TZD metabolic/DILI class liabilities (`PMID:1588563`).
- **Verified Literature**: PMID:1588563