### Identity & Structural Profile
- **Compound**: `SULOFENUR` (`CHEMBL7643`, PubChem `CID 60417`, CAS `110311-27-8`, ChEMBL `max_phase = 2.0`, SMILES `O=C(Nc1ccc(Cl)cc1)NS(=O)(=O)c1ccc2c(c1)CCC2`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-9.893 kcal/mol`, MD `STABLE_BINDER` near `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, NAD302_A, PHE185_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Clinical Failure & Cytotoxicity**: Despite misleadingly clean Ro5/QED (`0.89`, MW `350.83`, `ALogP 3.34`, `PAINS = 0`, `0/177` active PubChem assays), `CHEMBL7643` is the discontinued Phase 2 oncology diarylsulfonylurea **Sulofenur**, showing potent antiproliferative cytotoxicity in ChEMBL (`CHEMBL1201862`: **`Hs-578T GI50 = 208.93 nM`**, **`HL-60 GI50 = 2,404.36 nM`**, `K562 GI50 = 10,232.9 nM`, `A549 IC50 = 11,340 nM` `CHEMBL1159151`). Clinical Phase 2 trials documented dose-limiting **methemoglobinemia and hemolytic anemia** driven by metabolic release of `p`-chloroaniline (`0` PubMed 15-PGDH links).

### Verdict: REJECTED_CLINICAL_SAFETY
Cytotoxic Phase 2 anticancer agent Sulofenur (`Hs-578T GI50 209 nM`) with clinical hemolytic anemia/methemoglobinemia toxicity from `p`-chloroaniline formation.