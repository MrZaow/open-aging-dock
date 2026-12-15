<!-- task_key=sar_panel:15pgdh_AI_DES_6a036148 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `PYRAZOLE-INDOLINE-CF3` (`15pgdh_AI_DES_6a036148`)
**Pocket Contacts**: `GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET213_A, NAD301_A` (`-10.418 kcal/mol`, `STABLE_BINDER 2.017 A`).

| Analog | SMILES | Modification & Rationale |
| :--- | :--- | :--- |
| **Parent** | `Cn1cc(-c2ccc3c(c2)CCN3C(=O)Cc2cccc(C(F)(F)F)c2)c(C(=O)O)n1` | Reference `m-CF3` + peripheral `pyrazole-COOH` (`QED 0.682`) |
| **SAR-1 (`3-Cl,5-F` swap)** | `Cn1cc(-c2ccc3c(c2)CCN3C(=O)Cc2cc(F)cc(Cl)c2)c(C(=O)O)n1` | Replaces `-CF3` with `3-Cl-5-F` to probe `ILE190`/`LEU139` halogen vector & lower `F`-load |
| **SAR-2 (`para-CONH2` amide)** | `Cn1cc(-c2ccc3c(c2)CCN3C(=O)Cc2cccc(C(F)(F)F)c2)c(C(N)=O)n1` | Neutral `-CONH2` bioisostere boosting cellular permeability vs acidic `-COOH` |
| **SAR-3 (Tetrazole isostere)** | `Cn1cc(-c2ccc3c(c2)CCN3C(=O)Cc2cccc(C(F)(F)F)c2)c(-c2nn[nH]n2)n1` | Acidic tetrazole avoiding acyl-glucuronide reactivity while engaging `GLN148_A` |
| **Neg-Ctrl (`COOMe` ester)** | `COC(=O)c1ncn(C)c1-c1ccc2c(c1)CCN2C(=O)Cc1cccc(C(F)(F)F)c1` | Blocks `COOH` H-bond donor/anionic salt bridge (`>10x` loss predicted) |