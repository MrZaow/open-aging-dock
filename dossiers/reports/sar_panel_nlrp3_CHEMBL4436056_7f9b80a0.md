<!-- task_key=sar_panel:nlrp3_CHEMBL4436056 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel: `nlrp3_CHEMBL4436056` (`CHEMBL4436056`)

## 1. Parent Anchor & Pocket Context
- **Candidate**: `CHEMBL4436056` (PubChem **CID `155511578`**; `CC(NC(=O)c1ccccc1)c1nn(-c2ccc(C(N)=O)cc2)c2c1C(=O)CC(C)(C)C2`)
- **Physicochemical Profile**: MW `430.5`, XLogP `2.9`, HBD `2`, HBA `4`, TPSA `107 Å²`, Rotatable Bonds `5`
- **Target & Computational Prior**: NLRP3 (`NACHT, LRR and PYD domains-containing protein 3`), consensus docking score **`-9.639 kcal/mol`**, MD verdict **`STABLE_BINDER`**
- **Binding-Site Residues**: `ALA227_A`, `ALA228_A`, `ARG578_A`, `ASP662_A`, `GLN624_A`, `GLU629_A`, `ILE411_A`, `LEU628_A`, `PHE575_A`, `PRO352_A`
- **Prior Evidence & Availability Gap**: In ChEMBL (`CHEMBL4316641`), `CHEMBL4436056` has only anti-HIV MT4 screening records (`EC50 = 2,770 nM`, `pChEMBL = 5.56`; `CC50 = 118,700 nM`), with `0` PubMed hits and `0` clinical trials. Neither `CHEMBL4436056` (`CID 155511578`) nor its matched para-nitrile sibling (`CHEMBL4515537` / `CID 155539889`) lists CAS numbers or commercial chemical vendors in PubChem. However, its exact `6,6-dimethyl-4-oxo-4,5,6,7-tetrahydro-1H-indazol-1-yl` + `para-benzamide` core is shared by commercially stocked analogs below, enabling immediate wet-lab SAR deconvolution.

---

## 2. Matched Commercially Purchasable SAR Panel (5 Close Analogs + 1 Negative Control)

| Role | PubChem CID | CAS / ChEMBL ID | Name / Code | Verified SMILES | MW / XLogP / HBD / HBA | Verified Vendors (PubChem) | Structural Perturbation vs. Parent |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | `155511578` | `—` / `CHEMBL4436056` | `CHEMBL4436056` | `CC(NC(=O)c1ccccc1)c1nn(-c2ccc(C(N)=O)cc2)c2c1C(=O)CC(C)(C)C2` | `430.5` / `2.9` / `2` / `4` | Literature only (`ChEMBL`, `MolGenie`) | Reference `N1-(4-carbamoylphenyl)-C3-(1-benzamidoethyl)-6,6-Me2-4-oxo-TH-indazole` |
| **Analog 1** | `24820800` | `908112-37-8` / `CHEMBL564211` | AT-533 (`HS-10`) | `CC1=NN(C2=C1C(=O)CC(C2)(C)C)C3=CC(=C(C=C3)C(=O)N)NC4CCC(CC4)O` | `410.5` / `3.3` / `3` / `5` | MedChemExpress MCE, TargetMol, DC Chemicals, BLD Pharm, MolPort | Truncates C3 `1-(benzamido)ethyl` → `C3-CH3`; adds ortho-`(4-hydroxycyclohexyl)amino` on benzamide |
| **Analog 2** | `24772860` | `908112-43-6` / `CHEMBL560895` | SNX-2112 (`PF-04928473`) | `CC1(CC2=C(C(=O)C1)C(=NN2C3=CC(=C(C=C3)C(=O)N)NC4CCC(CC4)O)C(F)(F)F)C` | `464.5` / `3.8` / `3` / `8` | MedChemExpress MCE, AK Scientific, ApexBio, BioChemPartner, MolPort | Matched pair to `CID 24820800`: `C3-CH3` → `C3-CF3` (electronic & steric C3 probe) |
| **Analog 3** | `46364434` | `—` / `—` | `AKOS001585134` | `CC1=NN(C2=C1C(=O)CC(C2)(C)C)C3=CC=C(C=C3)C(=O)NCC4=CC=C(C=C4)F` | `405.5` / `4.1` / `1` / `4` | ChemDiv, MolPort, ZINC | Keeps `3,6,6-Me3-4-oxo-TH-indazole` + `para-benzamide`; caps `-CONH2` as `N-(4-fluorobenzyl)amide` |
| **Analog 4** | `20887880` | `—` / `—` | `AKOS001508065` | `CC1=NN(C2=C1C(=O)CCC2)C3=CC=C(C=C3)C(=O)NCC4=CC=C(C=C4)F` | `377.4` / `3.3` / `1` / `4` | ChemDiv, MolPort, ZINC | Matched pair to `CID 46364434`: removes C6 `gem-dimethyl` (`6,6-Me2` → `6-H2`) |
| **Analog 5** | `44195571` | `908115-27-5` / `CHEMBL553939` | SNX-5422 (`PF-04929113`) | `CC1(CC2=C(C(=O)C1)C(=NN2C3=CC(=C(C=C3)C(=O)N)NC4CCC(CC4)OC(=O)CN)C(F)(F)F)C` | `521.5` / `3.5` / `3` / `10` | MedChemExpress MCE, AK Scientific, ApexBio, BioChemPartner, Active Biopharma | Matched pair to `CID 24772860`: appends glycine ester (`-OC(=O)CH2NH2`) onto cyclohexanol `OH` |
| **Neg. Control** | `715222` | `425420-09-3` / `CHEMBL3325713` | `ZINC111558` | `CC1=NN(C2=C1C(=O)CC(C2)(C)C)C3=C(C=C(C=C3)Cl)Cl` | `323.2` / `4.5` / `0` / `2` | ChemBridge, Vitas-M Laboratory, MolPort, ZINC, Enamine | Replaces `para-CONH2` with `2,4-dichlorophenyl` (`HBD 2→0`; ablates polar warhead + ortho-Cl twist clash) |

---

## 3. Testable SAR & Potency-Cliff Hypothesis

1. **Primary Polar Anchoring Cliff (`para-CONH2` vs. `2,4-Cl2` Negative Control `CID 715222` & `N`-Benzyl Cap `CID 46364434`)**:
   - *Hypothesis*: The `para`-primary benzamide (`-C(=O)NH2`) of `CHEMBL4436056` and the `4-oxo` indazolone carbonyl form a bipartite polar anchor spanning the acidic/amide subpocket (`GLN624_A`, `GLU629_A`, `ASP662_A`) and `ARG578_A` / `ALA227_A`–`ALA228_A`.
   - *Predicted Outcome*: Deleting the benzamide H-bond donor/acceptor array in **`CID 715222`** (`HBD = 0`, plus `2-Cl` forcing an orthogonal N1-aryl dihedral twist) will cause a **≥10–50× potency cliff** (loss of NLRP3 binding/ATPase or IL-1β inhibition), confirming that the tetrahydroindazolone core alone is insufficient without the `para-CONH2` warhead. Similarly, capping `-NH2` as a secondary `N-(4-fluorobenzyl)amide` (**`CID 46364434`**, `HBD = 1`) tests whether **both** terminal amide NH donors are required (`CID 46364434` loses activity if dual H-bonding to `ASP662_A`/`GLU629_A` is mandatory, or retains activity if a single NH donor + distal fluorophenyl π-stacking to `PHE575_A` compensates).

2. **Hydrophobic `gem-Dimethyl` Clamp (`CID 46364434` vs. `CID 20887880`)**:
   - *Hypothesis*: The `6,6-dimethyl` moiety on the cyclohexanone ring packs tightly into the hydrophobic shelf lined by `ILE411_A`, `LEU628_A`, `PHE575_A`, and `PRO352_A`, stabilizing the `STABLE_BINDER` pose.
   - *Predicted Outcome*: Removing the C6 `gem-dimethyl` in matched pair **`CID 20887880`** (`MW 405.5 → 377.4`, `XLogP 4.1 → 3.3`) will measurably weaken affinity (`~3–10×` drop) relative to `CID 46364434` via loss of van der Waals contact area and increased ring-pucker entropy.

3. **C3 Vector & Electronic Tuning + Hsp90 Pathway Specificity Control (`CID 24820800` vs. `CID 24772860` vs. `CID 44195571`)**:
   - *Hypothesis*: Comparing **`CID 24820800`** (`C3-CH3`) against **`CID 24772860`** (`C3-CF3`) tests whether an electron-withdrawing `CF3` group modulates pyrazole `N2`/carbonyl H-bond acceptor strength or fills the subpocket vacated by the parent's `1-(benzamido)ethyl` arm, while **`CID 44195571`** (`-OC(=O)CH2NH2` tail) probes solvent exposure vs. an electrostatic interaction near `ASP662_A`/`GLU629_A`.
   - *Orthogonal Specificity Check*: Because `CID 24820800` (AT-533), `CID 24772860` (SNX-2112), and `CID 44195571` (SNX-5422) carry the canonical 2-aminobenzamide Hsp90 hinge motif (whereas **`CID 46364434`** does not), running `CID 46364434` alongside `CID 24820800`/`24772860` in an NLRP3 direct-binding (SPR/DSF) or cell-free NACHT ATPase assay cleanly separates direct NLRP3 target engagement from indirect Hsp90-mediated inflammasome suppression.