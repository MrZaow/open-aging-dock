<!-- task_key=sar_panel:ephx2_CHEMBL2364638 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel: Ubrogepant (`CHEMBL2364638`) on EPHX2 (Soluble Epoxide Hydrolase)

## 1. Candidate & Pocket Context
- **Parent Candidate:** Ubrogepant (`CHEMBL2364638` | PubChem CID `68748835` | CAS `1374248-77-7` | Phase: Launched)
- **Target:** Human soluble epoxide hydrolase (`ephx2` / sEH; C-terminal hydrolase catalytic pocket)
- **Prior Docking / MD Evidence:** Consensus score `-11.364 kcal/mol`, MD verdict `STABLE_BINDER`
- **Known Bioactivity Context:** Potent CGRP receptor antagonist (`Ki = 0.067 nM`, `pChEMBL = 10.17` at `CHEMBL2107838` / `CHEMBL3798`); no prior EPHX2 enzymatic assay records in ChEMBL.
- **Binding Pocket Architecture:**
  - **Polar / Catalytic Triad Wall:** `ASP335_A` (catalytic nucleophile), `ASP496_A` (charge-relay triad), `GLN384_A` (active-site channel H-bond partner).
  - **Hydrophobic / Aromatic Tunnel:** `PHE267_A`, `PHE381_A`, `LEU408_A`, `LEU428_A`, `LEU499_A`, `MET339_A`, `MET419_A`.

---

## 2. Matched SAR Panel (5 Close Analogs + 1 Matched Negative Control)

| Compound | Role | PubChem CID | CAS / Catalog Ref | ChEMBL ID | MW / XLogP | HBD / HBA / TPSA | Structural Delta vs. Ubrogepant | Commercial Suppliers | Pocket SAR Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Ubrogepant** | **Parent** | `68748835` | `1374248-77-7` | `CHEMBL2364638` | 549.5 / 3.1 | 2 / 8 / 104 Å² | Reference `(3S,5S,6R)`-piperidinone + `(3S)`-spiro-azaoxindole | MedChemExpress, Selleckchem, Cayman | Baseline dual polar (`ASP335_A`/`ASP496_A`/`GLN384_A`) + hydrophobic (`PHE267_A`/`PHE381_A`/`LEU408_A`/`LEU428_A`/`LEU499_A`) anchor. |
| **Atogepant** | Close Analog 1 | `72163100` | `1374248-81-3` | `CHEMBL3991065` | 603.5 / 3.4 | 2 / 11 / 104 Å² | 5-phenyl → **2,3,6-trifluorophenyl** (`+3 F`) | MedChemExpress, Selleckchem, Cayman | Probes aromatic electronics & ortho/meta-F steric tolerance against `PHE267_A`, `PHE381_A`, `LEU408_A`, `LEU428_A`, `LEU499_A`. |
| **MK-3207** | Close Analog 2 | `25019940` | `957118-49-9` | `CHEMBL1910936` | 557.6 / 2.8 | 3 / 7 / 103 Å² | Cyclopentapyridine → **indane** (`-1` pyridine N); reversed **acetamide** + **diazaspiro[4.5]decanone** + **3,5-difluorophenyl** | MedChemExpress, Cayman Chemical | Tests whether pyridine N acceptor engages `GLN384_A` and whether rigid spiro-lactam lacking `N-CH2CF3` packs into `MET339_A`/`MET419_A`. |
| **Telcagepant** | Close Analog 3 | `11319053` | `781649-09-0` | `CHEMBL236593` | 566.5 / 3.0 | 2 / 9 / 97.9 Å² | Spiro-azaoxindole → **imidazopyridinone-piperidine urea**; 5-phenyl-piperidinone → **2,3-difluorophenyl caprolactam** | MedChemExpress, Selleckchem, Cayman, BOC Sciences | Preserves `N-CH2CF3` + central NH; tests whether urea NH–C(=O)–N mimics carboxamide anchoring at `ASP335_A`/`ASP496_A` with 6→7 lactam expansion. |
| **Rimegepant** | Close Analog 4 | `51049968` | `1289023-67-1` | `CHEMBL2178422` | 534.6 / 2.3 | 2 / 8 / 114 Å² | Imidazopyridinone-piperidine **carbamate** + **cycloheptapyridine-NH2** (`des-trifluoroethyl`) | MedChemExpress, Selleckchem, Cayman | Probes removal of `N-CH2CF3` lipophilic cap, amide→carbamate donor loss, and basic `-NH2` penalty in the `PHE267_A`/`LEU499_A` pocket. |
| **Zavegepant** | Close Analog 5 | `53472683` | `1337918-83-8` | `CHEMBL2397415` | 638.8 / 3.1 | 3 / 6 / 117 Å² | Flat **oxindole-piperidine urea** + **7-methylindazole** + basic **N-methylpiperidinyl-piperazine** | MedChemExpress, Selleckchem, Cayman | Probes tunnel steric ceiling and desolvation penalty of introducing a cationic tertiary amine near `MET339_A`/`MET419_A`/`LEU408_A`. |
| **Ubrogepant Impurity 12** | **Negative Control** | `91664310` | `RACS-U008013` / `TPC36455` (UNII `HZ3UXS7CZK`) | — | 549.5 / 3.1 | 2 / 8 / 104 Å² | **C3-epimer `(3R,5S,6R)`** of piperidinone ring (single stereocenter inversion vs. `(3S,5S,6R)`) | RAC Reference Standards, Simson Pharma, The Pure Chem | Exact MW/XLogP/TPSA match; C3 inversion flips the amide exit vector relative to the phenyl/trifluoroethyl cap, breaking `ASP335_A`/`GLN384_A` H-bonding or clashing with `PHE381_A`/`MET339_A`. |

---

## 3. Testable SAR Hypothesis & Predicted Potency Cliffs

1. **Primary Hypothesis (Dual Polar-Anchor + L-Tunnel Vector Complementarity):**
   Ubrogepant stabilizes EPHX2 (`-11.364 kcal/mol`) by acting as a non-covalent transition-state/urea-like surrogate spanning the L-shaped sEH hydrolase channel:
   - The central carboxamide (`-NH-C(=O)-`) and spiro-azaoxindole NH/pyridine motif form a bidentate hydrogen-bond network with the catalytic triad (`ASP335_A`, `ASP496_A`) and channel bottleneck (`GLN384_A`).
   - The `(5S,6R)`-5-phenyl-6-methyl-1-(2,2,2-trifluoroethyl)piperidin-2-one headgroup fills the adjacent hydrophobic subpocket (`PHE267_A`, `PHE381_A`, `LEU408_A`, `LEU428_A`, `LEU499_A`, `MET339_A`, `MET419_A`).

2. **Predicted SAR Rank Order & Potency Cliffs (Testable via Recombinant Human sEH / EPHX2 PHOME Fluorogenic Assay):**
   - **Cliff 1 — Stereochemical Vector Cliff (`Ubrogepant` vs. `Ubrogepant Impurity 12` [Negative Control]):** Inverting the piperidinone C3 stereocenter from `(3S)` to `(3R)` (`CID 91664310`) preserves identical physicochemical properties (`MW 549.5`, `XLogP 3.1`, `TPSA 104 Å²`) but rotates the central amide–piperidinone dihedral vector. In the rigid sEH tunnel, simultaneous engagement of `ASP335_A`/`GLN384_A` and accommodation of the 5-phenyl/`N-CH2CF3` groups becomes impossible, predicting a **≥30–100× potency cliff** (loss of sEH IC₅₀ activity).
   - **Cliff 2 — Electrostatic / Desolvation & Steric Cliff (`Ubrogepant` / `Atogepant` vs. `Rimegepant` & `Zavegepant`):** `Atogepant` (`CID 72163100`) is predicted to retain or modestly improve affinity (`ΔΔG ~ 0 to -0.8 kcal/mol`) via enhanced quadrupole/hydrophobic complementarity of 2,3,6-trifluorophenyl with `PHE267_A`/`PHE381_A`. Conversely, `Rimegepant` (`CID 51049968`, carbamate donor loss + primary amine + loss of `N-CH2CF3`) and `Zavegepant` (`CID 53472683`, bulky cationic N-methylpiperidinyl-piperazine) are predicted to show **>10–50× potency drop** due to desolvation/electrostatic mismatch inside the lipophilic `LEU408_A`/`LEU428_A`/`MET339_A`/`MET419_A` subpocket.
   - **Cliff 3 — Polar Anchor & H-Bond Network Diagnostics (`MK-3207` & `Telcagepant`):** `MK-3207` (`CID 25019940`) isolates the contribution of the cyclopentapyridine N (`GLN384_A` contact) and reversed acetamide geometry, whereas `Telcagepant` (`CID 11319053`) tests whether an imidazopyridinone-urea reproduces canonical sEH urea-type binding to `ASP335_A`/`ASP496_A`.
   - **Falsification Criterion:** If `Ubrogepant Impurity 12` exhibits IC₅₀ within 3-fold of `Ubrogepant`, or if `Zavegepant` matches `Ubrogepant` potency, then binding is non-stereospecific/surface-driven rather than canonical deep-tunnel `ASP335_A` engagement.

---

## 4. Verified Isomeric SMILES Reference
- **Ubrogepant (`CID 68748835`):** `C[C@@H]1[C@H](c2ccccc2)C[C@H](NC(=O)c2cnc3c(c2)C[C@@]2(C3)C(=O)Nc3ncccc32)C(=O)N1CC(F)(F)F`
- **Atogepant (`CID 72163100`):** `C[C@@H]1[C@@H](C[C@@H](C(=O)N1CC(F)(F)F)NC(=O)C2=CC3=C(C[C@@]4(C3)C5=C(NC4=O)N=CC=C5)N=C2)C6=C(C=CC(=C6F)F)F`
- **MK-3207 (`CID 25019940`):** `C1CCC2(C1)C(=O)N([C@@H](CN2)C3=CC(=CC(=C3)F)F)CC(=O)NC4=CC5=C(C[C@@]6(C5)C7=C(NC6=O)N=CC=C7)C=C4`
- **Telcagepant (`CID 11319053`):** `C1C[C@H](C(=O)N(C[C@@H]1C2=C(C(=CC=C2)F)F)CC(F)(F)F)NC(=O)N3CCC(CC3)N4C5=C(NC4=O)N=CC=C5`
- **Rimegepant (`CID 51049968`):** `C1C[C@H](C2=C(C=CC=N2)[C@H]([C@@H]1C3=C(C(=CC=C3)F)F)N)OC(=O)N4CCC(CC4)N5C6=C(NC5=O)N=CC=C6`
- **Zavegepant (`CID 53472683`):** `CC1=CC(=CC2=C1NN=C2)C[C@H](C(=O)N3CCN(CC3)C4CCN(CC4)C)NC(=O)N5CCC(CC5)C6=CC7=CC=CC=C7NC6=O`
- **Ubrogepant Impurity 12 (`CID 91664310`):** `C[C@@H]1[C@@H](C[C@H](C(=O)N1CC(F)(F)F)NC(=O)C2=CC3=C(C[C@@]4(C3)C5=C(NC4=O)N=CC=C5)N=C2)C6=CC=CC=C6`