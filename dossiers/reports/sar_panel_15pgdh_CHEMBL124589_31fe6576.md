<!-- task_key=sar_panel:15pgdh_CHEMBL124589 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL124589`
**Pocket (`9PFL`, `-9.867 kcal/mol`, `1.482 A`)**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`.

| Analog | SMILES | Modification & Rationale |
| :--- | :--- | :--- |
| **Parent (`CHEMBL124589`)** | `Nc1cc(Cl)nc(NCc2ccc3ccccc3c2)n1` | `0` ChEMBL `>=70%` hits (`CID 470510`, `1.482 A`) |
| **SAR-1 (`des-Cl` pyrimidine)** | `Nc1ccnc(NCc2ccc3ccccc3c2)n1` | Tests `6-Cl` halogen contact (`ALA140_A`/`MET143_A`) & aqueous solubility |
| **SAR-2 (`6-quinolinyl` swap)** | `Nc1cc(Cl)nc(NCc2ccc3ncccc3c2)n1` | Inserts `N` into naphthalene (`ALogP 3.5 -> 2.4`) cutting `CYP`/lipophilicity |
| **SAR-3 (`N-Me` benzylamine)** | `CN(Cc1ccc2ccccc2c1)c1nc(N)cc(Cl)n1` | Caps secondary amine `NH` donor to test `GLN148_A` H-bond need |
| **Neg-Ctrl (`4-OH` pyrimidinone)** | `O=c1cc(Cl)nc(NCc2ccc3ccccc3c2)[nH]1` | Replaces `4-NH2` donor with tautomerizable pyrimidinone (`DHFR` control) |