<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL59748 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL59748 (CHEMBL59748)
- **Target**: `15pgdh` (15-hydroxyprostaglandin dehydrogenase) | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: ChEMBL `max_phase=None` (preclinical/catalog), ClinicalTrials.gov v2 hits=0, OpenFDA label hits=0, EuropePMC direct ID hits=0. Zero human PK studies exist: human `Cmax=N/A`, `fu=N/A`, `%F=N/A`, `t1/2=N/A`.
- **Physicochemical Profile (RDKit / PubChem CID:44303712)**: MW=363.35 Da, ALogP=3.43, TPSA=75.44 A^2, HBD=1, HBA=4, RotB=2, Ro5_violations=0, QED=0.7081, Alerts=[BRENK:beta-keto/anhydride]; PubChem XLogP=2.9.
- **Verified ChEMBL Bioactivities & Off-Targets**:
  - `Cyclooxygenase` (`Rattus norvegicus`): `IC50 = 7200.0 nM` (`pChEMBL = 5.14`, doc `CHEMBL1125134`, `PMID:2113951`).
  - `Polyunsaturated fatty acid 5-lipoxygenase` (`Rattus norvegicus`): `IC50 = 2800.0 nM` (`pChEMBL = 5.55`, `CHEMBL1125134`).
  - `Rattus norvegicus` foot edema assay: `Inhibition = 43.0%` (`CHEMBL1125134`, `PMID:2113951`).
- **PK Reachability & Exposure Assessment**: Zero human trials or PK (`Cmax=N/A`, `fu=N/A`, `%F=N/A`). In vivo rat foot edema inhibition (`43.0%`) reflects oral rodent anti-inflammatory exposure, without human PK characterization.
- **Safety Block Rationale**: Carries `BRENK:beta-keto/anhydride` structural alert and dual `COX` (`7.2 uM`) / `5-LOX` (`2.8 uM`) inhibition (`PMID:2113951`), directly blocking prostaglandin synthesis (mechanistically antagonistic to 15-PGDH elevation of PGE2) with NSAID-like GI/renal risks.
- **Verified Literature**: PMID:2113951