## Target & Candidate Overview
- **Target**: `ephx2` (Soluble epoxide hydrolase / sEH, `CHEMBL2409`).
- **Candidate**: `CHEMBL117669` (`BDBM50148364`), PubChem CID `44343631`, MW `406.36`, ALogP `4.00`, PSA `77.23`, RotB `6`, HBD `1`, HBA `5`, QED `0.6713`, Phase `Catalog`.
- **Docking Summary**: Ensemble Vina `-11.181 kcal/mol` (`conf1=-11.001`, `conf2=-11.362`), `max_tanimoto=0.1529`, 10 contacts / **6 polar contacts** (`ASP335_A`, `GLN384_A`, `SER412_A`, `THR360_A`, `TRP336_A`, `TRP525_A`).

## Verified ChEMBL Pharmacology & Liabilities
- **ChEMBL Activities**: Only 1 recorded activity — weak `Tissue-type plasminogen activator (CHEMBL1873) IC50 = 5,800 nM` (`CHEMBL1147467`). Zero sub-micromolar off-targets; `0 / 1` PubChem active assays; `0` PubMed EPHX2 hits.
- **Medicinal Chemistry Notes**: The 1,2,4-oxadiazolidine-3,5-dione ring acts as an acidic polar headgroup engaging catalytic sEH residues (`ASP335`/`GLN384`). Monitor potential N–O reductive cleavage in hepatocytes and lack of a registered CAS number (may require custom synthesis from `CHEMBL1147467` or heterocycle replacement).

## Verdict
- **`PROMISING_NOVEL`**: Clean Ro5 profile (0 violations, QED `0.671`) and strong 6-polar-contact pocket engagement; advance to **OpenMM MD** to verify stability of the oxadiazolidinedione H-bond network.