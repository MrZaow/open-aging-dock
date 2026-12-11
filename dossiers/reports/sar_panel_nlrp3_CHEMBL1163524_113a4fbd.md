<!-- task_key=sar_panel:nlrp3_CHEMBL1163524 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

### SAR & Matched Analog Panel: `nlrp3_CHEMBL1163524`
1. **CA-II-Spared Sulfone Match**: `CHEMBL1163720` (`79.6%`, `CS(=O)(=O)c1cccc(C(=O)N2CCC(C(=O)c3ccc(F)cc3)CC2)c1`) — swaps `-SO2NH2` for `-SO2Me` to test if NH2 H-bonding to `ASP662_A`/`GLU629_A` is essential or replaceable.
2. **Para-Sulfonamide Regioisomer**: `CHEMBL1164371` (`76.6%`, `NS(=O)(=O)c1ccc(C(=O)N2CCC(C(=O)c3ccc(F)cc3)CC2)cc1`) — maps 3- vs 4-vector geometry.
3. **Neutral 3-Fluoro Analog**: `CHEMBL1163155` (`72.3%`, `O=C(c1ccc(F)cc1)C1CCN(C(=O)c2cccc(F)c2)CC1`) — eliminates polar sulfonyl motif cleanly (`ALogP 3.70`).
4. **Trifluoromethoxy Tail Swap**: `NS(=O)(=O)c1cccc(C(=O)N2CCC(C(=O)c3ccc(OC(F)(F)F)cc3)CC2)c1` — probes deep hydrophobic `ILE411_A`/`MET408_A` NLRP3 subpocket.
5. **Negative Control**: Des-sulfonyl + benzoyl-removed N-benzoylpiperidine or reduced carbinol (`O=C(N1CCC(C(O)c2ccc(F)cc2)CC1)c1ccccc1`) stripping both sulfonamide H-bonds and carbonyl acceptor.