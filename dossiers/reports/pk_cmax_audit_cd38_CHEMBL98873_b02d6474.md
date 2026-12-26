<!-- task_key=pk_cmax_audit:cd38_CHEMBL98873 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — cd38_CHEMBL98873 (CHEMBL98873)

- **Target**: `cd38` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: Preclinical catalog molecule (`max_phase=None`, `oral=False`, PubChem CID `44329395`). ClinicalTrials.gov v2 returned 0 studies (`CHEMBL98873`); OpenFDA returned 404; EuropePMC returned 0 hits.
- **Human PK Parameters**: 0 human PK data (`Cmax`: none, `fu`: none, `%F`: none).
- **RDKit Physicochemical & Alert Profile**: MW 332.49 Da, ALogP 4.51, TPSA 15.27 A^2, HBD 1, HBA 2, RotB 0, Ro5 violations 0, QED 0.7632, PAINS [none], Brenk [none].
- **ChEMBL Bioactivity & Off-Target Liability**: Document `CHEMBL1131267` (`PMID:9873641`) reports cytotoxicity against human brain tumor cell lines: `D283 Med` (`CHEMBL614476`, `LC50 = 20000.0 nM`), `T98G` (`CHEMBL614775`, `LC50 = 20000.0 nM`), and `A 172` (`CHEMBL614512`, `LC50 = 25000.0 nM`).
- **PK/Safety Rationale**: Very low `TPSA 15.27 A^2` and `ALogP 4.51` drive high CNS exposure; combined with micromolar cytotoxic anticancer activity and 0 human PK/safety data, chronic `cd38` dosing is blocked.