### Identity & Structural Profile
- **Compound**: `CHEMBL28577` (`BDBM50099883`, PubChem `CID 91931668`, SMILES `NC(C/C=C(\c1ccc2ccccc2c1)c1ccc(F)cc1F)C(=O)[O-]`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-10.098 kcal/mol`, MD `STABLE_BINDER` near `ALA140_A, GLN148_A, GLY184_A, LEU139_A, MET143_A, MET213_A, PHE185_A, PRO144_A, SER138_A, THR246_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **CNS Off-Target Profile**: MW `353.37`, `ALogP = 4.35`, `0` Ro5 violations, QED `0.72`, `PAINS = 0`, `0` hERG hits, `0` PubMed 15-PGDH hits. ChEMBL (`CHEMBL1134076`) establishes **`GlyT2 (glycine transporter 2) IC50 = 770.0 nM`** (selective vs `GlyT1 > 10,000 nM`). Because spinal/CNS GlyT2 blockade alters inhibitory glycinergic neurotransmission and motor reflex tone, and the docked pose lacks direct `NAD302_A` contact, biochemical 15-PGDH `IC50` and CNS selectivity counter-screening are required.

### Verdict: UNCERTAIN_NEEDS_DATA
Clean zwitterionic amino-acid `STABLE_BINDER` (`QED 0.72`), limited by `770 nM` GlyT2 pharmacology and unverified 15-PGDH potency.