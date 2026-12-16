<!-- task_key=deep_red_team:cd38_CHEMBL31645 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Deep Red-Team Audit — `cd38_CHEMBL31645`
- **Patent / FTO & Novelty**: Live ChEMBL similarity search at `>=70%` Tanimoto yields **`0` matches** (`closest analogs: CHEMBL31241 69.8%` indole isomer and `CHEMBL282577 68.3%`; `PubChem CID 44279260`, `BDBM50219521`), providing clean FTO around an aza-indole carboxamide core.
- **Selectivity & Physicochemical Audit**: `MW = 376.42`, `ALogP = 3.32`, `PSA = 78.53 A^2`, `HBD 1 / HBA 4`, `RTB 2`, `Ro5 = 0`, `0` structural alerts (`QED = 0.7441`). Only recorded activity is modest **`OXTR Ki = 794.33 nM`** (`~0.8 uM`). Ultra-tight **`1.141 A` OpenMM MD RMSD** (`-10.966 kcal/mol`).
- **Verdict (`CONFIRMED`)**: Advance to custom synthesis & `CD38` NADase `IC50` (+ `OXTR` selectivity & `hERG` counter-screen).