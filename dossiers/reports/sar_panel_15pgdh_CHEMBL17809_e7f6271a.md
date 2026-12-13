<!-- task_key=sar_panel:15pgdh_CHEMBL17809 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

### SAR & Matched Analog Panel: `15pgdh_CHEMBL17809`
1. **Quinoxaline Polarity Analog**: `CHEMBL17774` (`73.1%`, `O=S(=O)(Nc1cccc(OCc2cnc3ccccc3n2)c1)C(F)(F)F`, `ALogP 3.47`, `QED 0.73`).
2. **Naphthalene N-Walk**: `CHEMBL277748` (`74.0%`, `O=S(=O)(Nc1cccc(OCc2ccc3ccccc3c2)c1)C(F)(F)F`) — tests quinoline N necessity.
3. **Methanesulfonamide Weak-Acid Rescue**: Swap `-NHSO2CF3` for `-NHSO2Me` (`pKa ~10`) removing acidic protonophore risk.
4. **Para-Regioisomer**: Move `-NHSO2CF3` to 4-position.
5. **Negative Control**: `N-methyl` triflamide (`CN(c1cccc(OCc2cnc3ccccc3c2)c1)S(=O)(=O)C(F)(F)F`) ablating the acidic triflamide NH H-bond donor.