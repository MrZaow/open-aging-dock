# Primary Audit Dossier: `nlrp3_CHEMBL4299885` (`CHEMBL4299885`)

## 1. Verdict & Executive Summary
- **Verdict**: `REJECTED_CLINICAL_SAFETY`
- **One-line summary**: Salt-free form of `CHEMBL4127153` (PubChem CID `145946247`), a potent 13.1 nM calcimimetic (CaSR agonist, PMID `29724589`) with 85.1% CYP2D6 inhibition at 0.1 uM, high human microsomal clearance (`171 mL/min/g`), and high lipophilicity (`ALogP 5.79`).

## 2. Candidate & Target Context (NLRP3 — `CHEMBL1741208`)
- **Target**: Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, UniProt `Q96P20`, ChEMBL `CHEMBL1741208`, Inflammaging pillar).
- **Candidate ID**: `CHEMBL4299885` | **SMILES**: `C[C@@H](N[C@H]1CCN(c2cccc(C(F)(F)F)c2)C1)c1cccc2ccccc12` | **InChIKey**: `CANQNTHVLCZCLU-APWZRJJASA-N` | **PubChem CID**: `145946247`.
- **Docking & Benchmark**: Consensus score **`-9.924 kcal/mol`** passes the target PEARL affinity cutoff (`-9.24 kcal/mol`; AUROC `0.7192`, EF10 `1.97`). Individual conformations: `7ALV` (`2.84 Å`, cofactor `ADP702_A`) = **`-9.778 kcal/mol`**; `7PZC` (`3.9 Å`, cofactor `ADP1101_A`) = **`-10.07 kcal/mol`** (inter-conformation spread `0.292 kcal/mol`).
- **Binding Pocket & MD**: `15` pocket contacts (`1` polar) involving `ALA227_A`, `ALA228_A`, `ARG351_A`, `ARG578_A`, `ASP662_A`, `GLY229_A`, `ILE411_A`, `ILE574_A`, `LEU413_A`, and `PHE575_A` (all within the validated `7ALV`/`7PZC` NACHT allosteric pocket). GPU MD reports **`STABLE_BINDER`** with mean RMSD `1.822 Å` and MD interaction energy `-42.39 kcal/mol`. Novelty vs known NLRP3 actives is high (`max_tanimoto = 0.2625`).

## 3. Physicochemical & Structural Alert Profile
- **ChEMBL Properties**: `MW = 384.45`, `ALogP = 5.79`, `TPSA = 15.27 Å²`, `HBA = 2`, `HBD = 1`, `RotBonds = 4`, `QED = 0.6126`, **1 Ro5 violation** (`ALogP > 5`). PubChem reports `Formula = C23H23F3N2`, `XLogP = 5.8`, `TPSA = 15.3 Å²`.
- **Structural Alerts**: `0` ChEMBL structural alerts recorded directly on `CHEMBL4299885`.
- **PK/Drug-likeness Concerns**: Extremely low `TPSA` (`15.27 Å²`) combined with high lipophilicity (`ALogP 5.79`) predicts non-specific membrane/plasma-protein partitioning, poor aqueous solubility, and elevated CYP/hERG promiscuity.

## 4. Live Literature, Bioassay & Off-Target Findings
- **Identity Resolution Across Salt Forms**: Querying `CHEMBL4299885` directly returns `0` bioactivities in ChEMBL because all screening data were deposited under its dihydrochloride salt **`CHEMBL4127153`** (`ULEHRDTVDTULBQ-GNQKOLAMSA-N`, identical 2D connectivity `similarity = 100%`, co-mapped to PubChem CID `145946247`).
- **Primary Pharmacology Off-Target (<100 nM)**: In *Bioorg. Med. Chem. Lett.* (2018, doc `CHEMBL4118154`, PMID `29724589`, *"Discovery of evocalcet, a next-generation calcium-sensing receptor agonist for the treatment of hyperparathyroidism"*), **`CHEMBL4127153`** is a potent **Calcium-Sensing Receptor (CaSR) agonist (calcimimetic)**:
  - Rat CaSR (`CHEMBL2516`, parathyroid PTH inhibition ELISA): **`IC50 = 13.1 nM`**
  - Human CaSR (`CHEMBL1878`, CHO Ca2+ mobilization Fura-2): **`EC50 = 450.0 nM`**
  - Stereoisomeric/close cousins in the same series confirm tight SAR: `CHEMBL4125688` (diastereomer 2HCl salt) `IC50 = 9.7 nM` (rat CaSR), `EC50 = 430.0 nM` (human CaSR); `CHEMBL4125917` (88.7% similarity) `IC50 = 2.1 nM` (rat CaSR), `EC50 = 380.0 nM` (human CaSR). Systemic CaSR activation suppresses PTH and drives hypocalcemia, making chronic anti-inflammaging dosing unsafe.
- **Severe CYP2D6 DDI & Metabolic Clearance Liabilities**:
  - `CHEMBL4127153` inhibits human **CYP2D6 (`CHEMBL289`)** by **`85.1%` at `0.1 uM` (`100 nM`)** and **`87.5%` at `1 uM`**, indicating sub-100 nM CYP2D6 inhibition and severe drug-drug interaction risk in elderly polypharmacy populations.
  - Microsomal intrinsic clearance (`CHEMBL612558`): **`171.0 mL/min/g`** (human liver microsomes) and **`370.0 mL/min/g`** (rat liver microsomes), predicting rapid first-pass hepatic clearance (`CHEMBL4125917` reaches `662 mL/min/g` in HLM).
- **PubMed Search**: `0` direct PubMed hits by InChIKey; primary literature traced via ChEMBL document `CHEMBL4118154` (PMID `29724589`).

## 5. Audit Conclusion
Despite passing the `NLRP3` docking cutoff (`-9.924 kcal/mol` vs `-9.24 kcal/mol`) and MD stability (`1.822 Å`), `CHEMBL4299885` is disqualified by its dual sub-100 nM off-target and ADMET liabilities revealed on its dihydrochloride salt `CHEMBL4127153`: **13.1 nM CaSR agonism** (hypocalcemia/PTH suppression risk), **85.1% CYP2D6 inhibition at 100 nM**, rapid HLM clearance (`171 mL/min/g`), and `ALogP 5.79`. Reject from NLRP3 advancement.