<!-- task_key=sar_panel:15pgdh_BROAD_02565 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — Losmapimod (`15pgdh_BROAD_02565`)
**Reported Pocket Contacts**: `GLN148_A, GLY184_A, LEU139_A, MET143_A, MET213_A, NAD302_A, PHE185_A, PRO183_A, SER138_A, THR246_A` (`consensus = -9.922 kcal/mol`, `STABLE_BINDER`).

### 1. Matched Close Analogs (Verified PubChem CIDs / ChEMBL IDs)
1. **`CHEMBL1784173`** (`CID 21914620`, **`CAS 585543-20-0`**): `Cc1c(F)cc(C(=O)NC2CC2)cc1-c1ccc(C(=O)NCC(C)C)cn1` — neopentyl -> isobutyl truncation (tests hydrophobic packing vs `LEU139`/`MET143`/`MET213`).
2. **`CHEMBL1784172`** (`CID 21914667`): `Cc1c(F)cc(C(=O)NC2CC2)cc1-c1ccc(C(=O)NCC2CC2)cn1` — neopentyl -> cyclopropylmethyl rigidification.
3. **`CHEMBL5849787`** (`CID 135283535`): `CCCCCNC(=O)c1ccc(-c2cc(C(=O)NC3CC3)cc(F)c2C)nc1` — neopentyl -> linear n-pentyl (probes steric tolerance at `MET213`/`PHE185`).
4. **`CHEMBL5864316`** (`CID 135283634`): `Cc1c(F)cc(C(=O)NC2CC2)cc1-c1ccc(C(=O)NCC(C)(C)C)nn1` — pyridine -> pyridazine core walk (tests H-bond acceptor near `SER138`/`NAD302`).
5. **`CHEMBL1784177`** (`CID 44480444`): `Cc1c(F)cc(C(=O)NC2CC2)cc1-c1ccc(C(=O)N[C@@H](C)C(C)(C)C)cn1` — alpha-methyl branching on neopentyl amide.

### 2. Matched Negative-Control Analog
- **`N,N-dimethyl bis-tertiary-amide analog`**: `Cc1c(F)cc(C(=O)N(C)C2CC2)cc1-c1ccc(C(=O)N(C)CC(C)(C)C)cn1` — N-methylates both secondary amide NH donors, abolishing H-bond donation to `GLN148_A` / `SER138_A` / `NAD302_A` and creating a steric clash on the cyclopropyl/neopentyl amide.

### 3. Testable SAR Hypothesis
- **Potency Cliff**: If `CHEMBL5864316` (pyridazine) gains potency or `CHEMBL1784173` (isobutyl) loses >=5-fold potency vs losmapimod, the **neopentyl tert-butyl group** anchors a tight hydrophobic subpocket (`LEU139`/`MET143`/`MET213`) while the bis-amide NHs remain essential (`>20-fold` drop in the N,N-dimethyl negative control).