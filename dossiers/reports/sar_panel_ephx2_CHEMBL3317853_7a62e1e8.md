<!-- task_key=sar_panel:ephx2_CHEMBL3317853 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

### SAR & Matched Analog Panel: `ephx2_CHEMBL3317853` (`CHEMBL3351482` Series)
1. **KCNK3 Ion-Channel Comparator**: `CHEMBL3183773` (`84.6%`, `3-CF3`, `KCNK3 = 9-10 nM`) — strict cardiac/channel selectivity guardrail.
2. **Des-Methyl Analog**: `CHEMBL3317849` (`76.3%`, `O=C(Nc1cccc(NC(=O)c2ccc(C(F)(F)F)cc2)c1)c1ccccc1`, `KCNK3 >3 uM`) — checks 3-Me `PHE267_A`/`MET419_A` contact.
3. **Pyridine Core Solubility Rescue**: Swap `benzene-1,3-diamine` for `pyridine-2,6-diamine` or `3-methylbenzoyl` for `5-methylnicotinoyl` (`ALogP <4.2`).
4. **Urea Re-Alignment**: Swap one amide to `urea` testing `TYR383_A`/`ASP335_A` bidentate engagement.
5. **Negative Control**: Bis-`N-methylamide` (`Cc1cccc(C(=O)N(C)c2cccc(N(C)C(=O)c3ccc(C(F)(F)F)cc3)c2)c1`) abolishing catalytic pocket NH H-bonding.