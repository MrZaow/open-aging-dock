<!-- task_key=sar_panel:cd38_CHEMBL125343 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `CHEMBL125343` (`cd38`)
**Reported Pocket Contacts**: `ASP155_A, ASP156_A, GLU146_A, LYS129_A, NA7402_A, SER186_A, THR221_A, TRP125_A, TRP189_A, VAL185_A` (`consensus = -11.672 kcal/mol`, `STABLE_BINDER`).

### 1. Matched Close Analogs (Verified PubChem CIDs / ChEMBL IDs)
1. **`L-366,509`** (`CID 3083288`, **`CAS 138382-23-7`**): `CC1(C2CCC1(C(C2)(CC(=O)O)O)CS(=O)(=O)N3CCC4(CC3)C=CC5=CC=CC=C45)C` — commercial Merck OTR probe replacing phenyl-spiroindene + camphor ketone with `2-hydroxy-2-(carboxymethyl)camphane` (tests `LYS129_A`/`SER186_A` carboxylate salt bridge).
2. **`CHEMBL341119`** (`CID 44351051`): `CC1(C)C2CC[C@@]1(CS(=O)(=O)N1CCC3(CC1)c1ccccc1-c1ccccc13)C(=O)C2` — spirofluorene core removing the 2-phenyl rotatable torsion.
3. **`CHEMBL341339`** (`CID 9981665`): close stereoisomeric/carboxylated camphane match to `L-366,509`.
4. **`CHEMBL339155`** (`CID 9984805`): `CC1(C2CCC1(C(C2)NC(=O)CCC3CCCNC3)CS(=O)(=O)N4CCC5(CCC6=CC=CC=C65)CC4)C` — piperidinylpropyl amide on camphane (probes `GLU146_A`/`ASP155_A` basic contact).
5. **`CHEMBL338490`** (`CID 9984984`): phenylpropyl amide neutral match to `CHEMBL339155`.

### 2. Matched Negative-Control Analog
- **`Des-camphor-ketone truncated phenyl-piperidine sulfonamide` (`N-(spiroindene)methanesulfonamide` / `1-methyl-spiroindene`)**: `CS(=O)(=O)N1CCC2(C=C(c3ccccc3)c3ccccc32)CC1` — deletes the entire bicyclic camphor ketone (`C=O` H-bond acceptor to `SER186_A`/`THR221_A` and hydrophobic `VAL185_A` fill).

### 3. Testable SAR Hypothesis
- **Potency Cliff**: If `CHEMBL341119` (`spirofluorene`) retains CD38 potency while `L-366,509` (`CAS 138382-23-7`) gains or loses `>10-fold` potency, the **camphor carbonyl oxygen vs carboxylate** dictates orientation against `LYS129_A`/`SER186_A`, while `TRP125_A`/`TRP189_A` strictly require the rigid spiro-indene/fluorene aromatic plane (predicted `>50-fold` loss on truncating camphor in the negative control).