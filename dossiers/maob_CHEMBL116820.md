## Target & Candidate Overview
- **Target**: `maob` (Monoamine oxidase B, `CHEMBL2039`).
- **Candidate**: `CHEMBL116820` (`BDBM50052923`, N-[4-(2,3-dihydro-1,4-benzoxazine-4-carbonyl)phenyl]-2-methylbenzamide), PubChem CID `10595449`, MW `372.42`, ALogP `4.29`, PSA `58.64`, HBD `1`, HBA `3`, RotB `3`, **0 Ro5 violations**, **QED `0.7462`**.
- **Docking Summary**: Ensemble Vina `-12.178 kcal/mol` (`conf1=-11.535`, `conf2=-12.821`), `max_tanimoto=0.3175`, 9 contacts / 4 polar contacts directly engaging the canonical MAO-B aromatic cage (**`TYR398_A`, `TYR435_A`, `CYS172_A`, `GLN206_A`, `ILE199_A`**).

## Verified ChEMBL / PubChem / PubMed Audit
- **ChEMBL Bioactivities**: Only 2 weak rat off-targets (`Vasopressin V2 IC50 = 4,100 nM`, `Vasopressin V1a IC50 = 7,700 nM`, `CHEMBL1129629`). Zero sub-micromolar off-targets.
- **PubChem & PubMed**: `0 / 2` active PubChem assays; `0` PubMed MAO-B hits. Readily accessible via 2-step amide coupling from 4-aminobenzoic acid + 2,3-dihydro-1,4-benzoxazine + o-toluoyl chloride.

## Verdict
- **`PROMISING_NOVEL`**: Standout CNS drug-like reversible MAO-B candidate (`PSA 58.6 A^2`, `QED 0.746`, `0` structural alerts); prioritize for **OpenMM MD**, human MAO-B vs MAO-A IC50 assay, and human V2R selectivity check.