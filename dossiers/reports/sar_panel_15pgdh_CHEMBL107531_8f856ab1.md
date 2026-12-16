<!-- task_key=sar_panel:15pgdh_CHEMBL107531 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL107531`
**Pocket (`-11.154 kcal/mol`, `1.135 A`)**: `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, MET213_A, NAD301_A`.

| Analog | SMILES | Source & Rationale |
| :--- | :--- | :--- |
| **Parent (`CHEMBL107531`)** | `CC1(C)CC(NC(=O)Nc2ccccc2)c2cc(C#N)ccc21` | Reference racemate (`QED 0.877`, `CID 10063698`) |
| **`CHEMBL305347` (`S`-isomer)** | `CC1(C)C[C@H](NC(=O)Nc2ccccc2)c2cc(C#N)ccc21` | Eutomer confirmation (`C1` chiral stereopreference vs `R`) |
| **`CHEMBL300579` (`69.1%`)** | `CC1(C)C[C@H](NC(=O)Nc2ccccc2)c2cc(C#N)ccc2O1` | Chromane oxygen scaffold-hop lowering `ALogP` & probing `ALA140`/`MET143` polarity |
| **`CHEMBL4094692` (`57.6%`)** | `CC1(C)CC(NC(=O)Nc2cccc(C#N)c2)c2ccccc2O1` | Moves `-CN` onto phenylurea ring to test `ASN95_A` vs `GLN148_A` dipole vector |
| **Neg-Ctrl (`des-CN` indane)** | `CC1(C)CC(NC(=O)Nc2ccccc2)c2ccccc21` | Removes aromatic `6-CN` nitrile anchor to verify active-site hydrogen bond cliff |