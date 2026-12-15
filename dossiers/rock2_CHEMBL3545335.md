## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `AG-13958` (`CHEMBL3545335`, ChEMBL `CHEMBL3545335`, PubChem CID `9934283`, CAS `319460-94-1`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.348 kcal/mol`, QED `0.3144`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 1.953 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=[]`, `mechs=[['Vascular endothelial growth factor receptor inhibitor', 'CHEMBL2095227']]`, `hERG=[]`, `acts=[['Vascular endothelial growth factor receptor 2', 'Ki', '=', '0.04'], ['Fibroblast growth factor receptor 1', 'Ki', '=', '79.0'], ['NON-PROTEIN TARGET', 'IC50', '=', '4.0'], ['NON-PROTEIN TARGET', 'IC50', '=', '8.4']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL3545335`, `CAS 319460-94-1`, `CID 9934283`) shows **AG-13958** (`AG-013958`) potently inhibits `VEGFR2` (`Ki = 0.04 nM`) and `FGFR1` (`Ki = 79.0 nM`), evaluated via intravitreal/sub-Tenon ocular administration for AMD (`oral=False`, `QED 0.3144`, `ALogP 5.31`, `Ro5=1`). Systemic VEGFR2/FGFR1 blockade causes hypertension, proteinuria, hemorrhage, and impaired vascular repair.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Picomolar VEGFR2/FGFR1 tyrosine kinase inhibitor (AG-13958, VEGFR2 Ki=0.04 nM, ALogP=5.31, QED 0.3144) developed for ocular injection — anti-angiogenic toxicity.