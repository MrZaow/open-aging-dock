<!-- task_key=synthesis_dossier:15pgdh_AI_PERI_08 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Retrosynthesis & Wet-Lab Assay Dossier — `AI_PERI_08`
### 1. Concise 2-Step Synthesis (All Commercial Building Blocks)
- **Verified Building Blocks**:
  - `4-hydroxy-1H-indole-2-carboxylic acid` (`CID 14859101`, **`CAS 80129-52-8`**)
  - `4-(piperidin-4-ylmethyl)benzoic acid` (`CID 20083401`, **`CAS 154162-95-5`**) — convert to methyl ester via `SOCl2/MeOH` (or buy methyl ester directly).
- **Route**:
  1. **Amide Coupling**: Couple `4-hydroxy-1H-indole-2-carboxylic acid` (`CAS 80129-52-8`, 1.0 eq) + `methyl 4-(piperidin-4-ylmethyl)benzoate` HCl (1.05 eq) with `HATU` (1.2 eq), `DIPEA` (3.0 eq) in `DMF` (RT, 3 h).
  2. **Ester Hydrolysis**: Saponify with `LiOH*H2O` (3 eq) in `THF/MeOH/H2O` (RT, 4 h), acidify to pH 3 with `1M HCl`, purify by RP-HPLC -> **`AI_PERI_08`**.

### 2. Biochemical 15-PGDH Assay Protocol
- **Assay**: Recombinant human 15-PGDH (`3 nM`), `1 mM NAD+`, `20 uM PGE2` (`Ex 340 / Em 460 nm`) vs **`SW033291`**.
- **Counter-Screens**: **UGT/SULT Phase II glucuronidation & S9 stability** (4-hydroxyindole phenol) and `AKR1C3`.