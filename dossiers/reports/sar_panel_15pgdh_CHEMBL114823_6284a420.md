<!-- task_key=sar_panel:15pgdh_CHEMBL114823 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `CHEMBL114823` (`15pgdh`)
**Reported Pocket Contacts**: `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A` (`consensus = -11.168 kcal/mol`, `STABLE_BINDER`).

### 1. Matched Analogs (Verified ChEMBL IDs / PubChem CIDs)
1. **`CHEMBL116224`** (`81.8%` Tanimoto): `O=C1Cc2cc(C#CCN3CCC(Cc4ccccc4)CC3)ccc2N1` — 1-carbon shorter `propargyl` vs `but-3-ynyl` linker.
2. **`CHEMBL324940`** (`72.1%` Tanimoto): `O=C1COc2cc(C#CCCN3CCC(Cc4ccccc4)CC3)ccc2N1` — `2H-1,4-benzoxazin-3(4H)-one` ring expansion of the oxindole.
3. **`CHEMBL113936`** (`70.0%` Tanimoto): `O=C1Nc2ccc(C#CCCN3CCC(Cc4ccccc4)CC3)cc2C1=O` — `isatin` (`2,3-dioxoindoline`) headgroup with extra H-bond acceptor.
4. **`CHEMBL117940`** (`CID 10784705`, `69.9%` Tanimoto): `Oc1nc2cc(C#CCCN3CCC(Cc4ccccc4)CC3)ccc2[nH]1` — `benzimidazol-2-one` bioisostere.
5. **`CHEMBL114536`** (`CID 10736249`): `C(#Cc1ccc2[nH]nnc2c1)CCN1CCC(Cc2ccccc2)CC1` — `1H-benzotriazole` H-bond donor/acceptor headgroup.

### 2. Matched Negative-Control Analog
- **`N-methyl-oxindole + C-benzyl deletion` (`1-methyl-5-(4-(4-methylpiperidin-1-yl)but-1-yn-1-yl)indolin-2-one`)**: `CN1c2ccc(C#CCCN3CCC(C)CC3)cc2CC1=O` — N-methylates the oxindole lactam NH (blocking H-bond donation to **`GLN148_A` / `ASN95_A` / `NAD302_A`**) and removes the terminal phenyl ring engaging `ILE190_A`/`ILE194_A`/`LEU191_A`.

### 3. Testable SAR Hypothesis
- **Potency Cliff**: Comparing `CHEMBL114823` (`oxindole`) vs `CHEMBL116224` (`C3 alkyne`), `CHEMBL324940` (`benzoxazinone`), and `CHEMBL113936` (`isatin`) defines the exact headgroup geometry needed to bridge `NAD302_A`/`GLN148_A` without losing the hydrophobic `4-benzylpiperidine` anchor.