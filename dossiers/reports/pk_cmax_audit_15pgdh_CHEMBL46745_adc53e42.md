<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL46745 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL46745 (CHEMBL46745)
- **Target**: `15pgdh` (15-hydroxyprostaglandin dehydrogenase) | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: ChEMBL `max_phase=None` (preclinical/catalog), ClinicalTrials.gov v2 hits=0, OpenFDA label hits=0, EuropePMC direct ID hits=0. Zero human PK studies exist: human `Cmax=N/A`, `fu=N/A`, `%F=N/A`, `t1/2=N/A`.
- **Physicochemical Profile (RDKit / PubChem CID:465670)**: MW=349.36 Da, ALogP=4.07, TPSA=55.4 A^2, HBD=1, HBA=3, RotB=6, Ro5_violations=0, QED=0.6826, Alerts=[None (0 PAINS, 0 Brenk)]; PubChem XLogP=4.2.
- **Verified ChEMBL Bioactivities & Off-Targets**:
  - HIV-1 reverse transcriptase (`Human immunodeficiency virus 1`): `IC50 = 0.003 ug/mL` (~8.6 nM, doc `CHEMBL1128355`, `PMID:7538590`).
  - HIV-1 antiviral (`Human immunodeficiency virus 1`): `IC50 = 0.09 ug/mL`; `C8166` assays: `IC50 = 0.006 ug/mL` and `0.014 ug/mL` (`CHEMBL1128355`).
  - Human `MT4` cell cytotoxicity: `IC50 = 10.0 ug/mL` (`CHEMBL1128355`, `PMID:7538590`).
- **PK Reachability & Exposure Assessment**: No human PK, Cmax, plasma protein binding (`fu`), or oral bioavailability (`%F`) data are available (`0` ClinicalTrials.gov / OpenFDA records). Lipophilic Ro5-compliant profile (ALogP 4.07, TPSA 55.40 A^2) supports passive permeation without verified chronic exposure.
- **Safety Block Rationale**: Potent nanomolar off-target HIV-1 RT inhibition (`0.003 ug/mL`) and human T-cell line cytotoxicity (`MT4 IC50 = 10.0 ug/mL`, `C8166 IC50 = 0.006-0.014 ug/mL`) disqualify `CHEMBL46745` from chronic geroprotective dosing.
- **Verified Literature**: PMID:7538590