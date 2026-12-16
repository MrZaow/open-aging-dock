<!-- task_key=sar_panel:cd38_CHEMBL60502 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `cd38_CHEMBL60502`
**Pocket (`4XJS`, `-10.648 kcal/mol`, `1.554 A`)**: `GLU146_A, HSX402_A, LYS129_A, LYS190_A, SER186_A, THR221_A, TRP125_A, TRP189_A`.

| Analog | SMILES | Source & Rationale |
| :--- | :--- | :--- |
| **Parent (`CHEMBL60502`)** | `O=C(c1ccc(F)cc1)N1CCC(N2C(=O)CCc3ccccc32)CC1` | `4-F` benzoyl (`QED 0.831`, `V1a 1.4 uM`) |
| **`CHEMBL59567` (`80.9%`)** | `O=C(O)c1ccc(C(=O)N2CCC(N3C(=O)CCc4ccccc43)CC2)cc1` | `4-COOH` adds `LYS129_A` salt bridge & peripheral selectivity vs CNS/`V1a` |
| **`CHEMBL60054` (`80.9%`)** | `O=C(c1ccc(O)cc1)N1CCC(N2C(=O)CCc3ccccc32)CC1` | `4-OH` tests `GLU146`/`THR221` H-bond donor & raises `PSA` (`ALogP 2.98`) |
| **`CHEMBL64520` (`79.2%`)** | `Nc1ccc(C(=O)N2CCC(N3C(=O)CCc4ccccc43)CC2)cc1` | `4-NH2` donor probe lowering lipophilicity (`ALogP 2.85`) |
| **Neg-Ctrl (`CHEMBL59947` `82.2%`)** | `O=C(c1ccccc1)N1CCC(N2C(=O)CCc3ccccc32)CC1` | Unsubstituted phenyl removing `4-F` para vector (`MMP` baseline) |