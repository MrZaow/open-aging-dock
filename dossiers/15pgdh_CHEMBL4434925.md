### Identity & Structural Profile
- **Compound**: `CHEMBL4434925` (`BDBM50527374`, PubChem `CID 135298578`, SMILES `O=C(NNS(=O)(=O)c1ccccc1)c1cc(F)cc(-c2ccco2)c1`).
- **Target & MD**: 15-PGDH (`15pgdh`), consensus docking `-10.336 kcal/mol`, MD `STABLE_BINDER` near `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A`.

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Reactive Alerts & Metabolic Toxicity**: MW `360.37`, `ALogP = 2.71`, QED `0.68`, PAINS `0`, but flags **`Glaxo:R17 acylhydrazide`**, **`MLSMR:acyl hydrazine`**, **`Dundee:Oxygen-nitrogen single bond`**, and **`MLSMR:Hetero_hetero`** for the reactive acylsulfonylhydrazide warhead paired with a hepatotoxic-liable **2-substituted furan** (`-c2ccco2`, CYP epoxide/cis-enedione bioactivation).
- **Potent Epigenetic Off-Target**: ChEMBL (`CHEMBL4402574`, `CHEMBL5728088`) documents potent **Histone acetyltransferase KAT6A inhibition (`IC50 = 140.0 nM`)**. Broad epigenetic KAT6A blockade plus reactive acylsulfonylhydrazide + furan liabilities makes `CHEMBL4434925` unsafe for chronic systemic 15-PGDH repurposing (`0` PubMed 15-PGDH hits).

### Verdict: REJECTED_CLINICAL_SAFETY
Potent epigenetic KAT6A inhibition (`140 nM`) combined with `Glaxo:R17 acylhydrazide` / `MLSMR:acyl hydrazine` alerts and furan bioactivation liability.