<!-- task_key=sar_panel:ephx2_CHEMBL117669 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## SAR Follow-Up Panel: `CHEMBL117669` (`ephx2` / Soluble Epoxide Hydrolase)

### Parent Anchor Profile
- **Identifier:** `CHEMBL117669` / `BDBM50148364` / **PubChem CID `44343631`** (`2-{(E)-1-Methyl-3-[4-(3-trifluoromethyl-benzyloxy)-phenyl]-allyl}-[1,2,4]oxadiazolidine-3,5-dione`)
- **SMILES:** `CC(/C=C/C1=CC=C(C=C1)OCC2=CC(=CC=C2)C(F)(F)F)N3C(=O)NC(=O)O3`
- **Physicochemical Properties (PubChem):** MW `406.4` | XLogP `4.6` | TPSA `67.9` | HBD `1` | HBA `7` | RotB `6`
- **Docking & Pocket Context:** Consensus score **`-11.181 kcal/mol`** (`md_verdict: null`); key pocket residues `ASP335_A, GLN384_A, GLY523_A, LEU408_A, LEU499_A, MET339_A, SER412_A, THR360_A, TRP336_A, TRP525_A`.
- **Availability Note:** CID `44343631` has no active PubChem Chemical Vendors (literature/BindingDB entry), motivating a commercially purchasable matched-analog panel spanning the `1,2,4-oxadiazolidine-3,5-dione` warhead, `N`-hydroxyurea ring-opened bioisosteres, linker geometry variants, and an `N4`-methylated negative control.

---

### Commercially Purchasable SAR Panel & Negative Control

| Role | Name / Catalog ID | PubChem CID | CAS | Key Structural Change vs. `CHEMBL117669` | MW / XLogP / HBD / TPSA | Verified PubChem Chemical Vendors (count) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | `CHEMBL117669` (`BDBM50148364`) | `44343631` | — | `(E)-1-methyl-allyl` linker + `4-(3-CF3-benzyloxy)phenyl` + `1,2,4-oxadiazolidine-3,5-dione` | `406.4` / `4.6` / `1` / `67.9` | None listed (0) |
| **Analog 1** (Warhead match + linker/tail swap) | `AS1975063` (`CHEMBL475053` Na+ / `CHEMBL1208013` acid) | `44572094` (Na+) / `44572095` (acid) | `955925-61-8` | Keeps oxadiazolidinedione + `4-(benzyloxy)phenyl`; shortens linker to `-CH2-` and swaps `3-CF3` for `2',6'-dimethylbiphenyl-2-yl` | `424.4` (Na+) / `402.4` (acid) / `5.0` (acid) / `1` (acid) / `67.9` (acid) | 4 (`BLD Pharm`, `CHIRALEN`, `Biorbyt`, `TargetMol`) |
| **Analog 2** (Warhead match + polar distal cap) | `YM-440` (`orb1694728`) | `9890786` | `163300-58-1` | Keeps oxadiazolidinedione + `4-benzyloxy`; shortens linker to `-CH2-`; replaces `3-CF3-Ph` with `(Z)-but-2-ene-1,4-diyl` bis-oxadiazolidinedione dimer | `468.4` / `2.4` / `2` / `136` | 8 (`MedChemexpress MCE`, `BLD Pharm`, `TargetMol`, `Biorbyt`, `AKos`, etc.) |
| **Analog 3** (Ring-opened warhead bioisostere) | `BW B70C` (`CHEBI:75307`) | `5353454` | `134470-38-5` | Preserves exact `(E)-1-methyl-allyl` linker; opens dione to acyclic `N-hydroxyurea` (`HBD 1→2`) and shifts to `3-(4-fluorophenoxy)phenyl` | `316.33` / `2.8` / `2` / `75.8` | 31 (`LGC Standards`, `Alfa Chemistry`, `eMolecules`, `MedChemexpress MCE`, etc.) |
| **Analog 4** (Alkyne linker rigidification) | `Fenleuton` (`ABT-76745`) | `72059` | `141579-54-6` | Matched alkyne (`-C≡C-` vs `(E)-CH=CH-` of `BW B70C`); retains `1-methyl` center, `N-hydroxyurea`, and `3-(4-fluorophenoxy)phenyl` | `314.31` / `2.6` / `2` / `75.8` | 18 (`A2B Chem`, `TargetMol`, `CymitQuimica`, `Alfa Chemistry`, etc.) |
| **Analog 5** (Bicyclic linker + `des-CF3` benzyloxy) | `SK&F 107649` | `197400` | `139148-95-1` | Retains unsubstituted `benzyloxy-phenyl` ether (`des-3-CF3`); cyclizes `1-methyl-allyl` into a `1,2,3,4-tetrahydronaphthalen-1-yl` ring with `N-hydroxyurea` | `312.4` / `2.4` / `2` / `75.8` | 2 (`CymitQuimica`, `RR Scientific`) |
| **Negative Control** (`N4`-methylated polar-contact blocker) | `4-methyl-2-[3-(trifluoromethyl)benzyl]-1,2,4-oxadiazolidine-3,5-dione` (`AK-105/40833717`) | `171984973` | — | Preserves oxadiazolidinedione + `3-CF3-benzyl`; **`N4`-methylation (`-NH-` → `-N(Me)-`, `HBD = 0`)** blocks polar H-bond donation and truncates the central cinnamyl-phenyl spacer | `274.20` / `2.3` / `0` / `49.9` | 2 (`Molport`, `Specs`) |

#### Verified Canonical/Isomeric SMILES
- **CID `44572094` (`AS1975063` Na+):** `CC1=C(C(=CC=C1)C)C2=CC=CC(=C2)COC3=CC=C(C=C3)CN4C(=O)[N-]C(=O)O4.[Na+]` (free acid **CID `44572095`**: `CC1=C(C(=CC=C1)C)C2=CC=CC(=C2)COC3=CC=C(C=C3)CN4C(=O)NC(=O)O4`)
- **CID `9890786` (`YM-440`):** `C1=CC(=CC=C1CN2C(=O)NC(=O)O2)OC/C=C\COC3=CC=C(C=C3)CN4C(=O)NC(=O)O4`
- **CID `5353454` (`BW B70C`):** `CC(/C=C/C1=CC(=CC=C1)OC2=CC=C(C=C2)F)N(C(=O)N)O`
- **CID `72059` (`Fenleuton`):** `CC(C#CC1=CC(=CC=C1)OC2=CC=C(C=C2)F)N(C(=O)N)O`
- **CID `197400` (`SK&F 107649`):** `C1CC(C2=C(C1)C=C(C=C2)OCC3=CC=CC=C3)N(C(=O)N)O`
- **CID `171984973` (Negative Control):** `CN1C(=O)N(OC1=O)CC2=CC(=CC=C2)C(F)(F)F`

---

### Testable SAR & Potency-Cliff Hypothesis
1. **Obligatory `N4`-H Bond Donor Cliff (Negative Control `CID 171984973` vs. `CHEMBL117669` & `AS1975063`):**
   In the EPHX2 catalytic pocket, the `1,2,4-oxadiazolidine-3,5-dione` ring sits adjacent to the catalytic triad/oxyanion network (`ASP335_A`, `GLN384_A`, `TRP336_A`, `GLY523_A`), where the acidic `N4-H` acts as a primary H-bond donor to `ASP335_A` while the adjacent carbonyl oxygens accept H-bonds from `GLN384_A`/`TRP336_A` (and/or `TRP525_A`). **Prediction:** `N4`-methylation (`CID 171984973`, `HBD = 0`) + spacer truncation will abolish catalytic-site anchoring via both loss of the `ASP335_A` H-bond and a steric `N`-Me clash, producing a **>=30–100-fold potency cliff** (inactive or weak millimolar baseline in recombinant human sEH hydrolase inhibition assays, e.g., PHOME/CMNPC fluorogenic substrate).
2. **Warhead Pre-Organization vs. Acyclic `N`-Hydroxyurea (`BW B70C` `CID 5353454` & `Fenleuton` `CID 72059`):**
   Comparing `CHEMBL117669` (`HBD = 1`, rigid 5-membered dione) against `BW B70C` (`HBD = 2`, acyclic `N-hydroxyurea` on the identical `(E)-1-methyl-allyl` linker) and `Fenleuton` (linear alkyne) tests whether the cyclic oxadiazolidinedione pre-organizes the `O=C-N-C=O` dipole or whether a bidentate `N-hydroxyurea` can replicate urea-like engagement of `ASP335_A`/`TRP336_A`. **Prediction:** If `BW B70C` retains sub-micromolar sEH activity while `Fenleuton` loses activity, the bent `(E)`-alkene angle is required to thread from `TRP336_A` into the `MET339_A`/`LEU408_A`/`LEU499_A` hydrophobic tunnel.
3. **Distal Hydrophobic Subpocket Span & Polarity Ceiling (`AS1975063` vs. `YM-440` vs. `SK&F 107649`):**
   `AS1975063` (`XLogP 5.0`) tests whether a shortened `-CH2-` linker paired with a bulky `2',6'-dimethylbiphenyl` cap still engages `LEU408_A`/`LEU499_A`/`SER412_A`, whereas `YM-440` (`XLogP 2.4`, `TPSA 136`) introduces a second polar dione at the distal exit. **Prediction:** `YM-440` will suffer a **desolvation/polarity penalty** (`>=10-fold` loss vs. `AS1975063`) in the hydrophobic `LEU408_A`/`LEU499_A` subpocket, while `SK&F 107649` isolates the contribution of the `3-CF3` group near `SER412_A`/`THR360_A` and linker cyclization rigidity.