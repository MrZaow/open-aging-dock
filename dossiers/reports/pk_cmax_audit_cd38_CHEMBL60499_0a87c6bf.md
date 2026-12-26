<!-- task_key=pk_cmax_audit:cd38_CHEMBL60499 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — cd38_CHEMBL60499 (CHEMBL60499)

- **Target**: `cd38` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: Preclinical catalog molecule (`max_phase=None`, `oral=False`, PubChem CID `14783928`). ClinicalTrials.gov v2 returned 0 studies (`CHEMBL60499`); OpenFDA returned 404; EuropePMC returned 0 hits for `"CHEMBL60499"`.
- **Human PK Parameters**: 0 human PK data (`Cmax`: none, `fu`: none, `%F`: none).
- **RDKit Physicochemical & Alert Profile**: MW 397.41 Da, ALogP 4.03, TPSA 62.3 A^2, HBD 1, HBA 4, RotB 2, Ro5 violations 0, QED 0.6643, PAINS [none], Brenk [beta-keto/anhydride].
- **ChEMBL Bioactivity & Off-Target Liability**: Document `CHEMBL1125134` (`PMID:2113951`) reports dual arachidonic acid pathway inhibition in rat RBL-1 cells: 5-lipoxygenase (`CHEMBL312`, `IC50 = 1400.0 nM`, `pChEMBL 5.85`) and Cyclooxygenase (`CHEMBL2095157`, `IC50 = 3500.0 nM`, `pChEMBL 5.46`), with `19.0 %` inhibition of rat foot edema at `33 mg/kg po` (`CHEMBL376`).
- **PK/Safety Rationale**: Absence of human PK/Cmax combined with a Brenk `beta-keto/anhydride` reactive structural alert and dual COX/5-LOX off-target activity precludes chronic `cd38` longevity advancement.