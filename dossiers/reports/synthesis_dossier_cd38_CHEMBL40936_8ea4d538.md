<!-- task_key=synthesis_dossier:cd38_CHEMBL40936 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Synthesis & Wet-Lab Assay Dossier — `cd38_CHEMBL40936`
### 1. Retrosynthetic Route (`PubChem CID 478759`)
- **Target SMILES**: `Cc1cc(-c2ccc3c(=O)c(C(N)=O)cn(-c4ccc(F)cc4)c3c2)on1` (`MW 363.35`, `ALogP 3.19`)
- **Step 1 (Quinolone Core)**: Condense `3-bromo-N-(4-fluorophenyl)aniline` with `diethyl 2-(ethoxymethylene)malonate` followed by thermal cyclization in `Ph2O` (`240 C`) to `ethyl 7-bromo-1-(4-fluorophenyl)-4-oxo-1,4-dihydroquinoline-3-carboxylate`.
- **Step 2 (Suzuki-Miyaura)**: Cross-couple with `(3-methylisoxazol-5-yl)boronic acid` (or MIDA/pinacol boronate), `Pd(dppf)Cl2`, `K2CO3` in `dioxane/H2O` (`90 C`).
- **Step 3 (Ammonolysis)**: `NH3`/`MeOH` (`80 C` sealed tube) or saponification (`LiOH`) + `NH4Cl`/`HATU` coupling -> primary amide (`>=98%` HPLC).
### 2. Primary Biochemical & Counter-Screen Plan
- Human `CD38` `e-NAD+` hydrolase `IC50` (`78c` control), plus `PARP1`, `hERG`, and human Topo-II counter-screen.