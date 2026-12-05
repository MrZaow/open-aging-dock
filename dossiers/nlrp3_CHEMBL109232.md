# Primary Audit Dossier: `nlrp3_CHEMBL109232` (`CHEMBL109232`)

## 1. Verdict & Executive Summary
- **Verdict**: `REJECTED_CLINICAL_SAFETY`
- **One-line summary**: Potent sub-nanomolar dual Steroid 5-alpha-reductase inhibitor (`type 2 IC50 < 1.0 nM`, `type 1 IC50 = 12.9 nM`, PMID `7650670`) carrying 2 structural alerts (`Dundee:catechol`, `MLSMR:vinyl michael acceptor1`).

## 2. Candidate & Target Context (NLRP3 — `CHEMBL1741208`)
- **Target**: Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, UniProt `Q96P20`, ChEMBL `CHEMBL1741208`, Inflammaging pillar).
- **Candidate ID**: `CHEMBL109232` | **SMILES**: `C[C@]12C=CC(=O)NC1CCC1C2CC[C@]2(C)C(C(=O)Nc3ccccc3O)CCC12` | **InChIKey**: `BGGSGEZOWWTTGS-JAKPRZHHSA-N` | **PubChem CID**: `44338290`.
- **Docking & Benchmark**: Consensus score **`-9.918 kcal/mol`** passes the `-9.24 kcal/mol` PEARL cutoff (`AUROC 0.7192`, `EF10 1.97`). Individual conformations: `7ALV` (`2.84 Å`, `ADP702_A`) = **`-10.172 kcal/mol`**; `7PZC` (`3.9 Å`, `ADP1101_A`) = **`-9.663 kcal/mol`** (spread `0.509 kcal/mol`).
- **Binding Pocket & MD**: `13` pocket contacts (`1` polar) at `ALA227_A`, `ALA228_A`, `ARG578_A`, `GLN624_A`, `GLU629_A`, `ILE411_A`, `ILE574_A`, `LEU628_A`, `PHE410_A`, and `PHE575_A`. GPU MD reports **`STABLE_BINDER`** (`RMSD = 1.402 Å`, MD interaction energy `-24.77 kcal/mol`). `max_tanimoto = 0.1852`.

## 3. Physicochemical & Structural Alert Profile
- **ChEMBL Properties**: `MW = 408.54`, `ALogP = 4.24` (`PubChem XLogP = 3.2`), `TPSA = 78.43 Å²`, `HBA = 3`, `HBD = 3`, `RotBonds = 2`, `QED = 0.6405`, `0` Ro5 violations.
- **Structural Alerts (2 ChEMBL Flags)**:
  1. **`MLSMR:vinyl michael acceptor1`**: Derived from the `4-aza-3-oxo-5-alpha-androst-1-ene` alpha,beta-unsaturated lactam A-ring — an electrophilic Michael acceptor that serves as a mechanism-based pseudo-irreversible warhead for steroid 5-alpha-reductases.
  2. **`Dundee:catechol`** (triggered on the `N-(2-hydroxyphenyl)carboxamide` / ortho-aminophenol-like motif, which poses metabolic oxidation risk to reactive quinoneimines).

## 4. Live Literature, Bioassay & Off-Target Findings
- **Sub-nanomolar Primary Endocrine Off-Target**: In *J. Med. Chem.* (1995, doc `CHEMBL1128511`, PMID `7650670`, *"4-Aza-3-oxo-5 alpha-androst-1-ene-17 beta-N-aryl-carboxamides as dual inhibitors of human type 1 and type 2 steroid 5 alpha-reductases"*), `CHEMBL109232` is a dual picomolar/nanomolar steroid 5-alpha-reductase inhibitor:
  - **Steroid 5-alpha-reductase type 2 (`CHEMBL1856`)**: **`IC50 < 1.0 nM`** (PubChem `AID 207443`, UniProt `P31213`, Active `IC50 = 0.001 uM`).
  - **Steroid 5-alpha-reductase type 1 (`CHEMBL1787`)**: **`IC50 = 12.9 nM`** (`pChEMBL = 7.89`; PubChem `AID 207459`, UniProt `P18405`, Active `IC50 = 0.0129 uM`).
- **Cousin SAR (>=70% Similarity)**: All active `>=70%` cousins (`CHEMBL107565`, `CHEMBL111476`, `CHEMBL108028`, `CHEMBL111142`, `CHEMBL107654`, `CHEMBL25664`, `CHEMBL285599`, `CHEMBL324210`) from `CHEMBL1128511` and `CHEMBL1129998` (PMID `9135028`) show **`IC50 <= 0.2 nM`** on 5-alpha-reductase type 2 and **`7.9–38.3 nM`** on type 1. Notably, `CHEMBL324210` also records mechanism-based inactivation kinetics (`Ki = 1.7 nM`, `k3/Ki = 1,700,000 M-1 s-1`).
- **Safety & Endocrine Liability**: Potent dual inhibition of steroid 5-alpha-reductase type 1 and type 2 blocks dihydrotestosterone (DHT) and neurosteroid synthesis, carrying severe endocrine/reproductive toxicity, sexual dysfunction, mood/neurosteroid adverse effects, and black-box teratogenicity in females, completely disqualifying it as an NLRP3 inflammaging candidate.

## 5. Audit Conclusion
`CHEMBL109232` is a classical 4-azasteroid dual **5-alpha-reductase type 2 (`IC50 < 1.0 nM`) / type 1 (`IC50 = 12.9 nM`) inhibitor** (PMID `7650670`) with 2 structural alerts (`vinyl michael acceptor1`, `catechol`). Despite passing the `-9.24 kcal/mol` NLRP3 docking threshold (`-9.918 kcal/mol`, `STABLE_BINDER`), its sub-nanomolar endocrine pharmacology and reactive Michael acceptor alert mandate immediate rejection (`REJECTED_CLINICAL_SAFETY`).