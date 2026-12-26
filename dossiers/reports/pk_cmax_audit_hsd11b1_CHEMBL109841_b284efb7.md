<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL109841 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — hsd11b1_CHEMBL109841 (CHEMBL109841)

- **Target**: `hsd11b1` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: Preclinical catalog steroid (`max_phase=None`, `oral=False`, PubChem CID `17388763`). ClinicalTrials.gov v2 returned 0 studies (`CHEMBL109841`); OpenFDA returned 404; EuropePMC returned 0 hits.
- **Human PK Parameters**: 0 human PK data (`Cmax`: none, `fu`: none, `%F`: none).
- **RDKit Physicochemical & Alert Profile**: MW 378.44 Da, ALogP 1.65, TPSA 94.83 A^2, HBD 3, HBA 5, RotB 2, Ro5 violations 0, QED 0.6792, PAINS [none], Brenk [none].
- **ChEMBL Bioactivity & Off-Target Liability**: Document `CHEMBL1122453` (`PMID:6827553`) reports strong glucocorticoid agonist activity in the rat granuloma assay (`CHEMBL376`, `CHEMBL790957`) with `Potency = 17.7` relative to hydrocortisone and hydrocortisone 21-acetate.
- **PK/Safety Rationale**: A 17.7x-hydrocortisone glucocorticoid agonist functionally opposes `hsd11b1` inhibition (which aims to lower intracellular cortisol) and poses severe Cushingoid, sarcopenic, and mineralocorticoid toxicities without human PK.