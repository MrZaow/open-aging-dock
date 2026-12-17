<!-- task_key=sar_panel:15pgdh_CHEMBL52390 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL52390`
**Pocket (`9PFL`, `-10.367 kcal/mol`, `1.288 A`)**: `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`.

| Analog | SMILES | Source & Rationale |
| :--- | :--- | :--- |
| **Parent (`CHEMBL52390`)** | `O=C1NC(Cc2c[nH]c3ccccc23)C(=O)N1CCCc1ccccc1` | `C3` phenylpropyl linker (`CID 10904155`, `1.288 A`) |
| **`CHEMBL49020` (`87.0%`)** | `O=C1NC(Cc2c[nH]c3ccccc23)C(=O)N1CCc1ccccc1` | `C2` phenethyl linker contraction (`CB1` margin watch) |
| **`CHEMBL1377843` (`75.0%`)** | `O=C1NC(Cc2c[nH]c3ccccc23)C(=O)N1Cc1ccccc1` | `C1` benzyl truncation probing optimal `ILE190_A`/`MET143_A` reach |
| **`CHEMBL433462` (`75.5%`)** | `CCCCN1C(=O)NC(Cc2c[nH]c3ccccc23)C1=O` | Flexible `n-Bu` tail decoupling aryl pi-stacking |
| **Neg-Ctrl (`N-Me` indole)** | `Cn1cc(CC2NC(=O)N(CCCc3ccccc3)C2=O)c2ccccc21` | Caps indole `NH` H-bond donor (`ASN95_A`/`GLN148_A` cliff check) |