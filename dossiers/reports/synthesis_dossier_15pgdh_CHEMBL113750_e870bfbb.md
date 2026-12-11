<!-- task_key=synthesis_dossier:15pgdh_CHEMBL113750 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Retrosynthesis & Wet-Lab Assay Dossier — `CHEMBL113750`
### 1. Concise 2-Step Synthesis (All Commercial Building Blocks)
- **Verified Building Blocks**:
  - `4-benzylpiperidine` (`CID 31738`, **`CAS 31252-42-3`**)
  - `Propargyl bromide` (`CID 7842`, **`CAS 106-96-7`**)
  - `5-bromo-1H-indole` (`CID 24905`, **`CAS 10075-50-0`**)
- **Route**:
  1. **Propargylation**: Alkylate `4-benzylpiperidine` (`CAS 31252-42-3`) with `propargyl bromide` (`CAS 106-96-7`, `K2CO3/MeCN`, 0 C -> RT, 4 h) -> `4-benzyl-1-(prop-2-yn-1-yl)piperidine`.
  2. **Sonogashira Coupling**: Couple with `5-bromo-1H-indole` (`CAS 10075-50-0`, `Pd(PPh3)2Cl2`, `CuI`, `Et3N/DMF`, 85 C, 6 h) -> **`CHEMBL113750`**.

### 2. Biochemical 15-PGDH Assay Protocol
- **Assay**: Recombinant human 15-PGDH (`3 nM`), `1 mM NAD+`, `20 uM PGE2` (`Ex 340 / Em 460 nm`) vs **`SW033291`**.
- **Mandatory Counter-Screens**: **MAO-A/MAO-B** (`N-propargyl` tertiary amine irreversibility risk!) and **hERG**.