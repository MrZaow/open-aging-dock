<!-- task_key=sar_panel:15pgdh_CHEMBL59969 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL59969`
**Pocket (`9PFL`, `-10.323 kcal/mol`, `1.728 A`)**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`.

| Analog | SMILES | Source & Rationale |
| :--- | :--- | :--- |
| **Parent (`CHEMBL59969`)** | `Cn1c(=O)cc(Nc2ccc3c(c2)CCC3)[nH]c1=O` | `N1-Me` polar reference (`ALogP 1.31`, `QED 0.852`) |
| **`CHEMBL293604` (`71.1%`)** | `CCn1c(=O)cc(Nc2ccc3c(c2)CCC3)[nH]c1=O` | `N1-Et` step probing `ILE190_A`/`LEU191_A` pocket fill |
| **`CHEMBL64693` (`71.7%`)** | `CCCn1c(=O)cc(Nc2ccc3c(c2)CCC3)[nH]c1=O` | `N1-Pr` extension mapping hydrophobic limit (`ALogP` tune) |
| **`CHEMBL65141` (`68.8%`)** | `CCCCn1c(=O)cc(Nc2ccc3c(c2)CCC3)[nH]c1=O` | `N1-Bu` check testing steric tolerance near `NAD302_A` |
| **Neg-Ctrl (`N3-Me` cap)** | `Cn1c(=O)cc(Nc2ccc3c(c2)CCC3)n(C)c1=O` | Permethylated uracil blocking `N3-H` H-bond donor (`GLN148_A`) |