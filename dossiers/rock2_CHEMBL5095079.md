## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `POVORCITINIB` (`CHEMBL5095079`, ChEMBL `CHEMBL5095079`, PubChem CID `86280672`, CAS `1637677-22-5`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-10.554 kcal/mol`, QED `0.4918`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 2.065 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Vitiligo', 'Hidradenitis Suppurativa', 'Asthma', 'Prurigo']`, `mechs=[]`, `hERG=[]`, `acts=[['Tyrosine-protein kinase JAK1', 'IC50', '<', '300.0'], ['Tyrosine-protein kinase Mer', 'IC50', '=', '2000.0'], ['Tyrosine-protein kinase receptor UFO', 'IC50', '=', '2000.0']]`
- **Evidence**: Inhibits JAK1 (<300 nM; Mer/Axl 2000 nM) for vitiligo/HS/asthma; chronic systemic JAK inhibition carries boxed-class immunosuppressive/thromboembolic safety risks.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Systemic JAK1 immunosuppressant (Povorcitinib, JAK1 IC50<300 nM) carrying JAK-class serious infection, MACE, malignancy, and thrombosis risks.