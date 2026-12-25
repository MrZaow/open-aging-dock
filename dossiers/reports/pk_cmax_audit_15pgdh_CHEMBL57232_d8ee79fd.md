<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL57232 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL57232 (CHEMBL57232)
- **Target**: `15pgdh` (15-hydroxyprostaglandin dehydrogenase) | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: ChEMBL `max_phase=None` (preclinical/catalog), ClinicalTrials.gov v2 hits=0, OpenFDA label hits=0, EuropePMC direct ID hits=0. Zero human PK studies exist: human `Cmax=N/A`, `fu=N/A`, `%F=N/A`, `t1/2=N/A`.
- **Physicochemical Profile (RDKit / PubChem CID:15290839)**: MW=341.46 Da, ALogP=4.81, TPSA=51.61 A^2, HBD=2, HBA=2, RotB=5, Ro5_violations=0, QED=0.6997, Alerts=[None (0 PAINS, 0 Brenk)]; PubChem XLogP=4.4.
- **Verified ChEMBL Bioactivities & Off-Targets**:
  - `Sodium-dependent serotonin transporter` (`Rattus norvegicus`): `Ki = 1.54 nM` (`pChEMBL = 8.81`, doc `CHEMBL1134143`, `PMID:11459653`).
  - `5-hydroxytryptamine receptor 1A` (`Homo sapiens`): `Inhibition = 41.0%`; `Adrenergic receptor alpha-1` (`Rattus norvegicus`): `32.0%` (`CHEMBL1134143`).
- **PK Reachability & Exposure Assessment**: Zero human trials or PK (`Cmax=N/A`, `fu=N/A`, `%F=N/A`). Lipophilic basic amine (ALogP 4.81, TPSA 51.61 A^2) favors CNS partitioning and high tissue distribution volume without human exposure data.
- **Safety Block Rationale**: Extremely potent off-target SERT inhibition (`Ki = 1.54 nM`, `pChEMBL = 8.81`) plus moderate `5-HT1A` (`41%`) and `alpha-1` adrenergic (`32%`) activity (`PMID:11459653`) preclude chronic non-CNS geroprotective use.
- **Verified Literature**: PMID:11459653