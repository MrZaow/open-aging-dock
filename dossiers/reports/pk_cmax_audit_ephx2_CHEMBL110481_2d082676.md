<!-- task_key=pk_cmax_audit:ephx2_CHEMBL110481 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — ephx2_CHEMBL110481 (CHEMBL110481)

- **Target**: `ephx2` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: Preclinical catalog compound (`max_phase=None`, `oral=False`, PubChem CID `14726560`). ClinicalTrials.gov v2 returned 0 studies (`CHEMBL110481`); OpenFDA returned 404; EuropePMC returned 0 hits.
- **Human PK Parameters**: 0 human PK data (`Cmax`: none, `fu`: none, `%F`: none).
- **RDKit Physicochemical & Alert Profile**: MW 374.48 Da, ALogP 5.79, TPSA 65.98 A^2, HBD 2, HBA 2, RotB 3, Ro5 violations 1, QED 0.6095, PAINS [none], Brenk [none].
- **ChEMBL Bioactivity & Off-Target Liability**: Document `CHEMBL1128509` (`PMID:7636879`) reports potent retinoic acid receptor (RAR) binding inhibition in human promyelocytic leukemia HL-60 cells (`IC50 = 19.0 nM`, `pChEMBL 7.72`, `CHEMBL799682`) and functional differentiation activity (`ED1/3 = 9E-10 M`, `CHEMBL655804`).
- **PK/Safety Rationale**: Sub-nanomolar/nanomolar nuclear RAR pharmacology (teratogenicity/mucocutaneous/hepatic liability) combined with high lipophilicity (`ALogP 5.79`, 1 Ro5 violation) and 0 human PK triggers `PK_SAFETY_BLOCK`.