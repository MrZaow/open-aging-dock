<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL113407 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — hsd11b1_CHEMBL113407 (CHEMBL113407)

- **Target**: `hsd11b1` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: Preclinical catalog steroid (`max_phase=None`, `oral=False`, PubChem CID `44340275`). ClinicalTrials.gov v2 returned 0 studies (`CHEMBL113407`); OpenFDA returned 404; EuropePMC returned 0 hits.
- **Human PK Parameters**: 0 human PK data (`Cmax`: none, `fu`: none, `%F`: none).
- **RDKit Physicochemical & Alert Profile**: MW 338.5 Da, ALogP 4.62, TPSA 41.79 A^2, HBD 0, HBA 3, RotB 1, Ro5 violations 0, QED 0.6878, PAINS [none], Brenk [none].
- **ChEMBL Bioactivity & Off-Target Liability**: Document `CHEMBL1130180` (`PMID:9379450`) reports inhibition of human testicular microsomal `Steroid 17-alpha-hydroxylase/17,20 lyase` (`CHEMBL3522`, `IC50 = 400.0 nM`, `pChEMBL 6.40`) and rat testicular `CYP17A1` (`CHEMBL4430`, `IC50 = 1500.0 nM`, `44.0 %` inhibition).
- **PK/Safety Rationale**: Potent 400 nM human `CYP17A1` inhibition disrupts adrenal steroidogenesis and androgen biosynthesis (mineralocorticoid excess/endocrine toxicity), blocking chronic `hsd11b1` use.