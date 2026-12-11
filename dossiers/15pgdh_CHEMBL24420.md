### Identity & Structural Profile
- **Compound**: `CHEMBL24420` (PubChem `CID 44275008`, SMILES `O=C(Nc1cn(-c2cccc(C(F)(F)F)c2)cn1)ON1C(=O)CCC1=O`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-9.942 kcal/mol`, MD `STABLE_BINDER` near `GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, SER138_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Activated NHS Carbamate Covalent Warhead**: Despite deceptive QED (`0.84`, MW `368.27`, `ALogP 2.50`, `PAINS = 0`), Beaker catches **`Glaxo:R25 Triacyloximes`**, **`MLSMR:triacyloxime`**, **`Dundee:phthalimide`**, and **`MLSMR:Hetero_hetero`** for the N-hydroxysuccinimide O-carbamoyl ester (`-NH-C(=O)-O-N(succinimide)`). ChEMBL `non_nm_activities` (`CHEMBL1123501`) proves rapid covalent enzyme inactivation of **Neutrophil elastase (`kobs/[I] = 13,500.0 M-1 s-1`)**; activated NHS esters nonspecifically carbamoylate serum proteins, lysines, and proteases (`0` PubMed 15-PGDH links).

### Verdict: REJECTED_CLINICAL_SAFETY
Reactive N-hydroxysuccinimide carbamate suicide inactivator (`13,500 M-1 s-1` neutrophil elastase, `Glaxo:R25 Triacyloximes`, `MLSMR:triacyloxime`); unsuitable electrophilic warhead.