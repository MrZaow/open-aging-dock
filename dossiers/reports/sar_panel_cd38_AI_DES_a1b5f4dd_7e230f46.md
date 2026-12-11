<!-- task_key=sar_panel:cd38_AI_DES_a1b5f4dd | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `AI_DES_a1b5f4dd` (`CD38-MORPH-QONE-03`)
**Reported Pocket Contacts**: `ASP155_A, GLU146_A, LYS129_A, NA7402_A, TRP125_A, TRP189_A, VAL185_A` (`consensus = -11.399 kcal/mol`, `STABLE_BINDER`).

### 1. Matched Analogs (Verified PubChem CIDs)
1. **`CID 58375318`**: `CC1(C2CC3=C(C1(CCN2C(=O)C4=CC5=C(C=C4)NC(=O)CC5)C)C=CC=C3O)C` — exact `3,4-dihydroquinolin-2(1H)-one` + `benzomorphan` matched pair (direct test of morphinan vs simpler benzomorphan & unsaturation in the lactam).
2. **`CID 11667832`** (Samidorphan-amide analog): `C1CC1CN2CCC34CC(=O)CCC3(C2CC5=C4C(=C(C=C5)C(=O)N)O)O` — phenolic morphinan-6-one core without the quinolinone tail.
3. **`CID 16220172`**: `CC(C)(C)C1=CC(=C(C=C1NC(=O)C2=CNC3=CC=CC=C3C2=O)O)C(C)(C)C` — simplified open phenolic quinolinone-amide.
4. **Aripiprazole (`CID 60795`, `CAS 129722-12-9`)**: `C1CC(=O)NC2=C1C=CC(=C2)OCCCCN3CCN(CC3)C4=C(C(=CC=C4)Cl)Cl` — commercial `3,4-dihydroquinolin-2(1H)-one` anchor probe.
5. **Flumequine (`CID 3374`, `CAS 42835-25-6`)**: `CC1CCC2=C3N1C=C(C(=O)C3=CC(=C2)F)C(=O)O` — commercial tricyclic quinolone core probe.

### 2. Matched Negative-Control Analog
- **`O-methylated + N-methylated quinolinone analog`**: `COc1ccc2c(c1)C(=O)[C@@H]1N(C(=O)c3ccc4n(C)c(=O)ccc4c3)CC[C@@]21CCCC1` — caps BOTH the phenolic `-OH` (`-OCH3`) and the quinolinone lactam `NH` (`N-Me`), abolishing H-bonding to **`GLU146_A` / `ASP155_A`**.

### 3. Testable SAR Hypothesis
- **Potency Cliff**: If `CID 58375318` matches `AI_DES_a1b5f4dd` within 2-fold while `CID 11667832` (lacking the quinolinone) loses `>20-fold` potency, the **quinolin-2(1H)-one** drives `TRP125_A`/`TRP189_A` stacking + `GLU146_A` H-bonding while the simpler **benzomorphan (`CID 58375318`)** eliminates 2 stereocenters.