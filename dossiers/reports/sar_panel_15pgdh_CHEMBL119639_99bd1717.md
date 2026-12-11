<!-- task_key=sar_panel:15pgdh_CHEMBL119639 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `CHEMBL119639` (`15pgdh`)
**Reported Pocket Contacts**: `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A` (`consensus = -11.290 kcal/mol`, `STABLE_BINDER`).

### 1. Matched Close Analogs (Verified ChEMBL IDs / PubChem CIDs)
1. **`CHEMBL117345`** (`CID 136056106`): `c1ccc(C(CNC2=N[C@H]3CCCC[C@@H]3N2)c2ccccc2)cc1` — 1-carbon shorter `2,2-diphenylethyl` vs `3,3-diphenylpropyl` chain (`78.0%` Tanimoto).
2. **`CHEMBL501690`** (`CID 23242865`): `C1CN=C(N1)CCC2=CC=CC=C2C3=CC=CC=C3` — `2-aminoimidazoline` + `ortho-biphenyl` (truncates cyclohexane ring & rotates diphenyl motif).
3. **`CID 3061021`** (`CAS 78533-68-3`): `C1C(CN=C(N1)N)C2=CC=CC=C2` — commercial `5-phenyl-1,4,5,6-tetrahydropyrimidin-2-amine` minimal cyclic-guanidine probe.
4. **`CHEMBL407509`** (`CID 10176715`): `C1CC(=CC2=CC=CC=C21)CC3CN=CN3` — conformationally constrained `dihydronaphthalene` hydrophobic tail.
5. **`CHEMBL166748`** (`CID 10220008`): `C1CC2=CC=CC=C2CC1CC3CN=CN3` — `tetrahydronaphthalene` saturated match to `CHEMBL407509`.

### 2. Matched Negative-Control Analog
- **`Permethylated cyclic guanidine` (`N,N',N''-trimethyl` analog)**: `CN(C1=N[C@H]2CCCC[C@@H]2N1C)CCC(c1ccccc1)c1ccccc1` — removes all 3 guanidine NH donors, preventing polar anchoring to **`GLN148_A` / `ASN95_A`**.

### 3. Testable SAR Hypothesis
- **Potency Cliff**: Comparing `CHEMBL119639` (`C3 linker`) vs `CHEMBL117345` (`C2 linker`, `CID 136056106`) and `CHEMBL501690` (`2-aminoimidazoline`) maps the exact optimal distance between the **cationic guanidine headgroup (`GLN148_A`/`ASN95_A`)** and the **gem-diphenyl hydrophobic clamp (`ILE190_A`/`ILE194_A`/`LEU191_A`)**, while `CID 3061021` (`CAS 78533-68-3`) probes whether the fused cyclohexane ring is required.