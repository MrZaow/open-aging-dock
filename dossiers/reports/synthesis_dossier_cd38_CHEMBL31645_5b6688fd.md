<!-- task_key=synthesis_dossier:cd38_CHEMBL31645 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Synthesis & Wet-Lab Assay Dossier — `cd38_CHEMBL31645`
### 1. Retrosynthetic Route & Sourcing (`PubChem CID 44279260`, `BDBM50219521`)
- **Target SMILES**: `O=C(c1ccc2[nH]ccc2n1)N1CCC(N2C(=O)OCc3ccccc32)CC1` (`MW 376.42`, `ALogP 3.32`)
- **Step 1 (Piperidine Core Assembly)**: Reductive amination of `(2-aminophenyl)methanol` with `tert-butyl 4-oxopiperidine-1-carboxylate` (`NaBH(OAc)3`, `AcOH`, `DCE`), cyclization with `CDI` or triphosgene/`Et3N`, then `HCl`/dioxane Boc deprotection to `1-(piperidin-4-yl)-1,4-dihydro-2H-benzo[d][1,3]oxazin-2-one`.
- **Step 2 (Amide Coupling)**: Couple with commercial `1H-pyrrolo[2,3-b]pyridine-6-carboxylic acid` using `HATU`/`DIPEA` in `DMF` (RT, 2 h); purify by silica chromatography (`>=98%` LC-MS, `1H/13C NMR`).
### 2. Primary Biochemical & Counter-Screen Plan
- **Primary**: Human recombinant `CD38` (`1,N6-etheno-NAD+` hydrolase/ADP-ribosyl cyclase fluorescence `IC50`, `78c` positive control, `10-pt` curve).
- **Selectivity**: Human `OXTR` (`Ki` confirmation against reported `794 nM`), `hERG` automated patch-clamp, and kinetic solubility `pH 7.4`.