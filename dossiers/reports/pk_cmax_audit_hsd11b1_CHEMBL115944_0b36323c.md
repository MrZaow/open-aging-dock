<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL115944 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — hsd11b1_CHEMBL115944 (CHEMBL115944)

- **Target**: `hsd11b1` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: Preclinical catalog steroid (`max_phase=None`, `oral=False`, PubChem CID `44340421`). ClinicalTrials.gov v2 returned 0 studies (`CHEMBL115944`); OpenFDA returned 404; EuropePMC returned 0 hits.
- **Human PK Parameters**: 0 human PK data (`Cmax`: none, `fu`: none, `%F`: none).
- **RDKit Physicochemical & Alert Profile**: MW 340.51 Da, ALogP 4.82, TPSA 48.91 A^2, HBD 2, HBA 2, RotB 1, Ro5 violations 0, QED 0.7203, PAINS [none], Brenk [isolated_alkene].
- **ChEMBL Bioactivity & Off-Target Liability**: Document `CHEMBL1130180` (`PMID:9379450`) reports potent inhibition of human testicular microsomal `Steroid 17-alpha-hydroxylase/17,20 lyase` (`CHEMBL3522`, `IC50 = 150.0 nM`, `pChEMBL 6.82`) and rat `CYP17A1` (`CHEMBL4430`, `IC50 = 1500.0 nM`, `92.0 %` inhibition).
- **PK/Safety Rationale**: Potent 150 nM human `CYP17A1` blockade causing severe adrenal/endocrine toxicity, paired with a Brenk `isolated_alkene` alert and zero human PK/Cmax, mandates `PK_SAFETY_BLOCK`.