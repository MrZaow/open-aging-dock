<!-- task_key=sar_panel:cd38_CD38_W3_02 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `CD38_W3_02` (`phthalazin-1(2H)-one`)
**Reported Pocket Contacts**: `ASP155_A, ASP156_A, GLU146_A, LYS129_A, LYS190_A, NA7402_A, SER186_A, SER224_A, THR221_A, TRP125_A, TRP189_A, VAL185_A, VAL225_A` (`consensus = -9.698 kcal/mol`, `STABLE_EXPLICIT`).

### 1. Matched Commercial / ChEMBL Analogs (PubChem `fastsimilarity_2d`)
1. **`78c` (Quinolinone Benchmark, `CID 118736856`, `CAS 1700637-55-3`)**: `CN1C2=C(C=C(C=C2)C3=CN=CS3)C(=CC1=O)NC4CCC(CC4)OCCOC` — commercial N-methylquinolinone parent benchmark.
2. **`CHEMBL3426033` (`CID 118736855`)**: `CC1=CC(=CC2=C1NC(=O)C=C2NC3CCC(CC3)OCCOC)C4=CN=CS4` — NH-quinolinone with the exact same `8-methyl` + `trans-4-(2-methoxyethoxy)cyclohexyl` + `thiazol-5-yl` substituents (1-atom N->CH core match!).
3. **`CHEMBL3426035` (`CID 118736857`)**: `CC1=CC(=CC2=C1N(C(=O)C=C2NC3CCC(CC3)OCCOC)C)C4=CN=CS4` — N-Me lactam match.
4. **`CHEMBL3426037` (`CID 118736859`)**: `CC1=CC(=CC2=C1NC(=O)C=C2NC3CCC(CC3)OC)C4=CN=CS4` — shortened `methoxy` vs `2-methoxyethoxy` tail.
5. **`CHEMBL3426039` (`CID 118736861`)**: `CC1=CC(=CC2=C1N(C(=O)C=C2NC3CCC(CC3)OC)C)C4=CN=CS4` — N-Me + `methoxy` double match.

### 2. Matched Negative-Control Analog
- **`2-methyl-4-(methylamino)-phthalazinone / N-Me cap`**: `COCCO[C@H]1CC[C@H](N(C)c2nn(C)c(=O)c3c(C)cc(-c4cncs4)cc23)CC1` — blocks BOTH the phthalazinone lactam NH and the 4-NH H-bond donors required to engage `GLU146_A` / `ASP155_A` / `SER186_A`.

### 3. Testable SAR Hypothesis
- **SAR Cliff**: Comparing `CD38_W3_02` vs `CHEMBL3426033` (`NH`) and `CHEMBL3426035` (`N-Me`) directly tests whether the extra diaza `N2` of the phthalazinone improves CD38 `GLU146`/`THR221` binding while suppressing `PARP1` vs quinolinone `78c`, and whether truncating `COCCO` -> `CO` (`CHEMBL3426037`) loses `SER224_A` polar engagement.