<!-- task_key=synthesis_dossier:15pgdh_CHEMBL107531 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Synthesis & Wet-Lab Assay Dossier — `15pgdh_CHEMBL107531`
### 1. Concise 2-Step Route (`PubChem CID 10063698`, `(S)` isomer `CHEMBL305347`)
- **Target SMILES**: `CC1(C)CC(NC(=O)Nc2ccccc2)c2cc(C#N)ccc21` (`ALogP 4.10`, `PSA 64.92`, `QED 0.877`)
- **Step 1 (Indanamine Formation)**: Convert commercial `3,3-dimethyl-2,3-dihydro-1H-inden-1-one-6-carbonitrile` (or `6-bromo` precursor via `Zn(CN)2`/`Pd`) using `NH4OAc` / `NaBH3CN` in `MeOH` (`60 C`) or Ellman `(R)`-`tert`-butanesulfinamide asymmetric reduction (`ee >= 98%`) + `HCl` cleavage.
- **Step 2 (Urea Coupling)**: React indan-1-amine with `phenyl isocyanate` (`1.05 eq`) + `Et3N` in `DCM` (`RT, 2 h`) -> precipitate pure crystalline urea (`>=98%` LC-MS, `1H/13C NMR`, resolve `R`/`S` enantiomers by chiral SFC).
### 2. Primary Biochemical & Counter-Screen Plan
- Human `15-PGDH` `NAD+` fluorescence `IC50` (`SW033291` control), recombinant soluble epoxide hydrolase **`sEH` (`EPHX2`) urea off-target counter-screen**, `hERG`, and kinetic solubility `pH 7.4`.