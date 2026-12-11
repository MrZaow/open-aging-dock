### Identity & Structural Profile
- **Compound**: `CHEMBL4436070` (PubChem `CID 2324749`, `BDBM50522893`, SMILES `O=C(Nn1cnnc1)c1cccc(S(=O)(=O)Nc2cc(C(F)(F)F)ccc2Cl)c1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-10.851 kcal/mol`, MD `STABLE_BINDER` near `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, MET213_A, NAD301_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Physicochemical & Alerts**: MW `445.81`, `ALogP = 3.14`, `0` Ro5 violations, TPSA `105.98`, QED `0.63`, PAINS `0`. However, triggers **`MLSMR:Hetero_hetero`** due to the N-acyl-aminotriazole `O=C(Nn1cnnc1)` hydrazine-like N-N linkage.
- **Bioactivity**: ChEMBL logs only weak **Mcl-1 `IC50 = 19,000.0 nM`** (`CHEMBL4387763`), `0` hERG hits, `0/1` active PubChem assays, `0` PubMed 15-PGDH hits. Acyl-aminotriazoles require plasma/microsomal stability profiling to verify no hydrolytic hydrazine release occurs alongside direct enzymatic 15-PGDH IC50 measurement.

### Verdict: UNCERTAIN_NEEDS_DATA
Clean Ro5 and selective ChEMBL profile (`19 uM` Mcl-1 only) warrant testing on 15-PGDH, contingent on verifying metabolic stability of the N-N acyl-aminotriazole linkage.