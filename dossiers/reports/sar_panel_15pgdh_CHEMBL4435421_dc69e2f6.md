<!-- task_key=sar_panel:15pgdh_CHEMBL4435421 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## Tier 8 SAR Panel — `15pgdh_CHEMBL4435421`

**Target:** 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH`, reference structures PDB `2GDZ`, `9PFL`)  
**Parent Hit:** `CHEMBL4435421` / PubChem CID `4440850` (`N-[3-(trifluoromethyl)phenyl]-1,3-benzoxazol-2-amine`)  
**In Silico Profile:** Consensus docking = `-9.95 kcal/mol` (`STABLE_BINDER`); pocket contact residues: `ALA140_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU191_A`, `MET143_A`, `MET213_A`, `NAD302_A`, `PHE185_A`.  
**Pre-Fetched Literature / ChEMBL Baseline:** 1 ChEMBL IC50 record (`120,240.0 nM` on unchecked target `CHEMBL612545`), 0 PubMed novelty/PK hits, 0 clinical trials.

---

### 1. Matched SAR Analog & Negative-Control Panel

All structures, physicochemical properties, PubChem CIDs, CAS numbers (where indexed), and catalog/depositor sources below were verified directly via PubChem PUG REST/PUG View.

| Role | Compound / Modification | PubChem CID (CAS) | Connectivity SMILES | MW / XLogP / TPSA (Å²) / HBD | Commercial / Depositor Evidence (PubChem) | Structural Probe |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | `3-CF3` (Reference hit `CHEMBL4435421`) | `4440850` *(no CAS indexed)* | `C1=CC=C2C(=C1)N=C(O2)NC3=CC=CC(=C3)C(F)(F)F` | 278.23 / 4.3 / 38.1 / 1 | 21 sources (incl. `Enamine`) | Baseline `meta-CF3` hydrophobic + `NH` H-bond donor |
| **Analog 1** | `4-CF3` regioisomer (`meta -> para`) | `12898690` *(no CAS indexed)* | `C1=CC=C2C(=C1)N=C(O2)NC3=CC=C(C=C3)C(F)(F)F` | 278.23 / 4.3 / 38.1 / 1 | 15 sources (incl. `Ambinter`) | Tests vector geometry into `ILE190_A`/`LEU191_A`/`ILE194_A` subpocket |
| **Analog 2** | `3-Cl` bioisostere (`CF3 -> Cl`) | `23455838` *(no CAS indexed)* | `C1=CC=C2C(=C1)N=C(O2)NC3=CC(=CC=C3)Cl` | 244.67 / 4.0 / 38.1 / 1 | 18 sources (incl. `Enamine`, `Ambinter`) | Smaller EWG at `meta`; probes steric fill vs dipolarity near `MET143_A`/`MET213_A` |
| **Analog 3** | `3-Me` lipophilic probe (`CF3 -> CH3`) | `1222560` *(no CAS indexed)* | `CC1=CC(=CC=C1)NC2=NC3=CC=CC=C3O2` | 224.26 / 3.7 / 38.1 / 1 | 16 sources (incl. `Specs`) | Electron-donating methyl of similar `meta` footprint; decouples electronics from sterics |
| **Analog 4** | Unsubstituted `Ph` (`CF3 -> H`) | `243391` (`6631-42-1`) | `C1=CC=C(C=C1)NC2=NC3=CC=CC=C3O2` | 210.23 / 3.4 / 38.1 / 1 | 53 sources (incl. `Ambinter`, `BLD Pharm`, `Alfa Chemistry`, `Molport`) | Minimal core baseline; quantifies ΔΔG contribution of the `3-CF3` group |
| **Analog 5** | `3,5-bis(CF3)` disubstituted | `12898691` *(no CAS indexed)* | `C1=CC=C2C(=C1)N=C(O2)NC3=CC(=CC(=C3)C(F)(F)F)C(F)(F)F` | 346.23 / 5.1 / 38.1 / 1 | 12 PubChem depositor sources | Symmetric second `meta-CF3` to test dual hydrophobic occupancy vs steric wall clash |
| **Neg. Control** | `N-Me` (`3-CF3` NH-methylated) | `23455845` *(no CAS indexed)* | `CN(C1=CC=CC(=C1)C(F)(F)F)C2=NC3=CC=CC=C3O2` | 292.26 / 4.5 / 29.3 / 0 | 7 PubChem depositor sources | **Blocks key polar NH donor (`HBD 1->0`)** & forces non-planar biaryl twist |

*(Optional orthogonal conformational control: `2-CF3` regioisomer `N-[2-(trifluoromethyl)phenyl]-1,3-benzoxazol-2-amine`, PubChem CID `23455830`, MW 278.23, XLogP 4.5, HBD 1, 5 PubChem sources — retains the NH donor while introducing an ortho steric twist around the `C2-NH` bond.)*

---

### 2. Testable SAR & Potency-Cliff Hypothesis

1. **Primary Polar Anchor & Activity Cliff (`CID 4440850` vs. Negative Control `CID 23455845`):**
   - In 15-PGDH active-site structures (`2GDZ`, `9PFL`), `GLN148_A` acts as a critical hydrogen-bonding partner near the `NAD302_A` nicotinamide cofactor, while `GLY184_A` and `PHE185_A` form the flexible lid-hinge wall that locks closed upon inhibitor engagement.
   - **Hypothesis (Polar-Contact Cliff):** The parent scaffold presents a coplanar `2-aminobenzoxazole` donor/acceptor motif (`NH` + oxazole `N3`, TPSA `38.1 Å²`). Methylating the linker nitrogen (`CID 23455845`, `HBD = 0`, TPSA `29.3 Å²`) simultaneously **abolishes the NH H-bond to `GLN148_A` (or `NAD302_A` ribose/amide)** and introduces an `N-Me` steric clash that twists the aniline ring out of the benzoxazole plane. We predict a **≥10–30× potency cliff** (loss of biochemical 15-PGDH IC50 inhibition and loss of thermal shift/SPR binding) for `CID 23455845` relative to `CID 4440850`, confirming that binding is driven by a specific polar/planar pharmacophore rather than nonspecific hydrophobicity (`XLogP 4.5` vs `4.3`).

2. **Hydrophobic Subpocket Vector & Electronics (`CID 4440850` vs. `12898690`, `23455838`, `1222560`, `243391`, `12898691`):**
   - The `meta-CF3` phenyl ring projects into the hydrophobic channel lined by `ALA140_A`, `MET143_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, `MET213_A`, and `PHE185_A`.
   - **Hypothesis (Vector & Electronic Trade-off):**
     - **Desolvation / Subpocket Fill (`243391` vs. `4440850`):** Removing `3-CF3` (`CID 243391`) should drop potency measurably if `3-CF3` packs tightly against `ILE190_A`/`LEU191_A`/`MET213_A`.
     - **Inductive Acidification vs. Steric Volume (`23455838` & `1222560` vs. `4440850`):** Strong electron-withdrawing `meta` substituents (`3-CF3`, `3-Cl`) acidify the exocyclic `NH` (strengthening H-bond donation to `GLN148_A`) compared to `3-Me` (`CID 1222560`). If `3-Cl` (`CID 23455838`) retains or improves potency while `3-Me` drops, NH donor acidity dominates; if `3-Me` matches `3-Cl`, hydrophobic volume dominates.
     - **Regioisomerism & Lid Clash (`12898690` & `12898691`):** Shifting to `4-CF3` (`CID 12898690`) tests axial depth tolerance along `PHE185_A`/`ILE194_A`, while `3,5-bis(CF3)` (`CID 12898691`) tests whether the second `meta` pocket accommodates bulk or triggers a lid-hinge steric clash (potency cliff or solubility-limited plateau at `XLogP 5.1`).

---

### 3. Recommended Assay Gate
Run a single-concentration (`10 µM` and `1 µM`, n=2, `NAD+` + `PGE2` coupled fluorescence/absorbance 15-PGDH enzymatic assay, with `DMSO` vehicle and `CID 23455845` negative control) followed by 8-point IC50 curves for active hits showing `>50%` inhibition at `10 µM` and clean dose-response without aggregation (`0.01%` Tween-20 / detergent-sensitivity check).