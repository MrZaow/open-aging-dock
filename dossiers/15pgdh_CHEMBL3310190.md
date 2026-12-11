### Identity & Structural Profile
- **Compound**: `CHEMBL3310190` (PubChem `CID 118706334`, SMILES `O=C(Nc1ccc(-c2ccc3c(c2)CCCC3)oc1=O)c1ccccc1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-9.872 kcal/mol`, MD `STABLE_BINDER` near `ALA146_A, GLN147_A, GLN148_A, GLY184_A, ILE210_A, LEU139_A, MET213_A, NAD301_A, PHE185_A, PRO144_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Bioactivity & Cytotoxicity Window**: MW `345.40`, `ALogP = 4.44`, `0` Ro5, QED `0.76`, `PAINS = 0`, `0/6` active PubChem assays, `0` PubMed 15-PGDH links. ChEMBL `non_nm_activities` (`CHEMBL3351261`) shows moderate cellular growth inhibition across **MCF7 (`IC50 = 27.5 ug/mL`, `~79.6 uM`)**, **HepG2 (`29.3 ug/mL`, `~84.8 uM`)**, and **HeLa (`38.3 ug/mL`, `~111 uM`)** on the 3-benzamido-2-pyrone core. Requires sub-micromolar (`< 1,000 nM`) recombinant 15-PGDH potency to establish an adequate safety window.

### Verdict: UNCERTAIN_NEEDS_DATA
High-micromolar HepG2/MCF7 cytotoxicity (`27.5–29.3 ug/mL`) and unvalidated 15-PGDH `IC50` require enzymatic confirmation and GSH stability testing of the 2-pyrone ring.