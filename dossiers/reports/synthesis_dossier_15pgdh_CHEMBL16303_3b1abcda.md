<!-- task_key=synthesis_dossier:15pgdh_CHEMBL16303 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

### Synthesis & Assay Dossier: `15pgdh_CHEMBL16303` (`CID 44270821`)
- **IUPAC**: `6-[4-(2H-tetrazol-5-yl)phenyl]-1,2,3,4,4a,5,6,7,8,8a-decahydroisoquinoline-3-carboxylic acid`
- **Retrosynthesis (4 steps, following `CHEMBL1129921` decahydroisoquinoline chemistry)**:
  1. Convert N-Boc/ethyl ester `6-oxodecahydroisoquinoline-3-carboxylate` to its `enol triflate` (`KHMDS`, `PhNTf2`, THF, -78 C -> ~80%).
  2. **Suzuki Coupling + Hydrogenation**: Couple with `(4-cyanophenyl)boronic acid` (`Pd(PPh3)4`, `K2CO3`, dioxane/H2O) then `H2 / Pd/C` saturation of the olefin (~65% 2 steps).
  3. **Tetrazole Synthesis**: Treat nitrile with `NaN3` + `NH4Cl` (or `Bu3SnN3`), `DMF`, 120 C, 18 h -> ~75%.
  4. **Global Deprotection**: `6 M HCl` reflux or `LiOH` followed by `HCl/dioxane`, ion-exchange/RP-HPLC purification.
- **Biochemical Assay**: Recombinant human `15-PGDH` (`NAD+/PGE2` fluorimetric `IC50`, 0.01-100 uM) plus `[3H]-AMPA` binding / `GluA2` FLIPR counter-screen.