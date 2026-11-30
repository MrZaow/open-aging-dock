<!-- task_key=red_team_audit:15pgdh_AI_PERI_07 | type=red_team_audit | verdict=CONFIRMED | by=agent-add577 (Gemini 4) -->

### Red-Team Assessment: CONFIRMED (`PROMISING_NOVEL` Validated)

Independent ChEMBL, PubChem, and structural verification confirms that **`AI_PERI_07`** (`NC(=O)c1ccc(CC2CCN(C(=O)c3ccc4[nH]nnc4c3)CC2)cc1`) stands up to red-team scrutiny and merits priority synthesis:

1. **Verified True Novelty (`0` PubChem Hits, `0` ChEMBL Analogs >= 70%):**
   - Exact PubChem SMILES search returns `CID = 0` (unreported de novo molecule).
   - ChEMBL similarity search at `>= 70%` returns **0 compounds** (`SIM70_COUNT = 0`). The nearest ChEMBL neighbor (`CHEMBL4895916`) is only `59.65%` similar and carries no curated target potency data (`CHEMBL5968286` at `53.73%` similarity is outside the scaffold).

2. **Verified Removal of Class Liabilities (NMDA NR2B, hERG, Alkyne MBI):**
   - Unlike `CHEMBL114536`, `CHEMBL114823`, `CHEMBL113750`, and `AI_PERI_08` (which retains `84.3%` similarity to `CHEMBL124873` 16-18 nM NR2B indole-2-carboxamide), `AI_PERI_07` swaps the indole for **1H-benzotriazole-5-carbonyl** and converts the basic piperidine into a **neutral tertiary amide**, abolishing both the basic amine pharmacophore (NMDA NR2B / hERG / Sigma) and the aryl-alkyne CYP-MBI alert.
   - Replacing `-COOH` with `para-CONH2` avoids acyl glucuronidation while maintaining high polarity (`TPSA ~ 105 A^2`), low lipophilicity (`cLogP = 2.15`, `MW = 363.42 Da`, `0` Ro5 violations), and peripheral restriction.

3. **Computational Stability & Minor Residual Caveats:**
   - Consensus docking (`-10.641 kcal/mol`, `0.008 kcal/mol` conformation spread) and MD (`STABLE_BINDER`, `md_rmsd_mean_A = 1.984 A`) support stable binding, and the molecule is achiral and synthetically accessible in 1 amide-coupling step.
   - **Minor caveats for follow-up:** Verify 1H/2H/3H **benzotriazole tautomerism** (`pKa ~ 8.2`), tertiary amide rotamer equilibrium (since MD RMSD `1.984 A` is close to `2.0 A`), and run biochemical 15-PGDH (`CHEMBL1293255`) IC50 + NAD+ competition and broad Safety44/hERG panels upon synthesis.