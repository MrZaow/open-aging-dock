<!-- task_key=sar_panel:15pgdh_CHEMBL4436070 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL4436070`
**Pocket (`9PFM`, `-10.851 kcal/mol`, `1.746 A`)**: `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, MET213_A, NAD301_A`.

| Analog | SMILES | Source & Rationale |
| :--- | :--- | :--- |
| **Parent (`CHEMBL4436070`)** | `O=C(Nn1cnnc1)c1cccc(S(=O)(=O)Nc2cc(C(F)(F)F)ccc2Cl)c1` | `CID 2324749`, `PSA 105.98`, `Mcl-1 19 uM` |
| **SAR-1 (`3-Py` amide swap)** | `O=C(Nc1cccnc1)c1cccc(S(=O)(=O)Nc2cc(C(F)(F)F)ccc2Cl)c1` | Replaces `N-aminotriazole` hydrazide bond with metabolically stable `3-aminopyridine` |
| **SAR-2 (`1-Me-pyrazol-4-yl`)** | `Cn1cc(NC(=O)c2cccc(S(=O)(=O)Nc3cc(C(F)(F)F)ccc3Cl)c2)cn1` | Stable `C-linked` pyrazole probing `ASN95_A`/`NAD301_A` dipole |
| **`CHEMBL1325295` (`62.5%`)** | `CC1CC(C)CN(C(=O)c2cccc(S(=O)(=O)Nc3cc(C(F)(F)F)ccc3Cl)c2)C1` | Tertiary cis-dimethylpiperidine lacking amide `NH` donor (`S9`-stable baseline) |
| **Neg-Ctrl (`CHEMBL2289612` `63.5%`)** | `O=S(=O)(Nc1cc(C(F)(F)F)ccc1Cl)c1cccc(C(F)(F)F)c1` | Replaces entire amide-triazole tail with `3-CF3` to test `GLN148_A` anchor cliff |