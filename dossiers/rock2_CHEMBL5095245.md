## Target & Candidate Overview
- **Target**: `rock2` (`CHEMBL2973`) | **Candidate**: `NESUPARIB` (`CHEMBL5095245`, ChEMBL `CHEMBL5095245`, PubChem CID `124134768`, CAS `2055357-64-5`)
- **Atlas Metrics**: Phase `Phase 2`, Consensus Docking `-10.454 kcal/mol`, QED `0.7023`, GPU MD `STABLE_BINDER` (`1x50 ps`, `mean RMSD = 2.673 A`, `100.0%` persistence).

## Verified ChEMBL / PubChem Pharmacology & Safety
- **Indications / Mechanisms / Assays**: `inds=['Neoplasms', 'Ovarian Neoplasms', 'Carcinoma, Pancreatic Ductal']`, `mechs=[]`, `hERG=[]`, `acts=[['Poly [ADP-ribose] polymerase 1', 'IC50', '=', '2.35'], ['Non-receptor tyrosine-protein kinase TNK1', 'IC50', '=', '5.07'], ['Activated CDC42 kinase 1', 'IC50', '=', '1.48']]`, `ROCK2_lit_hits=0`
- **Evidence**: ChEMBL (`CHEMBL5095245`, `CAS 2055357-64-5`, `CID 124134768`) shows **Nesuparib** (`JPI-547`) potently inhibits `PARP1` (`IC50 = 2.35 nM`), `TNK1` (`5.07 nM`), and `ACK1` (`1.48 nM`) in `Ovarian Neoplasms`, `Pancreatic Ductal Carcinoma`, and `Endometrial Cancer`. Chronic PARP DNA-repair inhibition induces myelosuppression and MDS/AML risks.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Oncology PARP1/TNK1/ACK1 inhibitor (Nesuparib / JPI-547, PARP1 IC50=2.35 nM, TNK1=5.07 nM, ACK1=1.48 nM) for ovarian/pancreatic cancer — DNA-repair toxicity.