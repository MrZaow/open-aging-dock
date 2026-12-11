<!-- task_key=sar_panel:15pgdh_BROAD_01797 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — Filgotinib (`15pgdh_BROAD_01797`)
**Reported Pocket Contacts**: `GLN147_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET213_A, NAD301_A, PHE185_A, PRO144_A` (`consensus = -9.898 kcal/mol`, `STABLE_BINDER`).

### 1. Matched Close Analogs (Verified PubChem CIDs / CAS)
1. **Solcitinib (`GSK2586184`)** (`CID 44603362`, **`CAS 1206163-45-2`**): `CC1(CN(C1)C(=O)C2=CC=C(C=C2)C3=CC=CC4=NC(=NN43)NC(=O)C5CC5)C` — thiomorpholine-dioxide -> dimethylazetidine amide (commercial JAK1 probe).
2. **`TUL01101`** (`CID 146408604`, **`CAS 2411222-97-2`**): `C1CC1C(=O)NC2=NN3C(=N2)C=CC=C3C4CCC5(CC4)CN(C5)C(=O)C6CC6(F)F` — saturated spiro-azetidine replacement of the phenyl-thiomorpholine dioxide.
3. **`CHEMBL5758609`** (`CID 71676082` / `ChEMBL`): `O=C(Nc1nc2cccc(-c3ccc(CN4CCCC4)cc3)n2n1)C1CC1` — basic pyrrolidine tail replacing neutral sulfone (probes `GLN147`/`GLN148` polar subpocket).
4. **`CHEMBL3651601`**: `O=C(Nc1nc2cccc(-c3ccc(CN4CCCCC4)cc3)n2n1)C1CC1` — piperidine ring expansion.
5. **`CHEMBL3360354`**: `CN1CCN(Cc2ccc(-c3cccc4nc(NC(=O)C5CC5)nn34)cc2)CC1` — N-methylpiperazine polar vector.

### 2. Matched Negative-Control Analog
- **`N-methyl-cyclopropanecarboxamide analog`**: `CN(C(=O)C1CC1)c1nc2cccc(-c3ccc(CN4CCS(=O)(=O)CC4)cc3)n2n1` — blocks the critical exocyclic amide NH donor (`GLN148_A` / `NAD301_A` contact AND abolishes JAK1 hinge binding).

### 3. Testable SAR Hypothesis
- **Selectivity Divergence**: Because the sulfonyl-thiomorpholine projects toward solvent/entrance (`ILE190`/`LEU191`) in 15-PGDH while `JAK1` relies on the `[1,2,4]triazolo[1,5-a]pyridine` NH hinge, replacing the aryl-sulfone with `TUL01101` or `CHEMBL5758609` probes whether 15-PGDH activity tracks with `JAK1` or diverges >=10-fold.