<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL104218 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — hsd11b1_CHEMBL104218 (CHEMBL104218)

- **Target**: `hsd11b1` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: Preclinical catalog compound (`max_phase=None`, `oral=False`, PubChem CID `44335834`). ClinicalTrials.gov v2 returned 0 studies (`CHEMBL104218`, `OMHOOFKINHBDCB-FWMAMRLESA-N`); OpenFDA returned 404; EuropePMC returned 0 hits.
- **Human PK Parameters**: 0 human PK data (`Cmax`: none, `fu`: none, `%F`: none).
- **RDKit Physicochemical & Alert Profile**: MW 354.41 Da, ALogP 5.02, TPSA 34.14 A^2, HBD 0, HBA 2, RotB 0, Ro5 violations 1, QED 0.612, PAINS [none], Brenk [none].
- **ChEMBL Bioactivity & Off-Target Liability**: Document `CHEMBL1129816` (`Bioorg Med Chem Lett 1997`, DOI `10.1016/S0960-894X(97)10156-1`) reports potent in vitro inhibition of steroid 5-alpha-reductase: `Ki = 28.8 nM` (`pChEMBL 7.54`, `CHEMBL805428`) and `Ki = 95.2 nM` (`pChEMBL 7.02`, `CHEMBL805429`).
- **PK/Safety Rationale**: Potent nanomolar steroid 5-alpha-reductase off-target inhibition (endocrine/teratogenic liability) plus lipophilicity Ro5 violation (`ALogP 5.02`) and zero human PK/Cmax support `PK_SAFETY_BLOCK`.