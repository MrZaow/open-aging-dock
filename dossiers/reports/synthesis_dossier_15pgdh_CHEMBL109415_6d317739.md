<!-- task_key=synthesis_dossier:15pgdh_CHEMBL109415 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Synthesis & Wet-Lab Assay Dossier — `15pgdh_CHEMBL109415`
### 1. Retrosynthetic Route (`PubChem CID 463176`)
- **Target SMILES**: `C[C@@]12CCCCC1=CC(=O)C(C(=O)Nc1ccccc1)C2` (`MW ~ 283 Da`, `ALogP 3.72`, `QED 0.841`)
- **Step 1 (Asymmetric Robinson Annulation)**: `(R)`- or `(S)`-proline-catalyzed Robinson annulation of `2-methylcyclohexan-1-one` with `methyl vinyl ketone` (Wieland-Miescher monoketone analog: `(4aS)-4a-methyl-4,4a,5,6,7,8-hexahydronaphthalen-2(3H)-one`).
- **Step 2 (`C3`-Carbamoylation)**: Kinetic deprotonation of the enone with `LDA` or `LiHMDS` in `THF` at `-78 C`, trapping with `phenyl isocyanate` (or `methyl chloroformate` + aniline transamidation in refluxing toluene/`DMAP`), purify diastereomers via silica / chiral SFC (`>=98%` HPLC, `>98% ee`, verify by `1H/13C NMR` & `NOESY`).
### 2. Primary Biochemical & Counter-Screen Plan
- Human recombinant `15-PGDH` `NAD+` fluorescence (`Ex 340/Em 460 nm`, `SW033291` positive control) + `COX-1/2`, `HSD11B1`, & `GSH` Michael-addition stability on the enone.