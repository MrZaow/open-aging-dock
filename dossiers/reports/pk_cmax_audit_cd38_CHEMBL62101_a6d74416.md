<!-- task_key=pk_cmax_audit:cd38_CHEMBL62101 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — cd38_CHEMBL62101 (CHEMBL62101)

- **Target**: `cd38` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: Preclinical catalog molecule (`max_phase=None`, `oral=False`, PubChem CID `14459975`). ClinicalTrials.gov v2 returned 0 studies (`CHEMBL62101`, `DQQZOHGQJHCLJC-UHFFFAOYSA-N`); OpenFDA returned 404; EuropePMC returned 0 hits.
- **Human PK Parameters**: 0 human PK data (`Cmax`: none, `fu`: none, `%F`: none).
- **RDKit Physicochemical & Alert Profile**: MW 394.4 Da, ALogP 4.83, TPSA 49.41 A^2, HBD 1, HBA 3, RotB 2, Ro5 violations 0, QED 0.6336, PAINS [none], Brenk [beta-keto/anhydride].
- **ChEMBL Bioactivity & Off-Target Liability**: Document `CHEMBL1125134` (`PMID:2113951`) reports potent Cyclooxygenase inhibition (`CHEMBL2095157`, `IC50 = 200.0 nM`, `pChEMBL 6.70`) and 5-lipoxygenase inhibition (`CHEMBL312`, `IC50 = 1600.0 nM`, `pChEMBL 5.80`) in rat RBL-1 cells, plus `52.0 %` rat foot edema inhibition at `33 mg/kg po` (`CHEMBL376`).
- **PK/Safety Rationale**: Zero human PK/Cmax data, high lipophilicity (`ALogP 4.83`), Brenk `beta-keto/anhydride` alert, and potent 200 nM COX off-target activity (GI/renal/CV risk on chronic dosing) trigger `PK_SAFETY_BLOCK`.