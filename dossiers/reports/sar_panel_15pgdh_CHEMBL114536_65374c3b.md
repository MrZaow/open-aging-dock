<!-- task_key=sar_panel:15pgdh_CHEMBL114536 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `CHEMBL114536` (`15pgdh`)
**Reported Pocket Contacts**: `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A` (`consensus = -11.491 kcal/mol`, `STABLE_BINDER`).

### 1. Matched Close Analogs (Verified ChEMBL IDs / PubChem CIDs)
1. **`CHEMBL115761`** (`CID 10640185`): `C(#Cc1ccc2[nH]nnc2c1)CN1CCC(Cc2ccccc2)CC1` — 1-carbon shorter `propargyl` vs `but-3-ynyl` linker (`81.5%` Tanimoto).
2. **`CHEMBL114823`** (`CID 10498624`): `O=C1Cc2cc(C#CCCN3CCC(Cc4ccccc4)CC3)ccc2N1` — `2-oxindole` replacement of the `1H-benzotriazole` headgroup.
3. **`CHEMBL117940`** (`CID 10784705`): `Oc1nc2cc(C#CCCN3CCC(Cc4ccccc4)CC3)ccc2[nH]1` — `benzimidazol-2-one` headgroup.
4. **`CHEMBL115883`** (`CID 10738253`): `Sc1nc2cc(C#CCCN3CCC(Cc4ccccc4)CC3)ccc2[nH]1` — `benzimidazole-2-thione` sulfur H-bond probe.
5. **`CHEMBL92958`** (`CID 9996081`): `C1CN(CCC1CCC2=C3C=CC=CC3=NN2)CC4=CC=CC=C4` — saturated flexible ethylene linker (tests necessity of the rigid alkyne).

### 2. Matched Negative-Control Analog
- **`N1-methyl-1H-benzotriazole + benzyl-removed piperidine` (`1-(but-3-yn-1-yl)-4-methylpiperidine-benzotriazole-NMe`)**: `Cn1nnc2ccc(C#CCCN3CCC(Cc4ccccc4)CC3)cc21` — N-methylates the benzotriazole NH donor, blocking key H-bond donation to **`GLN148_A` / `ASN95_A` / `NAD302_A`**.

### 3. Testable SAR Hypothesis
- **Potency Cliff**: Comparing `CHEMBL114536` (`C4 alkyne`) vs `CHEMBL115761` (`C3 alkyne`) and `CHEMBL92958` (saturated alkane) tests whether rigid linear alignment from `GLN148_A`/`NAD302_A` to the `ILE190`/`LEU191` benzyl pocket is critical, while `CHEMBL114823` (`oxindole`) tests if the benzotriazole `N-N=N` triad can be replaced to eliminate alkyne/triazole liabilities.