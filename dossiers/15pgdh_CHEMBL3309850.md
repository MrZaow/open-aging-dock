### Identity & Structural Profile
- **Compound**: `CHEMBL3309850` (`BDBM50047404`, PubChem `CID 118706138`, SMILES `O=C1c2cc(COc3ccccc3)nn2CCC1Cc1ccccc1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-10.372 kcal/mol`, MD **`STABLE_BINDER`**, engaging `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Drug-Likeness & Off-Target**: MW `332.40`, `ALogP = 3.91`, `0` Ro5 violations, TPSA `44.12`, QED `0.71`, `PAINS = 0` (`MLSMR:Ketone` lactam flag), `0` hERG hits, `0/3` active PubChem assays, `0` PubMed 15-PGDH hits. ChEMBL (`CHEMBL3351812`) documents potent **`Metabotropic glutamate receptor 5 (mGlu5) EC50 = 123.03 nM`**. Like its series analog `CHEMBL3310763`, CNS mGlu5 activation and absence of direct `NAD302_A` contact require biochemical 15-PGDH IC50 testing and mGlu5 selectivity optimization.

### Verdict: UNCERTAIN_NEEDS_DATA
PAINS-free `STABLE_BINDER` scaffold (`QED 0.71`), but `123 nM` mGlu5 CNS activity requires experimental 15-PGDH validation and off-target optimization.