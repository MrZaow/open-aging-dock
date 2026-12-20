<!-- task_key=sar_panel:15pgdh_CHEMBL121885 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL121885`
**Docking & MD**: `consensus = -9.907 kcal/mol`, `md_verdict = STABLE_BINDER` (`RMSD = 1.945 A`).
**15-PGDH Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`.
**Parent (`CHEMBL121885`)**: `CID 11301624` | SMILES `c1ccc(Oc2ccc(-c3cc(C4CCNCC4)n[nH]3)cc2)cc1` | `MW 319.4` | `TPSA 49.9` | `XLogP 3.6`.
**Retrieval Basis**: ChEMBL `/similarity/{parent}/70.json` (`CHEMBL5572813` at 76.9%) supplemented with `/55.json?limit=25` + PubChem PUG-REST.

### 1. Matched Close Analogs (ChEMBL + PubChem PUG-REST)
| ChEMBL ID | PubChem CID | Tanimoto | MW / TPSA / XLogP | Canonical / Isomeric SMILES | Pocket Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL5572813` | `CID 66490949` | `76.9%` | `227.30` / `40.7` / `2` | `c1ccc(-c2cc(C3CCNCC3)n[nH]2)cc1` | Des-phenoxy truncation (`CAS 885654-40-0`, PubChem vendors=True); tests loss of `ILE190_A`/`ILE194_A`/`PHE185_A` lipophilic tail |
| `CHEMBL120277` | `CID 11254426` | `68.2%` | `277.4` / `40.7` / `3.3` | `c1ccc2cc(-c3cc(C4CCNCC4)n[nH]3)ccc2c1` | 2-naphthyl biaryl replacement for 4-phenoxyphenyl; rigid planar hydrophobic probe for `LEU191_A`/`MET143_A` |
| `CHEMBL5568981` | `CID 66490820` | `65.1%` | `245.29` / `40.7` / `2.1` | `Fc1ccc(-c2cc(C3CCNCC3)n[nH]2)cc1` | 4-fluorophenyl truncation (`CAS 1432052-67-9`, PubChem vendors=True); probes `ALA140_A`/`MET143_A` electronics without distal PhO |
| `CHEMBL1241462` | `CID 46937430` | `62.8%` | `228.29` / `53.6` / `1` | `c1cc(-c2cc(C3CCNCC3)n[nH]2)ccn1` | 4-pyridyl swap (`ETP-45835`, `CAS 794510-70-6`, PubChem vendors=True); `XLogP 3.6 -> 1.0` polarity probe near `GLN148_A`/`NAD302_A` |
| `CHEMBL5573514` | `CID 176376044` | `60.9%` | `295.30` / `40.7` / `2.9` | `FC(F)(F)c1ccc(-c2cc(C3CCNCC3)n[nH]2)cc1` | 4-(trifluoromethyl)phenyl swap; retains para lipophilicity (`XLogP 2.9`) without the diphenyl ether |

### 2. Matched Negative-Control Analog Hypothesis
- **N-methylpyrazole / N-acetylpiperidine (`N-Me/N-Ac` double cap)**: `CC(=O)N1CCC(c2cc(-c3ccc(Oc4ccccc4)cc3)n(C)n2)CC1`
- **Mechanistic Basis**: Methylates the pyrazole NH and acetylates the basic piperidine NH (`HBD: 2 -> 0`), eliminating both polar H-bond donors and basic amine salt-bridging/H-bonding toward `GLN148_A`, `GLY184_A`, and `NAD302_A`.

### 3. Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Panel)
- In the **15-PGDH fluorometric NADH/PGE2 enzyme panel** (Ex/Em 340/460 nm), `CHEMBL5572813` (des-phenoxy, MW 227.3, XLogP 2.0) and `CHEMBL1241462` (`ETP-45835`, 4-pyridyl, XLogP 1.0) test whether deleting the `4-phenoxyphenyl` ether triggers a `>=10-fold` potency cliff by vacating the hydrophobic `PHE185_A`/`ILE190_A`/`ILE194_A`/`LEU191_A` subpocket, while `CHEMBL120277` (2-naphthyl) and `CHEMBL5573514` (`4-CF3`) test compact hydrophobic rescue. A `>20-fold` loss in the `N-Me/N-Ac` negative control confirms necessity of the pyrazole/piperidine donor motif near `GLN148_A` and `NAD302_A`.