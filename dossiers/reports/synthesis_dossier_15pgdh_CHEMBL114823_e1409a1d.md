<!-- task_key=synthesis_dossier:15pgdh_CHEMBL114823 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Retrosynthesis & Wet-Lab Assay Dossier — `CHEMBL114823`
### 1. Concise 3-Step Synthesis (All Commercial Building Blocks)
- **Verified Building Blocks**:
  - `5-bromoindolin-2-one` (`CID 611193`, **`CAS 20870-78-4`**)
  - `3-butyn-1-ol` (`CID 13566`, **`CAS 927-74-2`**)
  - `4-benzylpiperidine` (`CID 31738`, **`CAS 31252-42-3`**)
- **Route**:
  1. Tosylate `3-butyn-1-ol` (`CAS 927-74-2`, `TsCl/Et3N/DCM`), then N-alkylate `4-benzylpiperidine` (`CAS 31252-42-3`, `K2CO3/MeCN`, 70 C) -> `4-benzyl-1-(but-3-yn-1-yl)piperidine`.
  2. **Sonogashira cross-coupling** of `5-bromoindolin-2-one` (`CAS 20870-78-4`) with `4-benzyl-1-(but-3-yn-1-yl)piperidine` (`Pd(PPh3)2Cl2`, `CuI`, `Et3N/DMF`, 85 C, 6 h) -> **`CHEMBL114823`** (purify by silica chromatography / RP-HPLC).

### 2. Biochemical 15-PGDH Assay Protocol
- **Assay**: Recombinant human 15-PGDH (`3 nM`), `1 mM NAD+`, `20 uM PGE2` in `50 mM Tris-HCl pH 7.5`, `0.01% Tween-20`, `1 mM DTT`, NADH fluorescence (`Ex 340 / Em 460 nm`) vs **`SW033291`** (`IC50 ~ 1.5 nM`).
- **Counter-Screens**: **hERG** (`basic piperidine`), **HLM + GSH trapping** (internal aryl alkyne), and `AKR1C3`/`HSD17B` selectivity.