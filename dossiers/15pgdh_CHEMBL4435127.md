### Identity & Structural Profile
- **Compound**: `CHEMBL4435127` (`BDBM50513326`, PubChem `CID 155510892`, SMILES `C#CCOc1ccc(-c2cc(-c3cccc(OCC#C)c3)nc(N)n2)cc1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-10.034 kcal/mol`, MD `STABLE_BINDER` contacting **`NAD302_A`** plus `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, MET143_A, MET213_A, PHE185_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Off-Targets & Mechanism-Based Alkyne Risk**: MW `355.40`, `ALogP = 3.42`, `0` Ro5, QED `0.69`, `PAINS = 0`, `0/30` active PubChem assays, `0` PubMed 15-PGDH links. However, Beaker flags **`Dundee:triple bond`** on two terminal propargyl-aryl ethers (classical time-dependent CYP450/flavin inactivator motifs), and ChEMBL (`CHEMBL4350993`) documents dual neuroactive enzyme inhibition: **`MAO-B IC50 = 1,490.0 nM`**, **`Acetylcholinesterase IC50 = 1,740.0 nM`** (`MAO-A 24,060 nM`).

### Verdict: UNCERTAIN_NEEDS_DATA
Requires direct 15-PGDH `IC50`, CYP450 time-dependent inactivation (TDI) profiling of the bis-propargyl ethers, and non-alkyne SAR to eliminate `1.5–1.7 uM` MAO-B/AChE activity.