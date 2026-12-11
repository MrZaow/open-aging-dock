<!-- task_key=sar_panel:15pgdh_AI_PERI_08 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `AI_PERI_08` (`15pgdh`)
**Reported Pocket Contacts**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, NAD302_A, PHE185_A, PRO183_A` (`consensus = -10.974 kcal/mol`, `STABLE_BINDER`).

### 1. Matched Analogs (Verified ChEMBL IDs, 1-Step from `4-benzylpiperidine` `CID 31738` / `CAS 31252-42-3`)
1. **`CHEMBL124873`** (`84.3%` Tanimoto): `O=C(c1cc2c(O)cccc2[nH]1)N1CCC(Cc2ccccc2)CC1` — direct **des-para-COOH** matched pair (isolates the contribution of the terminal carboxylic acid).
2. **`CHEMBL373977`** (`66.7%` Tanimoto): `Nc1cccc2[nH]c(C(=O)N3CCC(Cc4ccccc4)CC3)cc12` — `4-NH2` indole bioisostere replacing the `4-OH` UGT-prone phenol.
3. **`CHEMBL126929`** (`66.7%` Tanimoto): `O=C(c1cc2c(O)cc(O)cc2[nH]1)N1CCC(Cc2ccccc2)CC1` — `4,6-dihydroxyindole` extra H-bond donor probe.
4. **`CHEMBL476625`** (`60.7%` Tanimoto): `O=C(c1cc2ccccc2[nH]1)N1CCC(Cc2ccccc2)CC1` — `des-OH` unsubstituted indole control (tests necessity of the 4-OH H-bond).
5. **`CHEMBL220441`** (`59.4%` Tanimoto): `CS(=O)(=O)Nc1cccc2[nH]c(C(=O)N3CCC(Cc4ccccc4)CC3)cc12` — `4-methanesulfonamido` indole (UGT-resistant acidic NH bioisostere).

### 2. Matched Negative-Control Analog
- **`4-methoxy-1-methylindole methyl ester`**: `COC(=O)c1ccc(CC2CCN(C(=O)c3cc4c(OC)cccc4n3C)CC2)cc1` — methylates all three polar handles (4-OH, indole NH, and para-COOH), completely disrupting H-bonding to **`GLN148_A` / `NAD302_A`**.

### 3. Testable SAR Hypothesis
- **Potency Cliff**: Comparing `AI_PERI_08` (`4-OH + para-COOH`) vs `CHEMBL124873` (`4-OH`, no `COOH`) and `CHEMBL476625` (`des-OH`, no `COOH`) decouples the **4-hydroxyindole warhead** from the **para-benzoic acid**, while `CHEMBL373977` (`4-NH2`) and `CHEMBL220441` (`4-NHSO2Me`) test non-phenolic replacements that avoid Phase II UGT glucuronidation.