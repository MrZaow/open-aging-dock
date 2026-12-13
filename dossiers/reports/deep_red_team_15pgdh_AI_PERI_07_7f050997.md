<!-- task_key=deep_red_team:15pgdh_AI_PERI_07 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

### Deep Red-Team Audit: `15pgdh_AI_PERI_07`
- **Novelty, FTO & Structural Profile**: `NC(=O)c1ccc(CC2CCN(C(=O)c3ccc4[nH]nnc4c3)CC2)cc1` (`1-(1H-benzo[d][1,2,3]triazole-5-carbonyl)piperidine-4-methylbenzamide`) has **`CID = 0` and zero ChEMBL neighbors >=70% Tanimoto**. Achieves crisp OpenMM binding (`STABLE_BINDER`, `RMSD = 1.984 A`, `-10.641 kcal/mol`) touching **`NAD301_A`**, `GLN148_A`, `GLY184_A`, `MET143_A`, and `MET213_A`.
- **DMPK Watchouts**: Neutral benzotriazole NH (`pKa ~8.2`) + primary `-CONH2` elevates `TPSA` (~105 A^2), favoring peripheral tissue/muscle action with minimal CNS side effects; verify passive `PAMPA`/Caco-2 permeability and benzotriazole N-glucuronidation.
- **Conclusion (`CONFIRMED`)**: Clean neutral peripheral `1.984 A` finalist.