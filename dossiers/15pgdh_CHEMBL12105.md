### Identity & Structural Profile
- **Compound**: `CHEMBL12105` (PubChem `CID 10474368`, SMILES `O=C1CC(Cc2ccccc2)C(=O)N1OS(=O)(=O)/C=C/c1ccccc1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-10.793 kcal/mol`, MD `STABLE_BINDER` near `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Reactive Warhead Alerts**: MW `371.41`, `ALogP = 2.54`, QED `0.73`, PAINS `0`, but flags **`BMS:sulfonyl_heteroatom`**, **`Dundee:phthalimide`**, and **`MLSMR:Hetero_hetero`** for the N-hydroxyimide O-styrenesulfonate ester (`-N-O-SO2-CH=CH-Ph`).
- **Covalent Mechanism-Based Activity**: ChEMBL (`CHEMBL1125156`, `CHEMBL1124533`) confirms `CHEMBL12105` is an irreversible suicide inhibitor of **Neutrophil elastase (`kobs/[I] = 9,400–9,428 M-1 s-1`)** and **Myeloblastin (`35%` inhibition)**. Succinimide N-O-sulfonate esters undergo nucleophilic Lossen-rearrangement / isocyanate generation and conjugate Michael addition across vinylsulfonate, creating severe off-target covalent reactivity and idiosyncratic immunotoxicity risks.

### Verdict: REJECTED_CLINICAL_SAFETY
Irreversible mechanism-based serine-protease covalent alkylator (`9,428 M-1 s-1` neutrophil elastase inactivation, `BMS:sulfonyl_heteroatom`); false-positive docking/MD hit.