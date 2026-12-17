<!-- task_key=sar_panel:15pgdh_CHEMBL4435939 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL4435939`
**Pocket (`9PFL`, `-10.119 kcal/mol`, `1.234 A`)**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, MET143_A, NAD302_A, PHE185_A, PRO183_A, SER138_A`.

| Analog | SMILES | Source & Rationale |
| :--- | :--- | :--- |
| **Parent (`CHEMBL4435939`)** | `N#Cc1ccc(CCc2nc3cc(-c4ccco4)cnc3[nH]2)cc1` | `4-CN` reference (`1.234 A` MD, `CID 57940898`) |
| **`CHEMBL4452257` (`75.5%`)** | `Fc1ccc(CCc2nc3cc(-c4ccco4)cnc3[nH]2)cc1` | `4-F` replaces `-CN` H-bond acceptor (`SER138_A` dipole test) |
| **`CHEMBL4455974` (`75.5%`)** | `Clc1ccc(CCc2nc3cc(-c4ccco4)cnc3[nH]2)cc1` | `4-Cl` hydrophobic vector near `LEU139_A`/`ILE190_A` |
| **`3-Pyridyl` furan swap** | `N#Cc1ccc(CCc2nc3cc(-c4cccnc4)cnc3[nH]2)cc1` | Eliminates `2-furan` CYP epoxidation reactive metabolite alert |
| **Neg-Ctrl (`CHEMBL4461223` `76.5%`)** | `c1ccc(CCc2nc3cc(-c4ccco4)cnc3[nH]2)cc1` | Unsubstituted phenyl (`4-CN` H-bond contribution baseline) |