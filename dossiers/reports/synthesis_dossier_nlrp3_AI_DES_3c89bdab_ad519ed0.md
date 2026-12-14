<!-- task_key=synthesis_dossier:nlrp3_AI_DES_3c89bdab | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Synthesis & Wet-Lab Assay Dossier — `INDAZOLE-ACID` (`nlrp3_AI_DES_3c89bdab`)
### 1. Retrosynthetic Route (2-3 Steps, Commercial Reagents)
- **Target SMILES**: `O=C(O)c1cccc(-n2nc(-c3ccc(F)cc3)c3ccccc32)c1` (`0` ChEMBL `>=60%` hits)
- **Step 1 (C3-Suzuki Arylation)**: Couple `3-bromo-1H-indazole` (`CAS 40598-94-5`) + `(4-fluorophenyl)boronic acid` (`CAS 1765-93-1`) with `Pd(PPh3)4` / `K2CO3` in `dioxane/H2O` -> `3-(4-fluorophenyl)-1H-indazole` (~80% yield).
- **Step 2 (Ullmann N1-Arylation)**: React `3-(4-fluorophenyl)-1H-indazole` with `methyl 3-iodobenzoate` (`CAS 618-91-7`), `CuI` (10 mol%), `trans-N,N'-dimethylcyclohexane-1,2-diamine`, `K3PO4` in `DMSO`/`toluene` (110 C, 16 h).
- **Step 3 (Ester Hydrolysis)**: `NaOH` or `LiOH.H2O` in `THF/H2O`, acidic precipitation -> white solid (`>=98%` HPLC, `1H/13C/19F NMR` & `HRMS`).
### 2. Primary Biochemical & Cellular Plan
- Cell-free `NLRP3` NACHT ATPase `IC50` + THP-1 `LPS/nigericin IL-1beta` assay (`MCC950` control) + `COX-1/2`, `hERG`, and kinetic solubility `pH 7.4`.