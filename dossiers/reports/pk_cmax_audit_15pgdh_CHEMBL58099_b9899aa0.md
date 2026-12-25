<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL58099 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: 15pgdh_CHEMBL58099 (CHEMBL58099)
- **Target**: `15pgdh` (15-hydroxyprostaglandin dehydrogenase) | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: ChEMBL `max_phase=None` (preclinical/catalog), ClinicalTrials.gov v2 hits=0, OpenFDA label hits=0, EuropePMC direct ID hits=0. Zero human PK studies exist: human `Cmax=N/A`, `fu=N/A`, `%F=N/A`, `t1/2=N/A`.
- **Physicochemical Profile (RDKit / PubChem CID:14198567)**: MW=381.43 Da, ALogP=3.92, TPSA=39.34 A^2, HBD=1, HBA=2, RotB=4, Ro5_violations=0, QED=0.7441, Alerts=[None (0 PAINS, 0 Brenk)]; PubChem XLogP=3.4.
- **Verified ChEMBL Bioactivities & Off-Targets**:
  - `D(2) dopamine receptor` (`Rattus norvegicus`): `Ki = 120.0 nM` (`pChEMBL = 6.92`, doc `CHEMBL1123975`, `PMID:2902226`).
  - `Dopamine receptor` (`Mus musculus` oral apomorphine test): `ED50 = 18.0 mg/kg`; `Rattus norvegicus`: `ED50 = 34.0 mg/kg` (`CHEMBL1123975`).
- **PK Reachability & Exposure Assessment**: Zero human trials or PK (`Cmax=N/A`, `fu=N/A`, `%F=N/A`). Very low TPSA (`39.34 A^2`) and oral rodent CNS activity (`ED50 = 18-34 mg/kg`) demonstrate oral absorption and high BBB penetration.
- **Safety Block Rationale**: Potent nanomolar Dopamine D2 receptor antagonism (`Ki = 120.0 nM`) and in vivo oral antipsychotic pharmacology (`ED50 = 18.0 mg/kg` in mice, `PMID:2902226`) present severe CNS neuroleptic and extrapyramidal off-target liabilities.
- **Verified Literature**: PMID:2902226