<!-- task_key=synthesis_dossier:15pgdh_AI_PERI_07 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Retrosynthesis & Wet-Lab Assay Dossier — `AI_PERI_07`
### 1. Single-Step Synthesis (Both Building Blocks Commercial)
- **Verified Commercial Building Blocks**:
  - `1H-1,2,3-benzotriazole-5-carboxylic acid` (`CID 72917`, **`CAS 23814-12-2`**)
  - `4-(piperidin-4-ylmethyl)benzamide` (`CID 11499825`, **`CAS 333795-12-3`**)
- **Step 1 (Direct Amide Coupling)**: Dissolve `1H-1,2,3-benzotriazole-5-carboxylic acid` (`CAS 23814-12-2`, 1.0 eq) in `DMF` with `HATU` (1.15 eq) and `DIPEA` (2.5 eq) for 15 min, add `4-(piperidin-4-ylmethyl)benzamide` (`CAS 333795-12-3`, 1.05 eq), stir 3 h at RT, quench with H2O and purify by prep-HPLC (>=95% purity) -> **`AI_PERI_07`**.

### 2. Biochemical 15-PGDH Assay Protocol
- **Assay**: Recombinant human 15-PGDH (`3 nM`), `1 mM NAD+`, `20 uM PGE2` in `50 mM Tris-HCl pH 7.5`, `0.01% Tween-20`, `1 mM DTT`, kinetic NADH fluorescence (`Ex 340 / Em 460 nm`) vs **`SW033291`**.
- **Counter-Screens**: Kinetic solubility, `Caco-2` efflux (check benzamide + benzotriazole NH), and `AKR1C3`.