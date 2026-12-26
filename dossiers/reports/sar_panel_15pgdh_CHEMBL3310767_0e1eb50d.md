<!-- task_key=sar_panel:15pgdh_CHEMBL3310767 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel: `15pgdh_CHEMBL3310767` (15-PGDH)

## 1. Parent Anchor Summary
- **Candidate**: `CHEMBL3310767` | **PubChem CID**: `118706786` | **BindingDB**: `BDBM50047377` | **PubChem SID**: `502342849` (MolGenie)
- **Canonical SMILES**: `C1CC(C2=CC(=NN2C1)COC3=CC=CC=C3)NCC4=CC=NC=C4`
- **Physicochemical Profile**: MW `334.4`, XLogP `2.0`, HBD `1`, HBA `4`, TPSA `52.0 Å²`, Rotatable Bonds `6`
- **Docking / MD Evidence**: Consensus score `-10.024 kcal/mol` (`STABLE_BINDER`); pocket contacts: `SER138_A`, `LEU139_A`, `GLN148_A`, `GLY184_A`, `PHE185_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, `MET213_A`, `NAD302_A`.
- **Known Off-Target Activity**: mGluR5 (`CHEMBL2564`) PAM `EC50 = 2570.4–2573.0 nM` (`pChEMBL = 5.59`; `CHEMBL3351812`, `PMID 24961642`). No PubMed 15-PGDH literature or clinical trials reported.

---

## 2. Matched SAR Analog Panel (5 Close Analogs + 1 Negative Control)

All six matched analogs share the exact `2-(phenoxymethyl)-4,5,6,7-tetrahydropyrazolo[1,5-a]pyridin-4-amine` core (`CID 118706773` / `CHEMBL3310754`) from `CHEMBL3351812` (`PMID 24961642`), systematically perturbing the C4 `(pyridin-4-ylmethyl)amino` pharmacophore:

| Role | PubChem CID | ChEMBL / Catalog ID | Canonical SMILES | MW / XLogP | HBD / HBA / TPSA | Structural Perturbation vs. Parent |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | `118706786` | `CHEMBL3310767` / `BDBM50047377` | `C1CC(C2=CC(=NN2C1)COC3=CC=CC=C3)NCC4=CC=NC=C4` | `334.4` / `2.0` | `1` / `4` / `52.0` | Reference: `4-pyridylmethyl` NH |
| **Analog 1 (N-Walk)** | `118706785` | `CHEMBL3310766` / `BDBM50047375` | `C1CC(C2=CC(=NN2C1)COC3=CC=CC=C3)NCC4=CN=CC=C4` | `334.4` / `2.0` | `1` / `4` / `52.0` | `4-pyridyl` → `3-pyridyl` regioisomer (shifts HBA vector by 60°) |
| **Analog 2 (HBA-Null)** | `118706778` | `CHEMBL3310759` / `BDBM50047391` | `C1CC(C2=CC(=NN2C1)COC3=CC=CC=C3)NCC4=CC=CC=C4` | `333.4` / `3.1` | `1` / `3` / `39.1` | `4-pyridyl` → `phenyl` (CH-for-N swap; removes ring HBA) |
| **Analog 3 (3-F Probe)** | `118706781` | `CHEMBL3310762` / `BDBM50047400` | `C1CC(C2=CC(=NN2C1)COC3=CC=CC=C3)NCC4=CC(=CC=C4)F` | `351.4` / `3.2` | `1` / `4` / `39.1` | `4-pyridyl` → `3-fluorophenyl` (neutral, lipophilic meta-F) |
| **Analog 4 (4-F Probe)** | `118706782` | `CHEMBL3310763` / `BDBM50047397` | `C1CC(C2=CC(=NN2C1)COC3=CC=CC=C3)NCC4=CC=C(C=C4)F` | `351.4` / `3.2` | `1` / `4` / `39.1` | `4-pyridyl` → `4-fluorophenyl` (para dipole without basic N) |
| **Analog 5 (4-OMe HBA)** | `118706784` | `CHEMBL3310765` / `BDBM50047398` | `COC1=CC=C(C=C1)CNC2CCCN3C2=CC(=N3)COC4=CC=CC=C4` | `363.5` / `3.1` | `1` / `4` / `48.3` | `4-pyridyl` → `4-methoxyphenyl` (restores neutral para-HBA + steric extension) |
| **Negative Control** | `118706780` | `CHEMBL3310761` / `BDBM50047389` | `CN(CC1=CC=CC=C1)C2CCCN3C2=CC(=N3)COC4=CC=CC=C4` | `347.5` / `3.6` | `0` / `3` / `30.3` | `N-methylation` of C4 amine (`HBD: 1→0`) + `4-pyridyl` → `phenyl` |

### Procurement & Commercial Availability Notes
- **Catalog / Literature Sourcing**: PubChem `Chemical Vendors` and public CAS registries returned empty (`V=False`, `CAS=[]`) for `CID 118706778–118706786` (indexed via ChEMBL, BindingDB, and MolGenie `SID 502342849`/`502354339`/`502386873`/`502385815`).
- **Make-on-Demand / Off-the-Shelf Options**: The core amine building block `4,5,6,7-tetrahydropyrazolo[1,5-a]pyridin-4-amine` (`CAS 1547114-20-4`) is commercially stocked (LookChem/ChemicalBook suppliers), enabling 1-step reductive amination access to all matched analogs. For immediate off-the-shelf PubChem-verified catalog comparators (`Chemical Vendors: PubChem`) sharing the `4-amino-4,5,6,7-tetrahydropyrazolo[1,5-a]pyridine` core, `CID 154856737` (`Z3672079642`, MW `383.2`, XLogP `2.9`) and `CID 136558498` (`AKOS034037441` / `Z2803846222`, MW `325.4`, XLogP `0.4`) are directly purchasable.

---

## 3. Testable SAR & Potency-Cliff Hypothesis

1. **Dual Polar-Anchor Requirement (`SER138_A` / `GLN148_A` / `NAD302_A`)**:
   - In 15-PGDH, `SER138_A` (catalytic triad), `GLN148_A`, and the `NAD302_A` cofactor sit adjacent to the hydrophobic channel (`PHE185_A`, `LEU139_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, `MET213_A`) that accommodates the `2-(phenoxymethyl)` and bicyclic core.
   - **Hypothesis A (C4 NH Donor Cliff)**: The C4 secondary amine NH (`HBD = 1`) acts as a directional H-bond donor to `SER138_A` or the `NAD302_A` amide/ribose oxygen. **Prediction**: `CID 118706780` (`N-Me`, `HBD = 0`) will exhibit a sharp **>10–30× potency cliff** (loss of biochemical 15-PGDH IC50 and loss of thermal stabilization) due to ablation of the NH donor and steric clash of the N-methyl group against `GLY184_A`/`SER138_A`.
   - **Hypothesis B (Pyridine Nitrogen Vector & Selectivity)**: The 4-pyridyl nitrogen of `CHEMBL3310767` (`CID 118706786`) accepts an H-bond from `GLN148_A` or a conserved water near `NAD302_A`.
     - If **4-pyridyl N** is strictly required, `CID 118706778` (phenyl) and `CID 118706782` (4-F) will lose potency relative to parent, `CID 118706785` (3-pyridyl) will show reduced/intermediate potency due to geometric mismatch, and `CID 118706784` (4-OMe) will either partially rescue via its oxygen HBA or clash if the subpocket is tight.
     - Conversely, if the `4-pyridyl` ring primarily engages `PHE185_A`/`ILE190_A` via π-stacking/hydrophobic packing, `CID 118706781` (3-F) and `CID 118706782` (4-F) (XLogP `3.2` vs `2.0`) will **match or surpass** parent 15-PGDH potency while shifting away from mGluR5 (`EC50 ~280–320 nM` caution for fluorobenzyls vs `2570 nM` for parent, making `118706785` and `118706786` key selectivity benchmarks).