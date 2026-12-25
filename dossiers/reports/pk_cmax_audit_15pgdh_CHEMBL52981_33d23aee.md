<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL52981 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL52981 (CHEMBL52981)
- **Target**: `15pgdh` (15-hydroxyprostaglandin dehydrogenase) | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: ChEMBL `max_phase=None` (preclinical/catalog), ClinicalTrials.gov v2 hits=0, OpenFDA label hits=0, EuropePMC direct ID hits=0. Zero human PK studies exist: human `Cmax=N/A`, `fu=N/A`, `%F=N/A`, `t1/2=N/A`.
- **Physicochemical Profile (RDKit / PubChem CID:14459944)**: MW=371.85 Da, ALogP=4.13, TPSA=63.24 A^2, HBD=1, HBA=4, RotB=5, Ro5_violations=0, QED=0.6337, Alerts=[BRENK:Michael_acceptor_1; BRENK:thioester]; PubChem XLogP=4.5.
- **Verified ChEMBL Bioactivities & Off-Targets**:
  - `Mus musculus` blood glucose normalization: `44.0%` and `65.0%` (doc `CHEMBL1126043`, `PMID:1588563`).
- **PK Reachability & Exposure Assessment**: Zero human clinical trials or PK (`Cmax=N/A`, `fu=N/A`, `%F=N/A`). Oral mouse euglycemic activity (`44-65%` normalization) indicates rodent oral absorption, but electrophilic chalcone instability and lack of human PK preclude chronic exposure modeling.
- **Safety Block Rationale**: Carries `BRENK:Michael_acceptor_1` and `BRENK:thioester` alerts alongside potent in vivo hypoglycemic TZD pharmacology (`44-65%` glucose normalization in ob/ob mice, `PMID:1588563`), posing covalent thiol-reactivity and PPARg/glitazone toxicity risks.
- **Verified Literature**: PMID:1588563