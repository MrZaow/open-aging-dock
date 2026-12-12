<!-- task_key=sar_panel:15pgdh_CHEMBL16303 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

### SAR & Matched Analog Panel: `15pgdh_CHEMBL16303`
1. **AMPA-Spared Meta Isomer**: `CHEMBL280498` (`77.8%`, `O=C(O)[C@@H]1C[C@H]2C[C@@H](c3cccc(-c4nn[nH]n4)c3)CC[C@H]2CN1`, AMPA `66,900 nM`) — critical off-target selectivity comparator.
2. **Biphenyl-Bis-Acid**: Replace tetrazole with `4-COOH` (`O=C(O)C1CC2CC(c3ccc(C(=O)O)cc3)CCC2CN1`) — tests carboxylate vs tetrazole acidity and polarity.
3. **Lipophilic Nitrile Precursor**: `O=C(O)C1CC2CC(c3ccc(C#N)cc3)CCC2CN1` — assesses whether the acidic heterocycle drives `TYR151_A`/`SER138_A` affinity.
4. **N-Acetyl Zwitterion Mask**: `CC(=O)N1CC2CCC(c3ccc(-c4nn[nH]n4)cc3)CC2CC1C(=O)O` — removes secondary amine basicity to boost oral permeability.
5. **Negative Control**: Ethyl ester + N-Boc precursor blocking both carboxylic acid and secondary NH electrostatic interactions.