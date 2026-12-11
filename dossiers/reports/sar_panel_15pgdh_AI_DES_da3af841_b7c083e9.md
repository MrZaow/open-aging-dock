<!-- task_key=sar_panel:15pgdh_AI_DES_da3af841 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

### SAR & Matched Analog Panel: `15pgdh_AI_DES_da3af841`
1. **Core / Acid Vector**: `CHEMBL4633654` (`59.6%` Tanimoto, `O=C(O)C1CCN(c2cccc(C(F)(F)F)c2)C1`) — truncated piperidine-3-carboxylic acid testing whether the benzamide spacer is required for `NAD302_A` span.
2. **Expanded Bicyclic Acid**: `CHEMBL5839099` (`58.9%`, `O=C(NC1CCN(c2cccc(C(F)(F)F)c2)C1)c1ccc(Oc2cc3c(cc2Cl)C(C(=O)O)CCO3)cc1`) — extended dihydrobenzofuran acid probing pocket exit channel.
3. **Bis-CF3 / Chloro Neutral**: `CHEMBL4529792` (`57.9%`, `O=C(NC1CCN(c2ccc(Cl)cc2)C1)c1cc(C(F)(F)F)cc(C(F)(F)F)c1`) — tests para-Cl vs meta-CF3 aniline tolerance.
4. **3-Carboxy / Pyridine Heterocycle**: `CHEMBL6168500` (`56.7%`, `O=C(O)c1cccc(C(=O)NC2CCN(c3ccc(C(F)(F)F)cn3)CC2)c1`) — tests 3- vs 4-carboxylate geometry + pyridine polarity boost.
5. **4-Aminopiperidine Regioisomer**: Replace 3-aminopiperidine with 4-aminopiperidine isomer (`O=C(NC1CCN(c2cccc(C(F)(F)F)c2)CC1)c1ccc(C(=O)O)cc1`).
6. **Negative Control**: Methyl ester (`O=C(NC1CCN(c2cccc(C(F)(F)F)c2)C1)c1ccc(C(=O)OC)cc1`) removing the H-bond donor/anionic `-COOH` headgroup.