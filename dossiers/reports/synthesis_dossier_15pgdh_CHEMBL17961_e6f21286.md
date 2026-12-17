<!-- task_key=synthesis_dossier:15pgdh_CHEMBL17961 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Synthesis & Wet-Lab Assay Dossier — `15pgdh_CHEMBL17961`
### 1. Convergent 3-Step Route (`PubChem CID 14302397`)
- **Target SMILES**: `O=S(=O)(NCCc1cccc(OCc2ccc3ccccc3n2)c1)C(F)(F)F` (`ALogP 3.80`, `PSA 68.29 A^2`)
- **Step 1 (Boc Protection)**: Protect commercial `3-(2-aminoethyl)phenol` with `Boc2O` / `NaHCO3` in `THF/H2O` -> `tert-butyl (3-hydroxyphenethyl)carbamate`.
- **Step 2 (Williamson Etherification)**: React phenol with `2-(chloromethyl)quinoline` (or hydrochloride) + `Cs2CO3` (or `K2CO3`/cat. `KI`) in `DMF` (`60 C`, 6 h), then `TFA`/`DCM` Boc cleavage.
- **Step 3 (Triflation)**: Treat free phenethylamine with `trifluoromethanesulfonic anhydride` (`Tf2O`, `1.05 eq`) + `Et3N` in anhydrous `DCM` (`-20 C -> RT`, 2 h); purify by silica chromatography (`>=98%` HPLC, `1H/19F NMR`).
### 2. Primary Biochemical & Counter-Screen Plan
- Human `15-PGDH` `NAD+` fluorescence `IC50` (`SW033291` control) + `COX-1/2` & `Aldo-keto reductase` (`AKR1C`) selectivity.