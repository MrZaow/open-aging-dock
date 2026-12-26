<!-- task_key=sar_panel:ephx2_CHEMBL6068043 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel: Balinatunfib (`CHEMBL6068043`) on sEH (`EPHX2`)

## 1. Candidate & Target Context
- **Candidate:** Balinatunfib (`SAR-441566`; PubChem `CID 132042903`; `CAS 2248726-53-4`; `MW 502.5`, `XLogP 2.7`, `TPSA 99.2 Å²`, `HBD 1 / HBA 8`, `RotB 4`), an oral Phase 2 allosteric TNF-α trimer stabilizer (FIH SAD/MAD `PMID 40159671`, Phase 1 psoriasis `PMID 41671079`; `NCT07272629` COMPLETED, `NCT07222189` TERMINATED).
- **Target & Binding Profile:** Human soluble epoxide hydrolase (`EPHX2`), `0` prior ChEMBL nM activity records (novel off-target/repurposing hypothesis). Consensus docking score **`-11.402 kcal/mol`** (`STABLE_BINDER`) engaging catalytic triad/oxyanion-adjacent polar residues (**`ASP335_A`**, **`ASP496_A`**, **`GLN384_A`**) and the L-shaped hydrophobic/aromatic tunnel (**`TRP336_A`**, **`PHE497_A`**, **`TRP525_A`**, **`LEU408_A`**, **`LEU417_A`**, **`MET419_A`**, **`LEU499_A`**).
- **Pharmacophore Decomposition:** Balinatunfib couples (1) a rigid, bridged `(1R,11R)`-difluoromethoxy `N`-methyl lactam–benzimidazole pentacyclic core with (2) a `2-(1-aminocyclobutyl)pyrimidin-5-yl` polar/basic tail capable of H-bonding or electrostatic interaction near `ASP335_A`/`ASP496_A`/`GLN384_A` while filling the `TRP336_A`–`TRP525_A` tunnel.

---

## 2. Matched SAR Panel (Commercially Purchasable Analogs + Negative Control)

All compounds, SMILES, physicochemical properties, CAS numbers, and commercial vendor listings were verified directly via PubChem PUG-REST.

| Role | Compound / Name | PubChem CID | CAS | Formula / MW | XLogP / TPSA | HBD / HBA / RotB | Structural Delta vs. Balinatunfib | Verified Commercial Vendors | Canonical / Isomeric SMILES |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | **Balinatunfib** (`SAR-441566`) | `132042903` | `2248726-53-4` | `C27H24F2N6O2` / `502.5` | `2.7` / `99.2` | `1 / 8 / 4` | Reference stable binder (`-11.402 kcal/mol`) | MedChemExpress, TargetMol, AstaTech, Amadis, Excenen | `CN1[C@@H]2C[C@H](C3=C(C1=O)C=CC=C3OC(F)F)N4C2=NC5=C4C=C(C=C5)C6=CN=C(N=C6)C7(CCC7)N` |
| **Analog 1** | **N-Me 11-Cl Pentacyclic Core** (`SY381852`) | `171372680` | `2248726-75-0` | `C19H14ClF2N3O2` / `389.8` | `3.9` / `47.4` | `0 / 5 / 2` | Replaces `2-(1-aminocyclobutyl)pyrimidin-5-yl` tail with `11-Cl`; removes all HBD | Accela ChemBio, eNovation Chemicals | `CN1C2CC(C3=C(C1=O)C=CC=C3OC(F)F)N4C2=NC5=C4C=C(C=C5)Cl` |
| **Analog 2** | **Des-N-Me Lactam NH Cl-Core** | `132016232` | `1899901-85-9` | `C18H12ClF2N3O2` / `375.8` | `3.7` / `56.2` | `1 / 5 / 2` | Matched `N-H` lactam pair to `171372680`; restores 1 HBD on the core | Angene, AChemBlock, AA BLOCKS, A2B Chem, 10X CHEM | `C1[C@@H]2C3=NC4=C(N3[C@H]1C5=C(C=CC=C5OC(F)F)C(=O)N2)C=C(C=C4)Cl` |
| **Analog 3** | **UCB-9260** (`CHEMBL4743779`) | `72700327` | `1515888-53-5` | `C26H25N5O` / `423.5` | `3.5` / `68.8` | `1 / 4 / 5` | Opens bridged lactam to flexible `pyridin-4-ylmethanol`; swaps `OCF2H` → `2,5-Me2-Bn` & tail → `1-Me-pyrazol-4-yl` | MedChemExpress, Selleckchem, AbaChemScene, Molport | `CC1=CC(=C(C=C1)C)CN2C3=C(C=CC(=C3)C4=CN(N=C4)C)N=C2C(C5=CC=NC=C5)O` |
| **Analog 4** | **UCB-5307** | `90033751` | `1515887-44-1` | `C22H21N3O` / `343.4` | `3.5` / `50.9` | `1 / 3 / 4` | Matched pair to `UCB-9260` deleting the `1-Me-pyrazol-4-yl` tail | MedChemExpress, DC Chemicals, Key Organics, 10X CHEM | `CC1=CC(=C(C=C1)C)CN2C3=CC=CC=C3N=C2C(C4=CC=NC=C4)O` |
| **Analog 5** | **UCB-6876** | `962431` | `637324-45-9` | `C17H18N2O` / `266.34` | `2.9` / `38.1` | `1 / 2 / 3` | Matched pair to `UCB-5307` deleting the `pyridin-4-yl` ring (retains `-CH2OH` + benzimidazole) | ChemBridge, ASINEX, ChemDB | `CC1=CC(=C(C=C1)C)CN2C3=CC=CC=C3N=C2CO` |
| **Negative Control** | **N-Boc Balinatunfib** (`SY381857`) | `171372681` | `2248726-85-2` | `C32H32F2N6O4` / `602.6` | `4.4` / `111.0` | `1 / 9 / 7` | Caps primary `-NH2` on cyclobutyl-pyrimidine as bulky `-NHBoc` (`+100.1 Da`) | Accela ChemBio, eNovation Chemicals | `CC(C)(C)OC(=O)NC1(CCC1)C2=NC=C(C=N2)C3=CC4=C(C=C3)N=C5N4C6CC5N(C(=O)C7=C6C(=CC=C7)OC(F)F)C` |

---

## 3. Testable SAR & Potency-Cliff Hypothesis

**Central Hypothesis:** Balinatunfib's `-11.402 kcal/mol` stability in the sEH (`EPHX2`) hydrolase pocket requires **dual-anchor engagement**: (a) hydrophobic/aromatic packing of the bridged `OCF2H`-pentacyclic core against `TRP336_A`/`LEU408_A`/`LEU417_A`/`MET419_A`/`LEU499_A`, combined with (b) productive polar/electrostatic anchoring of the `1-aminocyclobutyl-pyrimidine` moiety near `ASP335_A`/`ASP496_A`/`GLN384_A` without exceeding the steric envelope of `PHE497_A`/`TRP525_A`.

1. **Primary Potency Cliff — Polar Blocking + Steric Clash (`CID 132042903` vs. `CID 171372681` Negative Control):**
   - Capping the `1-aminocyclobutyl` `-NH2` with a `tert-butyloxycarbonyl` group (`CID 171372681`, `CAS 2248726-85-2`) abolishes amine basicity (eliminating any salt bridge or dual-donor H-bond network with `ASP335_A`/`ASP496_A`) and adds a ~7 Å bulky `t-Bu` carbamate (`MW 602.6`, `RotB 7`).
   - **Prediction:** **≥30–100× loss in sEH enzymatic inhibition** (or complete loss of binding in DSF/SPR up to 30–50 µM) due to steric collision with the `TRP336_A`/`PHE497_A`/`TRP525_A` tunnel walls.

2. **Core vs. Tail Contribution & Lactam HBD Rescue (`CID 171372680` vs. `CID 132016232`):**
   - `CID 171372680` (`CAS 2248726-75-0`) removes the entire aminocyclobutyl-pyrimidine tail (`HBD = 0`), testing whether the `N`-methyl lactam carbonyl + `OCF2H` core alone binds sEH (`IC50` expected to drop ≥10–50× if the tail provides essential polar contacts).
   - Comparing `CID 171372680` (`N-Me`, `HBD = 0`) against `CID 132016232` (`N-H`, `HBD = 1`, `CAS 1899901-85-9`) directly tests whether unmasking the lactam `N-H` establishes a compensatory H-bond to `ASP335_A` or `GLN384_A`.

3. **Scaffold Rigidity & Stepwise Tunnel Truncation (`CID 72700327` → `CID 90033751` → `CID 962431`):**
   - `UCB-9260` (`CID 72700327`, `CAS 1515888-53-5`) swaps the rigid bridged `N-Me` lactam for an acyclic `pyridin-4-ylmethanol` and retains a C6 `1-methylpyrazol-4-yl` tail; if pre-organized pentacyclic geometry drives sEH potency, `UCB-9260` will show weaker affinity despite having `HBD = 1`.
   - Progressive truncation from `UCB-9260` → `UCB-5307` (`CID 90033751`, deletes pyrazole) → `UCB-6876` (`CID 962431`, deletes `pyridin-4-yl`) isolates the energetic contribution of the C6 heteroaromatic tail (`LEU408_A`/`MET419_A` subpocket) vs. the `pyridin-4-yl` ring (`TRP336_A`/`TRP525_A` π-stacking).

**Recommended Validation Assay:** Human recombinant sEH (`EPHX2`) fluorogenic substrate (`PHOME`) `IC50` 10-point dose-response (0.01–50 µM) paired with thermal shift (DSF) across all 7 compounds, using an established sEH urea inhibitor (e.g., AUDA or TPPU) as positive assay control.