<!-- task_key=sar_panel:15pgdh_CHEMBL113346 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL113346`
**Pocket (`9PFL`, `-9.784 kcal/mol`, `1.437 A`)**: `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, NAD302_A, PHE185_A`.

| Analog | SMILES | Source & Rationale |
| :--- | :--- | :--- |
| **Parent (`CHEMBL113346`)** | `Nc1ccc(S(=O)(=O)Nc2cc(-c3ccccc3)no2)cc1` | Free `4-NH2` (`ALogP 2.72`, `PSA 98.22 A^2`, `CID 44340725`) |
| **`CHEMBL4284084` (`63.3%`)** | `O=c1[nH]c2ccc(S(=O)(=O)Nc3cc(-c4ccccc4)no3)cc2[nH]1` | Cyclic benzimidazolone isostere eliminating free aniline `Ames` liability |
| **`CHEMBL27135` (`62.2%`)** | `Nc1ccc(S(=O)(=O)Nc2cc(-c3ccccc3)on2)cc1` | Regio-inverted isoxazole testing `O/N` heteroatom electronics at `ASN95_A` |
| **`N-Ac` acetamide** | `CC(=O)Nc1ccc(S(=O)(=O)Nc2cc(-c3ccccc3)no2)cc1` | Acylated `NH` probe suppressing `CYP1A2` `N`-hydroxylation |
| **Neg-Ctrl (`des-NH2` Ph)** | `O=S(=O)(Nc1cc(-c2ccccc2)no1)c1ccccc1` | Removes para-`NH2` donor completely (`GLN148_A` H-bond cliff test) |