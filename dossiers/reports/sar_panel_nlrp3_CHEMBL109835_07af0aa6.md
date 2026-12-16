<!-- task_key=sar_panel:nlrp3_CHEMBL109835 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `nlrp3_CHEMBL109835`
**Pocket (`7PZC`, `-9.732 kcal/mol`, `0.984 A`)**: `ALA227_A, ALA228_A, ARG351_A, ARG578_A, ASP662_A, ILE411_A, ILE574_A, MET408_A, PHE575_A, PRO352_A`.

| Analog | SMILES | Source & Rationale |
| :--- | :--- | :--- |
| **Parent (`CHEMBL109835`)** | `N#Cc1ccc(CN2c3ccccc3C(=O)N(Cc3ccccc3)S2(=O)=O)cc1` | `4-CN` sultam (`0.984 A` MD, `MRC5 CC50 62 uM`) |
| **`CHEMBL409724` (`67.3%`)** | `N#Cc1ccc(CN2c3ccsc3C(=O)N(Cc3ccccc3)S2(=O)=O)cc1` | Thiophene-fused sultam bioisostere probing `PHE575_A`/`PRO352_A` ring electronics |
| **`CHEMBL107317` (`72.1%`)** | `O=C1c2ccccc2N(Cc2ccccc2)S(=O)(=O)N1Cc1ccc(Cl)cc1` | `4-Cl` at `N2` testing lipophilic halogen fill vs `N4` (`N4-CN` swap) |
| **`CHEMBL320807` (`72.1%`)** | `O=C1c2ccccc2N(Cc2ccc(Cl)cc2)S(=O)(=O)N1Cc1ccccc1` | `N4` vs `N2` regio-isomeric `4-Cl` check mapping `ALA227`/`ARG578` asymmetry |
| **Neg-Ctrl (`CHEMBL106392` `76.9%`)** | `O=C1c2ccccc2N(Cc2ccccc2)S(=O)(=O)N1Cc1ccccc1` | Symmetric dibenzyl removing polar `4-CN` `ARG578_A` anchor |