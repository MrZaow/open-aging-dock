<!-- task_key=pk_cmax_audit:cd38_CHEMBL95562 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — cd38_CHEMBL95562 (CHEMBL95562)

- **Target**: `cd38` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: Preclinical catalog molecule (`max_phase=None`, `oral=False`, PubChem CID `286807`). ClinicalTrials.gov v2 returned 0 studies (`CHEMBL95562`); OpenFDA returned 404; EuropePMC returned 0 hits.
- **Human PK Parameters**: 0 human PK data (`Cmax`: none, `fu`: none, `%F`: none).
- **RDKit Physicochemical & Alert Profile**: MW 390.45 Da, ALogP 2.07, TPSA 144.92 A^2, HBD 4, HBA 7, RotB 4, Ro5 violations 0, QED 0.6313, PAINS [none], Brenk [none].
- **ChEMBL Bioactivity & Off-Target Liability**: Document `CHEMBL1125208` (`PMID:1895302`) reports potent inhibition of Dihydrofolate reductase (`CHEMBL4564`) from L1210 leukemia tumors (`Log 1/C = 8.19`).
- **PK/Safety Rationale**: Nanomolar antifolate/DHFR off-target potency carries severe myelosuppression and teratogenicity liabilities, compounded by high polar surface area (`TPSA 144.92 A^2` > 140 A^2) indicating poor passive oral permeability and zero human PK.