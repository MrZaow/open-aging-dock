<!-- task_key=synthesis_dossier:15pgdh_CHEMBL119639 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Retrosynthesis & Wet-Lab Assay Dossier — `CHEMBL119639`
### 1. Concise 3-Step Synthesis (All Commercial Starting Materials)
- **Verified Commercial Building Blocks**:
  - `(1R,2R)-cyclohexane-1,2-diamine` (`CID 43806`, **`CAS 20439-47-8`** / `1121-22-8`)
  - `3,3-diphenylpropan-1-amine` (`CID 79698`, **`CAS 5586-73-2`**)
  - `1,1'-thiocarbonyldiimidazole` (`TCDI`) + `iodomethane` (`MeI`)
- **Route**:
  1. Cyclize `(1R,2R)-cyclohexane-1,2-diamine` (`CAS 20439-47-8`) with `TCDI` in `THF` (RT -> 60 C) to afford `(3aR,7aR)-octahydro-2H-benzo[d]imidazole-2-thione`.
  2. S-methylate with `MeI` in `MeOH/EtOH` (reflux, 2 h) -> `(3aR,7aR)-2-(methylthio)-3a,4,5,6,7,7a-hexahydro-1H-benzo[d]imidazole` HI salt.
  3. Aminolysis with `3,3-diphenylpropan-1-amine` (`CAS 5586-73-2`, `EtOH` or `n-BuOH`, 110 C, 12 h) -> **`CHEMBL119639`** (isolate as HCl/TFA salt by RP-HPLC).

### 2. Biochemical 15-PGDH Assay Protocol
- **Assay**: Recombinant human 15-PGDH (`3 nM`), `1 mM NAD+`, `20 uM PGE2` (`Ex 340 / Em 460 nm`) vs **`SW033291`**.
- **Mandatory Counter-Screens**: **hERG patch-clamp** and **alpha2-adrenergic / imidazoline receptor** panel (given basic cyclic guanidine + diphenylpropyl motif).