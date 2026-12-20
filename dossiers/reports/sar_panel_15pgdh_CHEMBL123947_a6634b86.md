<!-- task_key=sar_panel:15pgdh_CHEMBL123947 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched-Analog SAR Panel — `15pgdh_CHEMBL123947`
- **Parent**: `CHEMBL123947` (`PubChem CID 11163843`) | Consensus `-9.781 kcal/mol` | MD RMSD `1.321 A` (`STABLE_BINDER`)
- **15-PGDH Pocket Residues**: `ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`
- **Catalog Coverage**: ChEMBL `/similarity/{parent}/70.json` yielded 1 close analog (`CHEMBL332314`, 70.4%); panel completed to 5 real ChEMBL/PubChem analogs via `/50.json` (`CHEMBL330372` is PubChem vendor-stocked).

| Analog | PubChem CID | Tanimoto Sim | Isomeric/Canonical SMILES | Physchem (PubChem) | Source & Pocket Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (`CHEMBL123947`)** | `CID 11163843` | `100.0%` | `CN1C(=CC(=N1)C2CCNCC2)C3=CC=C(C=C3)OCC4=CC=CC=C4` | `MW 347.5`, `TPSA 39.1`, `XLogP 3.5` | Reference lead (`-9.781 kcal/mol`, `1.321 A`, `STABLE_BINDER`) |
| **`CHEMBL332314`** | `CID 11473492` | `70.4%` | `CN1C(=CC(=N1)C2=CC=C(C=C2)OCC3=CC=CC=C3)C4CCNCC4` | `MW 347.5`, `TPSA 39.1`, `XLogP 3.5` | ChEMBL/PubChem-Indexed; 1,5-pyrazole regioisomer swapping piperidine and benzyloxyphenyl vectors across `ASN95_A`/`GLN148_A` vs `ILE190_A`/`PHE185_A` |
| **`CHEMBL123100`** | `CID 11361862` | `61.8%` | `C1CNCCC1C2=NN(C(=C2)C3=CC=C(C=C3)OC4=CC=CC=C4)CC5=CC=CC=C5` | `MW 409.5`, `TPSA 39.1`, `XLogP 5.2` | ChEMBL/PubChem-Indexed; Shifts benzyl from O-ether to pyrazole N1 and contracts ether to OPh; probes `LEU139_A`/`MET143_A` steric tolerance |
| **`CHEMBL330372`** | `CID 13795334` | `58.9%` | `C1CNCCC1C2=CC(=NN2)C3=CC=C(C=C3)OCC4=CC=CC=C4` | `MW 333.4`, `TPSA 49.9`, `XLogP 3.5` | PubChem Vendor-Indexed; Des-N1-Me NH-pyrazole adding H-bond donor (+10.8 A^2 TPSA) toward `GLN148_A`/`NAD302_A` |
| **`CHEMBL5988026`** | `CID 90368114` | `54.1%` | `C1CNCCC1C2=NC3=C(C=C2)NC(=N3)C4=CC=C(C=C4)OCC5=CC=CC=C5` | `MW 384.5`, `TPSA 62.8`, `XLogP 4` | ChEMBL/PubChem-Indexed; Benzimidazole core hop locking coplanarity near `PHE185_A`/`GLY184_A` |
| **`CHEMBL5954629`** | `CID 90359004` | `50.8%` | `CC1=CC(=CC2=C1N=C(N2)C3=CC=C(C=C3)OCC4=CC=CC=C4)C5CCNCC5` | `MW 397.5`, `TPSA 49.9`, `XLogP 5.1` | ChEMBL/PubChem-Indexed; 4-Methylbenzimidazole core widening hydrophobic contacts in `ILE190_A`/`ILE194_A`/`LEU191_A` cleft |
| **Neg-Ctrl (Des-aza cyclohexyl (`N1-Me-pyrazole-cyclohexyl`))** | `Hypothetical` | `Designed` | `Cn1nc(C2CCCCC2)cc1-c1ccc(OCc2ccccc2)cc1` | `Structure-Activity Control` | Replaces the protonatable piperidine `NH` with a neutral cyclohexyl ring (`C2CCCCC2`), abolishing the salt-bridge / H-bond donor interaction with `ASN95_A`, `GLN148_A`, and the `NAD302_A` polar rim while retaining identical steric volume. |

### Structure-Activity Negative Control
Des-aza cyclohexyl (`N1-Me-pyrazole-cyclohexyl`) (`Cn1nc(C2CCCCC2)cc1-c1ccc(OCc2ccccc2)cc1`): Replaces the protonatable piperidine `NH` with a neutral cyclohexyl ring (`C2CCCCC2`), abolishing the salt-bridge / H-bond donor interaction with `ASN95_A`, `GLN148_A`, and the `NAD302_A` polar rim while retaining identical steric volume.

### Testable Potency-Cliff Hypothesis (`15-PGDH` Enzyme Panel)
Profile parent `CHEMBL123947` alongside the 5 ChEMBL analogs and the des-aza cyclohexyl negative control in a 10-point `15-PGDH` fluorometric NADH (Ex 340 / Em 460 nm) PGE2 oxidation assay (`10 nM–50 uM`). **Predicted potency cliff**: >=10-fold IC50 loss upon piperidine `NH -> CH2` deletion (negative control) confirming basic amine anchoring at `ASN95_A`/`GLN148_A`, >=5-fold separation between `CHEMBL123947` and 1,5-regioisomer `CHEMBL332314` (70.4%), and retained/improved polar potency on `CHEMBL330372`.
