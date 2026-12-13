<!-- task_key=sar_panel:15pgdh_CHEMBL28364 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

### SAR & Matched Analog Panel: `15pgdh_CHEMBL28364`
1. **Homologated Phenylacetic Acid**: `CHEMBL233223` (`71.4%`, `O=C(O)Cc1ccc(NCc2ccc(-c3ccccc3)cc2)cc1`).
2. **CA-I/CA-II Control Core**: `CHEMBL32051` (`80.6%`, `O=C(O)c1ccc(NCc2ccccc2)cc1`, `CA-II 123 nM`).
3. **Pyridine Biaryl Polarity Rescue**: Swap distal phenyl for `pyridin-4-yl` (`ALogP ~3.4`).
4. **Reversed Benzamide Isostere**: `O=C(O)c1ccc(NC(=O)c2ccc(-c3ccccc3)cc2)cc1` — removes benzylic amine oxidation.
5. **Negative Control**: Methyl ester (`COC(=O)c1ccc(NCc2ccc(-c3ccccc3)cc2)cc1`) masking the `-COOH` `SER138_A`/`NAD302_A` salt-bridge donor.