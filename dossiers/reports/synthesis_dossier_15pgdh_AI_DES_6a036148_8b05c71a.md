<!-- task_key=synthesis_dossier:15pgdh_AI_DES_6a036148 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Synthesis & Wet-Lab Assay Dossier — `PYRAZOLE-INDOLINE-CF3` (`15pgdh_AI_DES_6a036148`)
### 1. Retrosynthetic Route (3 Steps, Commercial Building Blocks)
- **Target SMILES**: `Cn1cc(-c2ccc3c(c2)CCN3C(=O)Cc2cccc(C(F)(F)F)c2)c(C(=O)O)n1`
- **Step 1 (Amide Coupling)**: Couple `5-bromoindoline` (`CAS 22190-33-6`, 1.0 eq) + `2-(3-(trifluoromethyl)phenyl)acetic acid` (`CAS 351-35-9`, 1.1 eq) with `HATU` (`1.2 eq`) / `DIPEA` in `DMF` (RT, 2 h) -> `5-bromo-1-(2-(3-(trifluoromethyl)phenyl)acetyl)indoline` (>85% yield).
- **Step 2 (Suzuki-Miyaura Cross-Coupling)**: React aryl bromide with `ethyl 1-methyl-4-(4,4,5,5-tetramethyl-1,3,2-dioxaborolan-2-yl)-1H-pyrazole-3-carboxylate` using `Pd(dppf)Cl2` (5 mol%) + `K2CO3` in `dioxane/H2O` (90 C, 4 h).
- **Step 3 (Hydrolysis)**: `LiOH.H2O` in `THF/MeOH/H2O` (RT -> 45 C), acidify pH 3 -> title carboxylic acid; purify by reverse-phase C18 prep-HPLC (`>=98%` LC-MS, confirm `1H/19F NMR`).
### 2. Primary Biochemical Assay
- Human recombinant `15-PGDH` NAD+-coupled fluorescence (`Ex 340 / Em 460 nm`, `SW033291` positive control), plus `COX-1/2` & `hERG` counter-screens.