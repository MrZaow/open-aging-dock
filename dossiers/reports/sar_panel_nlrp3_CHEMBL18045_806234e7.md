<!-- task_key=sar_panel:nlrp3_CHEMBL18045 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

### SAR & Matched Analog Panel: `nlrp3_CHEMBL18045`
1. **Naphthalene Negative-N Swap**: `O=C1CS(=O)(=O)Nc2cc(OCc3ccc4ccccc4c3)ccc21` — probes whether the quinoline nitrogen accepts an H-bond from `ARG578_A`.
2. **3,3-Gem-Dimethyl Metabolite Block**: `CC1(C)C(=O)c2ccc(OCc3ccc4ccccc4n3)cc2NS1(=O)=O` — prevents active methylene `-CO-CH2-SO2-` tautomerization/oxidation.
3. **Pyridine Truncation**: `O=C1CS(=O)(=O)Nc2cc(OCc3ccccn3)ccc21` — lowers aromatic ring count (`Fsp3`/solubility optimization).
4. **Isosteric Indolone Replacement**: Swap cyclic sulfonamide `-SO2-NH-` for lactam `2-oxindole` (`O=C1CC(=O)c2ccc(OCc3ccc4ccccc4n3)cc2N1`).
5. **Negative Control**: `7-methoxy` truncated core (`COc1ccc2c(c1)NS(=O)(=O)CC2=O`) stripping the quinolin-2-ylmethoxy pocket anchor (`PHE575_A`/`LEU628_A`).