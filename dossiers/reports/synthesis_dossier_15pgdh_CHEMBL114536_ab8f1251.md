<!-- task_key=synthesis_dossier:15pgdh_CHEMBL114536 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Retrosynthesis & Wet-Lab Assay Dossier — `CHEMBL114536`
### 1. Concise 3-Step Synthesis (All Commercial Building Blocks)
- **Verified Building Blocks**:
  - `5-bromo-1H-benzotriazole` (`CID 6400965`, **`CAS 32046-62-1`**)
  - `3-butyn-1-ol` (`CID 13566`, **`CAS 927-74-2`**)
  - `4-benzylpiperidine` (`CID 31738`, **`CAS 31252-42-3`**)
- **Route**:
  1. Tosylate/mesylate activation of `3-butyn-1-ol` (`CAS 927-74-2`, `TsCl/Et3N/DCM`), then N-alkylate `4-benzylpiperidine` (`CAS 31252-42-3`, `K2CO3/MeCN`, 70 C) -> `4-benzyl-1-(but-3-yn-1-yl)piperidine`.
  2. Optional THP/SEM protection of `5-bromo-1H-benzotriazole` (`CAS 32046-62-1`) followed by **Sonogashira cross-coupling** (`Pd(PPh3)2Cl2`, `CuI`, `Et3N/DMF`, 80 C) with `4-benzyl-1-(but-3-yn-1-yl)piperidine`.
  3. Acid deprotection (`TFA/DCM`) -> **`CHEMBL114536`**.

### 2. Biochemical 15-PGDH Assay Protocol
- **Assay**: Recombinant human 15-PGDH (`3 nM`), `1 mM NAD+`, `20 uM PGE2` in `50 mM Tris-HCl pH 7.5`, `0.01% Tween-20`, `1 mM DTT`, NADH fluorescence (`Ex 340 / Em 460 nm`) vs **`SW033291`**.
- **Note**: Include **GSH trapping** (internal aryl alkyne metabolic alert) and `AKR1C3`/`HSD17B` selectivity checks.