<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL7358 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL7358 (CHEMBL7358)
- **Target**: `15pgdh` (15-hydroxyprostaglandin dehydrogenase) | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: ChEMBL `max_phase=None` (preclinical/catalog), ClinicalTrials.gov v2 hits=0, OpenFDA label hits=0, EuropePMC direct ID hits=0. Zero human PK studies exist: human `Cmax=N/A`, `fu=N/A`, `%F=N/A`, `t1/2=N/A`.
- **Physicochemical Profile (RDKit / PubChem CID:599797)**: MW=361.33 Da, ALogP=2.74, TPSA=106.92 A^2, HBD=3, HBA=5, RotB=3, Ro5_violations=0, QED=0.6649, Alerts=[None (0 PAINS, 0 Brenk)]; PubChem XLogP=2.5.
- **Verified ChEMBL Bioactivities & Off-Targets**:
  - `Dihydrofolate reductase` (`Homo sapiens`): `log(1/C) = 6.59` (~257 nM, doc `CHEMBL3272031`, `PMID:1271401`).
  - `Dihydrofolate reductase` (`Rattus norvegicus`): `Log 1/C = 6.59` (docs `CHEMBL1122689`, `PMID:6737433`; `CHEMBL1122259`, `PMID:6864738`).
- **PK Reachability & Exposure Assessment**: Zero human trials or PK (`Cmax=N/A`, `fu=N/A`, `%F=N/A`). Moderately polar Ro5-compliant antifolate scaffold (TPSA 106.92 A^2, 3 HBD, ALogP 2.74) with uncharacterized human oral absorption and clearance.
- **Safety Block Rationale**: Potent sub-micromolar inhibition of human and rat `Dihydrofolate reductase` (`log(1/C) = 6.59`, `PMID:1271401`, `PMID:6737433`, `PMID:6864738`) confers classic cytotoxic antifolate risks (myelosuppression, mucositis, teratogenicity) incompatible with chronic dosing.
- **Verified Literature**: PMID:1271401, PMID:6737433, PMID:6864738