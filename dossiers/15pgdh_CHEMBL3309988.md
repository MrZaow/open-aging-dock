### Identity & Structural Profile
- **Compound**: `CHEMBL3309988` (PubChem `CID 51036893`, SMILES `Nc1nc2c3ccc(F)cc3nc(Cc3ccc4c(c3)OCO4)n2n1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-10.447 kcal/mol`, MD `STABLE_BINDER` near `GLN148_A, GLY184_A, LEU139_A, MET143_A, MET213_A, NAD302_A, PHE185_A, PRO144_A, SER138_A, THR246_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Physicochemical Profile**: MW `337.31`, `ALogP = 2.32`, `0` Ro5 violations, QED `0.60`, `PAINS = 0`, `0` alerts (`0/3` active PubChem assays, `0` PubMed 15-PGDH links).
- **ChEMBL Oncology & Chaperone Liability**: Despite clean Ro5/PAINS flags, ChEMBL (`CHEMBL3352169`) proves `CHEMBL3309988` is a sub-micromolar **Heat shock protein HSP 90-beta inhibitor (`Ki = 690.0 nM`)** exhibiting **`A2780 cytotoxicity IC50 = 5,047.0 nM`**. Systemic Hsp90 blockade disrupts proteostasis broadly and produces hepatotoxicity/ocular toxicity unacceptable for anti-aging 15-PGDH use.

### Verdict: REJECTED_CLINICAL_SAFETY
Hsp90-beta inhibition (`Ki 690 nM`) and cellular cytotoxicity (`A2780 IC50 5.05 uM` in `CHEMBL3352169`) disqualify `CHEMBL3309988` despite clean PAINS/MD metrics.