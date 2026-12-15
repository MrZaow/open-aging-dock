<!-- task_key=sar_panel:nlrp3_AI_DES_3c89bdab | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `INDAZOLE-ACID` (`nlrp3_AI_DES_3c89bdab`)
**Pocket Contacts**: `ALA227_A, ALA228_A, ARG351_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, ILE574_A, MET661_A` (`-9.606 kcal/mol`, `STABLE_BINDER 1.062 A`).

| Analog | SMILES | Modification & Rationale |
| :--- | :--- | :--- |
| **Parent (`meta-COOH`)** | `O=C(O)c1cccc(-n2nc(-c3ccc(F)cc3)c3ccccc32)c1` | Ultra-tight `1.062 A` MD reference (`QED 0.600`) |
| **SAR-1 (`para-COOH` walk)** | `O=C(O)c1ccc(-n2nc(-c3ccc(F)cc3)c3ccccc32)cc1` | Tests `ARG578_A` / `GLN624_A` ionic vector sensitivity (`meta` vs `para`) |
| **SAR-2 (`4-CF3` aryl)** | `O=C(O)c1cccc(-n2nc(-c3ccc(C(F)(F)F)cc3)c3ccccc32)c1` | Probing deep hydrophobic `ALA227_A`/`ILE411_A` pocket tolerance |
| **SAR-3 (`meta-tetrazole`)** | `Fc1ccc(-c2nn(-c3cccc(-c4nn[nH]n4)c3)c3ccccc23)cc1` | Non-carboxylate acid bioisostere removing `UGT` acyl-glucuronide risk |
| **Neg-Ctrl (`COOMe` ester)** | `COC(=O)c1cccc(-n2nc(-c3ccc(F)cc3)c3ccccc32)c1` | Neutral ester ablating ionic `ARG578_A` engagement (`COX` specificity control) |