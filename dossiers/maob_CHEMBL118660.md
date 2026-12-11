## Target & Candidate Overview
- **Target**: `maob` (Monoamine oxidase B, `CHEMBL2039`).
- **Candidate**: `CHEMBL118660` (`BDBM50052935`, 2-chloro-N-[4-(3,4-dihydro-2H-quinoline-1-carbonyl)phenyl]benzamide), PubChem CID `2981363`, MW `390.87`, ALogP `5.19` (1 Ro5 violation), PSA `49.41`, RotB `3`, QED `0.6690`.
- **Docking Summary**: Ensemble Vina `-12.290 kcal/mol` (`conf1=-12.073`, `conf2=-12.506`), `max_tanimoto=0.2687`, 9 contacts / 4 polar contacts (`TYR398_A`, `TYR435_A`, `CYS172_A`, `GLN206_A`, `ILE199_A`).

## Verified ChEMBL / PubChem / PubMed Audit
- **ChEMBL Bioactivities**: `Vasopressin V2 (rat) IC50 = 420 nM`, `Vasopressin V1a (rat) IC50 = 1,600 nM` (`CHEMBL1129629`). Notably 10x more potent at V2R than its benzoxazine matched pair `CHEMBL116820` (`4,100 nM`).
- **PubChem & PubMed**: `0 / 2` active PubChem assays; `0` PubMed MAO-B hits.

## Verdict
- **`PROMISING_NOVEL`**: Clean reversible bis-amide scaffold with strong MAO-B cage complementarity, secondary to `CHEMBL116820` due to `420 nM` rat V2R off-target and `ALogP = 5.19`; advance to **OpenMM MD** and V2R/MAO-A counter-screen.