<!-- task_key=sar_panel:15pgdh_CHEMBL116406 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched-Analog SAR Panel — `15pgdh_CHEMBL116406`
- **Parent**: `CHEMBL116406` (`PubChem CID 44343830`) | Consensus `-10.393 kcal/mol` | MD RMSD `1.348 A` (`STABLE_BINDER`)
- **15-PGDH Pocket Residues**: `ALA140_A, ASN95_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A`
- **Catalog Coverage**: ChEMBL `/similarity/{parent}/70.json` yielded 0 non-self hits for this oxadiazolidinedione chemotype; 5 real ChEMBL/PubChem matched analogs compiled from `/50.json` (53.1–63.5%).

| Analog | PubChem CID | Tanimoto Sim | Isomeric/Canonical SMILES | Physchem (PubChem) | Source & Pocket Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (`CHEMBL116406`)** | `CID 44343830` | `100.0%` | `C1=CC(=C(C=C1COC2=CC(=C(C=C2)Cl)/C=C/CN3C(=O)NC(=O)O3)Cl)Cl` | `MW 427.7`, `TPSA 67.9`, `XLogP 5.2` | Reference lead (`-10.393 kcal/mol`, `1.348 A`, `STABLE_BINDER`) |
| **`CHEMBL331416`** | `CID 44343833` | `63.5%` | `COC1=C(C=CC(=C1)/C=C/CN2C(=O)NC(=O)O2)OCC3=CC(=C(C=C3)Cl)Cl` | `MW 423.2`, `TPSA 77.1`, `XLogP 4.5` | ChEMBL/PubChem-Indexed; Replaces 2-Cl with 2-OMe (+9.2 A^2 TPSA, -0.7 XLogP); probes `ALA140_A`/`LEU139_A` ortho polarity |
| **`CHEMBL326594`** | `CID 44343560` | `61.0%` | `C1=CC(=CC=C1COC2=CC(=CC(=C2)/C=C/CN3C(=O)NC(=O)O3)OCC4=CC=C(C=C4)Cl)Cl` | `MW 499.3`, `TPSA 77.1`, `XLogP 6` | ChEMBL/PubChem-Indexed; Bis-(4-chlorobenzyloxy)phenyl; probes branched hydrophobic fit in `ILE190_A`/`ILE194_A`/`ILE210_A`/`LEU191_A` |
| **`CHEMBL444795`** | `CID 44343630` | `53.8%` | `CC(/C=C/C1=CC=C(C=C1)OCC2=CC(=C(C=C2)Cl)Cl)N3C(=O)NC(=O)O3` | `MW 407.2`, `TPSA 67.9`, `XLogP 5` | ChEMBL/PubChem-Indexed; Alpha-methyl allyl linker + des-2-Cl; tests allylic conformational restriction near `GLY184_A` |
| **`CHEMBL116405`** | `CID 44343829` | `53.1%` | `C1=CC(=CC=C1/C=C/CN2C(=O)NC(=O)O2)OCC3=CC(=CC(=C3)C(F)(F)F)C(F)(F)F` | `MW 460.3`, `TPSA 67.9`, `XLogP 5.1` | ChEMBL/PubChem-Indexed; 3,5-bis(CF3)benzyl ether (des-2-Cl); probes lipophilic CF3 volume in `ILE190_A`/`ILE210_A` |
| **`CHEMBL116136`** | `CID 44343561` | `53.1%` | `C1=CC(=CC=C1COC2=CC(=CC(=C2)/C=C/CN3C(=O)NC(=O)O3)OCC4=CC=C(C=C4)C(F)(F)F)C(F)(F)F` | `MW 566.4`, `TPSA 77.1`, `XLogP 6.5` | ChEMBL/PubChem-Indexed; Dual-arm 3,5-bis(4-CF3-benzyloxy); tests steric ceiling of `ILE194_A`/`LEU191_A` |
| **Neg-Ctrl (`N`-Methyl oxadiazolidinedione)** | `Hypothetical` | `Designed` | `Cn1c(=O)oc(=O)n1C/C=C/c1cc(OCc2ccc(Cl)c(Cl)c2)ccc1Cl` | `Structure-Activity Control` | Caps the acidic 1,2,4-oxadiazolidine-3,5-dione `NH` (carboxylic-acid bioisostere) as an `N`-methyl imide, eliminating the polar H-bond/electrostatic anchor to `ASN95_A`, `GLN147_A`, and `GLN148_A` while preserving the allyl-trichlorobiaryl ether scaffold. |

### Structure-Activity Negative Control
`N`-Methyl oxadiazolidinedione (`Cn1c(=O)oc(=O)n1C/C=C/c1cc(OCc2ccc(Cl)c(Cl)c2)ccc1Cl`): Caps the acidic 1,2,4-oxadiazolidine-3,5-dione `NH` (carboxylic-acid bioisostere) as an `N`-methyl imide, eliminating the polar H-bond/electrostatic anchor to `ASN95_A`, `GLN147_A`, and `GLN148_A` while preserving the allyl-trichlorobiaryl ether scaffold.

### Testable Potency-Cliff Hypothesis (`15-PGDH` Enzyme Panel)
Run a 10-point `15-PGDH` fluorometric NADH/PGE2 panel (`10 nM–50 uM`) plus a `1 mM` DTT/GSH thiol-reactivity counter-screen (checking allyl/heterocycle stability; note parent ChEMBL tPA IC50 = 3.8 uM). **Predicted potency cliff**: >=20-fold IC50 loss upon `N`-methylation of the acidic imide `NH` (`ASN95_A`/`GLN148_A` anchor), sharp modulation between 2-Cl (`CHEMBL116406`) and 2-OMe (`CHEMBL331416`, 63.5%), and steric drop on bulky dual-arm `CHEMBL116136`.
