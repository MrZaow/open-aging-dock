## Target & Candidate Overview
- **Target**: `maob` (Monoamine oxidase B, `CHEMBL2039`).
- **Candidate**: `CHEMBL116731` (7-fluoro-3-[4-(trifluoromethyl)phenyl]-3,4-dihydro-1,9(2H,10H)-acridinedione), PubChem CID `633102`, MW `375.32`, ALogP `5.01` (1 Ro5 violation), PSA `50.19` (BBB-favorable), HBD `1`, HBA `3`, RotB `1`, QED `0.6085`.
- **Docking Summary**: Ensemble Vina `-12.748 kcal/mol` (`conf1=-13.013`, `conf2=-12.483`), `max_tanimoto=0.2742`, 11 contacts / 2 polar contacts spanning `FAD600_A`, `CYS172_A`, `GLN206_A`, `ILE199_A`, `TYR326_A`.

## Verified ChEMBL / PubChem / PubMed Audit
- **ChEMBL & PubChem**: `0` ChEMBL nM bioactivity records, `0 / 3` active PubChem assays, `0` PubMed MAO-B hits.
- **Risks to Watch**: Planar dihydroacridinedione core + `ALogP = 5.01` warrants OpenMM MD, kinetic solubility check, Ames/DNA-intercalation counter-screen, and MAO-A selectivity testing.

## Verdict
- **`PROMISING_NOVEL`**: Strong reversible-motif MAO-B docking (`-12.748 kcal/mol`) with low rotatable bond count (`RotB=1`) and favorable CNS PSA (`50.19 A^2`); advance to **OpenMM MD**.