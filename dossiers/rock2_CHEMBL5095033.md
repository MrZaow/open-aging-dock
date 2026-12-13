## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `IBCASERTIB` (`CHEMBL5095033`, ChEMBL `CHEMBL5095033`, PubChem CID `49779393`, CAS `1256349-48-0`)
- **Atlas Metrics**: Phase `Phase 3`, Consensus Docking `-11.526 kcal/mol`, QED `0.3296`, GPU MD `STABLE_BINDER` (`3x100 ps`, `mean RMSD = 1.567 A`, `100.0%` persistence).

## Verified ChEMBL Pharmacology & Safety
- **Indications / Mechanisms**: `inds=['Neoplasms', 'Carcinoma, Hepatocellular', 'Small Cell Lung Carcinoma', 'Lymphoma, Non-Hodgkin']`, `mechs=[['Serine/threonine-protein kinase Aurora-B inhibitor', 'CHEMBL2185'], ['Vascular endothelial growth factor receptor inhibitor', 'CHEMBL2095227']]`, `hERG=[]`, `acts=[['Platelet-derived growth factor receptor alpha', 'IC50', '=', '7.0']]`
- **Evidence**: Blocks Aurora-B, VEGFR, and PDGFRA (IC50=7.0 nM) in cancer trials; severe antimitotic and anti-angiogenic toxicity.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Oncology multi-kinase Aurora-B/VEGFR/PDGFRA inhibitor (Ibcasertib, PDGFRA IC50=7.0 nM, QED 0.3296) for HCC/SCLC.