<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL52708 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL52708 (CHEMBL52708)
- **Target**: `15pgdh` (15-hydroxyprostaglandin dehydrogenase) | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: ChEMBL `max_phase=None` (preclinical/catalog), ClinicalTrials.gov v2 hits=0, OpenFDA label hits=0, EuropePMC direct ID hits=0. Zero human PK studies exist: human `Cmax=N/A`, `fu=N/A`, `%F=N/A`, `t1/2=N/A`.
- **Physicochemical Profile (RDKit / PubChem CID:14459953)**: MW=371.85 Da, ALogP=4.13, TPSA=63.24 A^2, HBD=1, HBA=4, RotB=5, Ro5_violations=0, QED=0.6337, Alerts=[BRENK:Michael_acceptor_1; BRENK:thioester]; PubChem XLogP=4.5.
- **Verified ChEMBL Bioactivities & Off-Targets**:
  - `Mus musculus` blood glucose normalization: `4.0%` (doc `CHEMBL1126043`, `PMID:1588563`, thiazolidine-2,4-dione series).
- **PK Reachability & Exposure Assessment**: Zero human trials or PK (`Cmax=N/A`, `fu=N/A`, `%F=N/A`). Ro5-compliant (0 violations), but the exposed meta-chlorophenyl chalcone Michael acceptor is susceptible to non-specific thiol trapping and first-pass conjugation.
- **Safety Block Rationale**: RDKit detects `BRENK:Michael_acceptor_1` and `BRENK:thioester` structural alerts on an unhindered chalcone-thiazolidinedione scaffold (`PMID:1588563`), creating covalent off-target alkylation and glitazone-class hepatotoxicity/edema liabilities incompatible with chronic dosing.
- **Verified Literature**: PMID:1588563