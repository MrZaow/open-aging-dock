<!-- task_key=sar_panel:15pgdh_CHEMBL37093 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched-Analog SAR Panel — `15pgdh_CHEMBL37093`
- **Parent**: `CHEMBL37093` (`PubChem CID 14810882`) | Consensus `-10.346 kcal/mol` | MD RMSD `1.457 A` (`STABLE_BINDER`)
- **15-PGDH Pocket Residues**: `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`
- **Catalog Coverage**: ChEMBL `/similarity/{parent}/70.json` yielded 2 close analogs (`CHEMBL37309` 75.0%, `CHEMBL36854` 72.0%), supplemented to 5 from `/40–69.4%` (`CHEMBL4464270` 56.0% is PubChem vendor-stocked).

| Analog | PubChem CID | Tanimoto Sim | Isomeric/Canonical SMILES | Physchem (PubChem) | Source & Pocket Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (`CHEMBL37093`)** | `CID 14810882` | `100.0%` | `C1CN2CCC1C(C2)C3=NC(=NO3)C4=CC5=CC=CC=C5C=C4` | `MW 305.4`, `TPSA 42.2`, `XLogP 3.7` | Reference lead (`-10.346 kcal/mol`, `1.457 A`, `STABLE_BINDER`) |
| **`CHEMBL37309`** | `CID 14810876` | `75.0%` | `C1CN2CCC1C(C2)C3=NC(=NO3)C4=CC=CC=C4` | `MW 255.31`, `TPSA 42.2`, `XLogP 2.4` | ChEMBL/PubChem-Indexed; Contracts 2-naphthyl to phenyl (-50.1 Da, -1.3 XLogP); tests `ILE190_A`/`ILE194_A`/`LEU191_A` distal hydrophobic loss |
| **`CHEMBL36854`** | `CID 14810884` | `72.0%` | `C1CN2CCC1C(C2)C3=NC(=NO3)C4=CC5=CC=CC=C5N=C4` | `MW 306.4`, `TPSA 55.1`, `XLogP 2.7` | ChEMBL/PubChem-Indexed; Quinolin-3-yl isostere (-1.0 XLogP, +12.9 A^2 TPSA); probes bicyclic N-acceptor near `ALA140_A`/`MET143_A` |
| **`CHEMBL431892`** | `CID 14810892` | `69.4%` | `C1CN2CCC1C(C2)C3=NC(=NO3)C4=CC(=CC=C4)O` | `MW 271.31`, `TPSA 62.4`, `XLogP 2.1` | ChEMBL/PubChem-Indexed; 3-Hydroxyphenyl; tests polar HBD tolerance in `ILE190_A`/`MET143_A` pocket |
| **`CHEMBL37500`** | `CID 14810886` | `68.6%` | `COC1=CC=CC(=C1)C2=NOC(=N2)C3CN4CCC3CC4` | `MW 285.34`, `TPSA 51.4`, `XLogP 2.4` | ChEMBL/PubChem-Indexed; 3-Methoxyphenyl; caps 3-OH donor (selectivity alert: 5-HT3 IC50 = 12.6 nM vs parent 1479 nM) |
| **`CHEMBL4464270`** | `CID 62715191` | `56.0%` | `C1CNCCC1C2=NC(=NO2)C3=CC4=CC=CC=C4C=C3` | `MW 279.34`, `TPSA 51`, `XLogP 3.2` | PubChem Vendor-Indexed; Vendor-stocked piperidin-3-yl des-ethylene bridge (CAS 1492317-01-7); tests secondary NH vs rigid quinuclidine at `ASN95_A`/`GLN148_A` |
| **Neg-Ctrl (Des-aza bicyclo[2.2.2]octan-2-yl isostere)** | `Hypothetical` | `Designed` | `c1ccc2cc(-c3noc(C4CC5CCC4CC5)n3)ccc2c1` | `Structure-Activity Control` | Replaces the quinuclidine bridgehead tertiary nitrogen with a carbon (`CH`), eliminating protonation and polar/electrostatic engagement with `ASN95_A`, `GLN148_A`, and `NAD302_A` while preserving exact bicyclic cage sterics. |

### Structure-Activity Negative Control
Des-aza bicyclo[2.2.2]octan-2-yl isostere (`c1ccc2cc(-c3noc(C4CC5CCC4CC5)n3)ccc2c1`): Replaces the quinuclidine bridgehead tertiary nitrogen with a carbon (`CH`), eliminating protonation and polar/electrostatic engagement with `ASN95_A`, `GLN148_A`, and `NAD302_A` while preserving exact bicyclic cage sterics.

### Testable Potency-Cliff Hypothesis (`15-PGDH` Enzyme Panel)
Evaluate in the `15-PGDH` fluorometric NADH/PGE2 panel (`10 nM–50 uM`) paired with a 5-HT3R counter-screen (parent 5-HT3 IC50 = 1.48 uM; `CHEMBL37500` = 12.6 nM). **Predicted potency cliff**: >=15-fold IC50 loss on the des-aza bicyclo[2.2.2]octyl negative control (`ASN95_A`/`GLN148_A` amine cliff) and >=5-fold drop upon 2-naphthyl -> phenyl contraction (`CHEMBL37309`, 75.0%), while `CHEMBL4464270` tests cage-opening for 5-HT3 selectivity.
