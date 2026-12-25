<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL53061 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL53061 (CHEMBL53061)
- **Target**: `15pgdh` (15-hydroxyprostaglandin dehydrogenase) | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: ChEMBL `max_phase=None` (preclinical/catalog), ClinicalTrials.gov v2 hits=0, OpenFDA label hits=0, EuropePMC direct ID hits=0. Zero human PK studies exist: human `Cmax=N/A`, `fu=N/A`, `%F=N/A`, `t1/2=N/A`.
- **Physicochemical Profile (RDKit / PubChem CID:14459942)**: MW=337.4 Da, ALogP=3.48, TPSA=63.24 A^2, HBD=1, HBA=4, RotB=5, Ro5_violations=0, QED=0.6701, Alerts=[BRENK:Michael_acceptor_1; BRENK:thioester]; PubChem XLogP=3.8.
- **Verified ChEMBL Bioactivities & Off-Targets**:
  - `Mus musculus` blood glucose normalization: `99.0%`, `65.0%`, and `23.0%` (doc `CHEMBL1126043`, `PMID:1588563`).
- **PK Reachability & Exposure Assessment**: Zero human trials or PK (`Cmax=N/A`, `fu=N/A`, `%F=N/A`). Demonstrates potent oral in vivo activity in ob/ob mice (`99.0%` normalization), confirming rodent GI absorption, yet human plasma Cmax and safety margins are completely uncharacterized.
- **Safety Block Rationale**: RDKit flags `BRENK:Michael_acceptor_1` and `BRENK:thioester` on this potent oral hypoglycemic TZD (`99.0%` mouse glucose normalization, `PMID:1588563`), presenting severe covalent reactivity and glitazone metabolic/DILI off-target risks.
- **Verified Literature**: PMID:1588563