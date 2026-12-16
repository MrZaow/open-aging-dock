<!-- task_key=sar_panel:15pgdh_CHEMBL109415 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL109415`
**Pocket (`-10.697 kcal/mol`, `0.842 A`)**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A`.

| Analog | SMILES | Modification & Rationale |
| :--- | :--- | :--- |
| **Parent (`CHEMBL109415`)** | `C[C@@]12CCCCC1=CC(=O)C(C(=O)Nc1ccccc1)C2` | `0` ChEMBL `>=55%` analogs (`QED 0.841`, `CID 463176`) |
| **SAR-1 (`4-F` anilide)** | `C[C@@]12CCCCC1=CC(=O)C(C(=O)Nc1ccc(F)cc1)C2` | Blocks para-CYP aniline hydroxylation & probes `ILE190`/`LEU191` hydrophobic subpocket |
| **SAR-2 (`3-pyridyl` amide)** | `C[C@@]12CCCCC1=CC(=O)C(C(=O)Nc1cccnc1)C2` | Cuts `ALogP` (`3.7 -> ~2.6`) & adds H-bond acceptor near `GLN148_A`/`NAD302_A` |
| **SAR-3 (Saturated ketone)** | `C[C@@]12CCCCCC1CC(=O)C(C(=O)Nc1ccccc1)C2` | Reduces enone double bond to verify non-covalent binding without Michael reactivity |
| **Neg-Ctrl (`N-Me` anilide)** | `C[C@@]12CCCCC1=CC(=O)C(C(=O)N(C)c1ccccc1)C2` | Methylates amide `NH` to test `GLN148_A` H-bond donor necessity (`>10x` loss predicted) |