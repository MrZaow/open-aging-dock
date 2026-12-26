<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL113804 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — hsd11b1_CHEMBL113804 (CHEMBL113804)

- **Target**: `hsd11b1` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: Preclinical catalog steroid (`max_phase=None`, `oral=False`, PubChem CID `44340405`). ClinicalTrials.gov v2 returned 0 studies (`CHEMBL113804`); OpenFDA returned 404; EuropePMC returned 0 hits.
- **Human PK Parameters**: 0 human PK data (`Cmax`: none, `fu`: none, `%F`: none).
- **RDKit Physicochemical & Alert Profile**: MW 341.5 Da, ALogP 5.08, TPSA 46.26 A^2, HBD 1, HBA 3, RotB 1, Ro5 violations 1, QED 0.7244, PAINS [none], Brenk [isolated_alkene].
- **ChEMBL Bioactivity & Off-Target Liability**: Document `CHEMBL1130180` (`PMID:9379450`) shows potent inhibition of human testicular microsomal `Steroid 17-alpha-hydroxylase/17,20 lyase` (`CHEMBL3522`, `IC50 = 150.0 nM`, `pChEMBL 6.82`) and rat `CYP17A1` (`CHEMBL4430`, `IC50 = 1500.0 nM`, `93.0 %` inhibition).
- **PK/Safety Rationale**: Potent 150 nM human `CYP17A1` endocrine blockade coupled with an `ALogP 5.08` Ro5 violation, Brenk `isolated_alkene` alert, and 0 human PK precludes `hsd11b1` progression.