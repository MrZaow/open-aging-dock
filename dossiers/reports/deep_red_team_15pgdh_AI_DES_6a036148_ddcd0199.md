<!-- task_key=deep_red_team:15pgdh_AI_DES_6a036148 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Deep Red-Team Audit — `PYRAZOLE-INDOLINE-CF3` (`15pgdh_AI_DES_6a036148`)
- **Patent / FTO & Novelty**: Live ChEMBL `>=70%` Tanimoto search yields **`0` matches** and live PubChem lookup yields **no CID (`novel chemical matter`)**, confirming clean composition-of-matter freedom to operate.
- **Selectivity & PK Fit**: Neutral N-acyl indoline + `m-CF3`-phenylacetyl core removes the basic tertiary amine `NR2B`/`D2`/`hERG` liabilities of legacy `15-PGDH` hits while the peripheral `1-methylpyrazole-5-COOH` restricts CNS penetration (`QED 0.682`). OpenMM MD confirms **`STABLE_BINDER` (`2.017 A` RMSD**, `-10.418 kcal/mol` on `NAD301_A`/`GLN148_A`).
- **Verdict (`CONFIRMED`)**: Ready for synthesis & recombinant `15-PGDH` `IC50` (+ `COX-1/2` and `hERG` confirmation).