<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL55722 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL55722 (CHEMBL55722)
- **Target**: `15pgdh` (15-hydroxyprostaglandin dehydrogenase) | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: ChEMBL `max_phase=None` (preclinical/catalog), ClinicalTrials.gov v2 hits=0, OpenFDA label hits=0, EuropePMC direct ID hits=0. Zero human PK studies exist: human `Cmax=N/A`, `fu=N/A`, `%F=N/A`, `t1/2=N/A`.
- **Physicochemical Profile (RDKit / PubChem CID:44298918)**: MW=307.44 Da, ALogP=4.55, TPSA=42.82 A^2, HBD=1, HBA=2, RotB=2, Ro5_violations=0, QED=0.884, Alerts=[None (0 PAINS, 0 Brenk)]; PubChem XLogP=4.
- **Verified ChEMBL Bioactivities & Off-Targets**:
  - `Sodium-dependent serotonin transporter` (`Rattus norvegicus`): `Ki = 152.0 nM` (`pChEMBL = 6.82`, doc `CHEMBL1134143`, `PMID:11459653`).
  - `5-hydroxytryptamine receptor 1A` (`Homo sapiens`): `Inhibition = 0.0%`; `Adrenergic receptor alpha-1` (`Rattus norvegicus`): `14.0%` (`CHEMBL1134143`).
- **PK Reachability & Exposure Assessment**: Zero human trials or PK (`Cmax=N/A`, `fu=N/A`, `%F=N/A`). Low TPSA (`42.82 A^2`), 1 HBD, and high lipophilicity (ALogP 4.55) predict high BBB permeability and CNS accumulation rather than peripheral 15-PGDH selectivity.
- **Safety Block Rationale**: Potent nanomolar off-target inhibition of the serotonin transporter (`SERT Ki = 152.0 nM`, `PMID:11459653`) in a CNS-penetrant SSRI scaffold creates unacceptable neuropsychiatric and serotonergic off-target risks for chronic peripheral 15-PGDH inhibition.
- **Verified Literature**: PMID:11459653