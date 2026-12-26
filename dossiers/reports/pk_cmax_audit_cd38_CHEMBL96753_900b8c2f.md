<!-- task_key=pk_cmax_audit:cd38_CHEMBL96753 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — cd38_CHEMBL96753 (CHEMBL96753)

- **Target**: `cd38` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: Preclinical catalog molecule (`max_phase=None`, `oral=False`, PubChem CID `44326561`). ClinicalTrials.gov v2 returned 0 studies (`CHEMBL96753`); OpenFDA returned 404; EuropePMC returned 0 hits.
- **Human PK Parameters**: 0 human PK data (`Cmax`: none, `fu`: none, `%F`: none).
- **RDKit Physicochemical & Alert Profile**: MW 348.88 Da, ALogP 4.98, TPSA 24.06 A^2, HBD 2, HBA 2, RotB 2, Ro5 violations 0, QED 0.6824, PAINS [none], Brenk [none].
- **ChEMBL Bioactivity & Off-Target Liability**: Document `CHEMBL1129044` (`PMID:8709108`) reports sub-nanomolar binding to `5-hydroxytryptamine receptor 2B` (`CHEMBL323`, `-Log KB = 9.16`) in rat stomach fundus.
- **PK/Safety Rationale**: Borderline lipophilicity (`ALogP 4.98`), very low `TPSA 24.06 A^2` (BBB-penetrant profile), zero human PK/Cmax, and sub-nanomolar `5-HT2B` off-target pharmacology pose unacceptable serotonergic/cardiac safety risk.