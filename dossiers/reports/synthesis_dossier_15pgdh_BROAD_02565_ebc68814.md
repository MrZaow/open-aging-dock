<!-- task_key=synthesis_dossier:15pgdh_BROAD_02565 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Sourcing & Wet-Lab Assay Dossier — Losmapimod (`15pgdh_BROAD_02565`)
### 1. Commercial Catalog Sourcing (No Synthesis Required)
- **CAS Number**: `585543-15-3` | **PubChem CID**: `11552706` | **ChEMBL ID**: `CHEMBL1088752` (`MW 383.47`).
- **Verified Vendors**: Off-the-shelf solid (>98% purity, 10 mM DMSO stock-ready) from **MedChemExpress (HY-10402)**, **Selleckchem (S7215)**, **Cayman Chemical**, and **Sigma-Aldrich** (~$50–$150 / 5–10 mg).
- **Backup 3-Step Route**: (1) Suzuki coupling of `4-bromo-2-fluorobenzoic acid` with `(2-methyl-5-formylpyridin-2-yl)`/2-pyridylboronate -> (2) EDCI/HATU amidation with `cyclopropylamine` -> (3) amidation of the pyridine-carboxylic acid with `neopentylamine`.

### 2. Biochemical 15-PGDH IC50/Ki Assay Protocol
- **Enzyme**: Recombinant human 15-PGDH (`HPGD`, `2–5 nM`, C-terminal His-tag).
- **Buffer & Cofactor**: `50 mM Tris-HCl pH 7.5`, `0.01% Tween-20` (detergent prevents aggregation), `1 mM DTT`, **`1 mM NAD+`**, `20 uM PGE2` (or PGF2alpha).
- **Readout**: Continuous NADH fluorescence (`Ex 340 nm / Em 460 nm`) over 10–15 min at 25 C; 10-point 3-fold dose-response (`30 uM` down to `1.5 nM`, 1% DMSO final).
- **Controls**: Positive control **`SW033291`** (`IC50 ~ 1.5 nM`); orthogonal **p38alpha (`MAPK14`) selectivity check** (`Ki = 7.9 nM`) and **human plasma protein shift** (`+10% FBS` or `4% HSA` given high PPB). Go/no-go gate: **`15-PGDH IC50 <= 30–50 nM`** to match clinical unbound `Cmax,u ~ 20–45 nM` at 15 mg BID.