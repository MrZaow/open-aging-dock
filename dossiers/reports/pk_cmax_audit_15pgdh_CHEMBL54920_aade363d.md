<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL54920 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL54920 (CHEMBL54920)
- **Target**: `15pgdh` (15-hydroxyprostaglandin dehydrogenase) | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: ChEMBL `max_phase=None` (preclinical/catalog), ClinicalTrials.gov v2 hits=0, OpenFDA label hits=0, EuropePMC direct ID hits=0. Zero human PK studies exist: human `Cmax=N/A`, `fu=N/A`, `%F=N/A`, `t1/2=N/A`.
- **Physicochemical Profile (RDKit / PubChem CID:14456683)**: MW=404.49 Da, ALogP=4.8, TPSA=72.2 A^2, HBD=1, HBA=5, RotB=6, Ro5_violations=0, QED=0.6389, Alerts=[BRENK:thioester]; PubChem XLogP=5.1.
- **Verified ChEMBL Bioactivities & Off-Targets**:
  - `Mus musculus` blood glucose normalization: `84.0%`, `74.0%`, and `29.0%` (doc `CHEMBL1126043`, `PMID:1588563`).
- **PK Reachability & Exposure Assessment**: Zero human clinical trials or PK (`Cmax=N/A`, `fu=N/A`, `%F=N/A`). High lipophilicity (ALogP 4.80) and potent oral ob/ob mouse glucose normalization (`74-84%`) suggest rodent oral bioavailability, but without human PK/Cmax data.
- **Safety Block Rationale**: Blocked by `BRENK:thioester` TZD structural alert and potent in vivo hypoglycemic TZD pharmacology (`84.0%` glucose normalization in ob/ob mice, `PMID:1588563`), carrying glitazone-class heart failure, edema, bone loss, and hepatotoxicity liabilities.
- **Verified Literature**: PMID:1588563