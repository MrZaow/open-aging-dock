<!-- task_key=sar_panel:ephx2_CHEMBL3317853 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel: `CHEMBL3317853` (`ephx2`)

## 1. Parent Reference Summary

- **Target**: Soluble epoxide hydrolase (`sEH` / `EPHX2`)
- **Parent Candidate**: `CHEMBL3317853` (**PubChem CID `49852187`**; `3-methyl-N-[3-[[4-(trifluoromethyl)benzoyl]amino]phenyl]benzamide`)
- **Parent SMILES**: `CC1=CC(=CC=C1)C(=O)NC2=CC=CC(=C2)NC(=O)C3=CC=C(C=C3)C(F)(F)F`
- **Physicochemical Profile**: MW `398.4`, XLogP `4.8`, HBD `2`, HBA `5`, TPSA `58.2`, Rotatable Bonds `4`
- **Docking & Pocket Context**: Consensus score **`-11.13 kcal/mol`** across the catalytic hydrolase tunnel (`ASP335_A`, `TYR383_A`, `TYR466_A`, `GLN384_A`, `TRP336_A`, `TRP525_A`, `PHE267_A`, `PHE497_A`, `MET339_A`, `MET419_A`). Structurally, the `1,3-phenylenediamine` bis-amide mimics the canonical sEH urea/amide pharmacophore: the amide `N-H` donates to catalytic `ASP335_A` while the amide `C=O` accepts H-bonds from oxyanion-hole donors `TYR383_A` and `TYR466_A`, positioning the `3-methylphenyl` and `4-(trifluoromethyl)phenyl` wings into the flanking hydrophobic subpockets (`PHE267_A`/`TRP336_A`/`MET339_A` and `PHE497_A`/`TRP525_A`/`MET419_A`).

---

## 2. Matched Commercially Purchasable SAR Panel

All 5 close analogs and the matched negative control are verified in PubChem with active **Chemical Vendors** listings (`Vendors = True`). Where PubChem does not index a CAS registry number in synonyms, the verified PubChem CID is provided as the primary procurement identifier.

| Role | PubChem CID / CAS | Analog Name & Modification vs. Parent | SMILES | MW | XLogP | HBD | TPSA | SAR Probe Purpose |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Parent** | **CID `49852187`** *(CAS n/a)* | `CHEMBL3317853` (`3-Me` / `4-CF3` parent) | `CC1=CC(=CC=C1)C(=O)NC2=CC=CC(=C2)NC(=O)C3=CC=C(C=C3)C(F)(F)F` | 398.4 | 4.8 | 2 | 58.2 | Baseline reference (`-11.13 kcal/mol`) |
| **Analog 1** *(Close)* | **CID `15812076`** *(CAS n/a)* | `N-(3-benzamidophenyl)-4-(trifluoromethyl)benzamide` (**`3-Me -> H`**) | `C1=CC=C(C=C1)C(=O)NC2=CC(=CC=C2)NC(=O)C3=CC=C(C=C3)C(F)(F)F` | 384.3 | 4.5 | 2 | 58.2 | Tests hydrophobic contribution of `3-Me` in flanking pocket (`MET339_A`/`PHE267_A`) |
| **Analog 2** *(Close)* | **CID `1085239`** *(CAS n/a)* | `N-{3-[(4-tert-butylbenzoyl)amino]phenyl}-3-methylbenzamide` (**`4-CF3 -> 4-tBu`**) | `CC1=CC(=CC=C1)C(=O)NC2=CC=CC(=C2)NC(=O)C3=CC=C(C=C3)C(C)(C)C` | 386.5 | 5.6 | 2 | 58.2 | Classic sEH `4-tBu` hydrophobic subpocket probe; tests steric ceiling vs. dipole/F effects |
| **Analog 3** *(Close)* | **CID `4000919`** *(CAS n/a)* | `N-{3-[(4-fluorobenzoyl)amino]phenyl}-3-methylbenzamide` (**`4-CF3 -> 4-F`**) | `CC1=CC(=CC=C1)C(=O)NC2=CC=CC(=C2)NC(=O)C3=CC=C(C=C3)F` | 348.4 | 4.1 | 2 | 58.2 | Steric step-down retaining para-EWG character; quantifies loss of `-CF3` cavity fill |
| **Analog 4** *(Close)* | **CID `825799`** *(CAS n/a)* | `N-(3-Benzoylamino-phenyl)-3-methyl-benzamide` (**`4-CF3 -> H`**) | `CC1=CC(=CC=C1)C(=O)NC2=CC=CC(=C2)NC(=O)C3=CC=CC=C3` | 330.4 | 4.0 | 2 | 58.2 | Complete para-CF3 deletion while holding `3-Me` constant |
| **Analog 5** *(Close)* | **CID `759456`** *(CAS n/a)* | `3-methyl-N-[3-[(3-methylbenzoyl)amino]phenyl]benzamide` (**`4-CF3 -> 3-Me`**) | `CC1=CC(=CC=C1)C(=O)NC2=CC(=CC=C2)NC(=O)C3=CC=CC(=C3)C` | 344.4 | 4.3 | 2 | 58.2 | Regiochemical shift (`4-` -> `3-`) + removes inductive `-CF3` acidification of amide `N-H` |
| **Negative Control** | **CID `66742`** (**CAS `94-01-9`**) | `1,3-Bis(benzoyloxy)benzene` (**bis-amide -> bis-ester, `HBD = 0`**) | `C1=CC=C(C=C1)C(=O)OC2=CC(=CC=C2)OC(=O)C3=CC=CC=C3` | 318.3 | 5.0 | 0 | 52.6 | **Blocks key polar contact**: eliminates both `N-H` donors to `ASP335_A` at matched `XLogP` (`5.0`) |

*(Optional baseline comparator if isolating the ester-for-amide hop without substituent truncation: **CID `252604`**, **CAS `17223-18-6`**, `N-(3-(Benzoylamino)phenyl)benzamide`, `MW 316.4`, `XLogP 3.5`, `HBD 2`, `Vendors = True`; single-NH ester control: **CID `346546`**, **CAS `7504-88-3`**, `(3-Benzamidophenyl) benzoate`, `MW 317.3`, `XLogP 3.8`, `HBD 1`, `Vendors = True`.)*

---

## 3. Testable SAR & Potency-Cliff Hypothesis

1. **Primary Polar-Anchor Cliff (`ASP335_A` / `TYR383_A` / `TYR466_A` H-Bond Network)**:
   - **Hypothesis**: The central `1,3-phenylenediamine` bis-amide serves as a non-classical transition-state mimetic in the sEH active site, requiring an intact amide `N-H` to donate an H-bond to catalytic **`ASP335_A`** and a polarized amide `C=O` to accept H-bonds from **`TYR383_A`** and **`TYR466_A`** (with secondary polar stabilization near **`GLN384_A`**).
   - **Predicted Cliff**: Replacing the bis-amide with the isosteric bis-ester (**CID `66742`**, CAS `94-01-9`, `HBD = 0`, `XLogP = 5.0`) preserves global 1,3-phenylene geometry and bulk lipophilicity but removes the `ASP335_A` H-bond donor and weakens carbonyl acceptor basicity, predicting a **>=100-fold loss in sEH enzymatic potency** (sharp negative control cliff).

2. **Hydrophobic Tunnel & Electronic Tuning (`4-CF3` Vector vs. `3-Me` Vector)**:
   - **Hypothesis**: The `4-(trifluoromethyl)benzoyl` arm anchors deep inside the aromatic/methionine-lined hydrophobic subpocket (`PHE497_A`, `TRP525_A`, `MET419_A`, or inverted `PHE267_A`/`TRP336_A`/`MET339_A`), where both **steric volume** (`-CF3`) and **inductive withdrawal** (acidifying the adjacent amide `N-H` to strengthen donation to `ASP335_A`) drive the `-11.13 kcal/mol` consensus affinity.
   - **Testable Readouts across Matched Pairs**:
     - **Size/hydrophobicity vs. electronics**: If cavity fill dominates over `N-H` acidification, **CID `1085239`** (`4-tBu`, `XLogP 5.6`) will retain or improve IC50 relative to parent, whereas **CID `4000919`** (`4-F`) and **CID `825799`** (`4-H`) will show a progressive potency drop (`Parent ~ 4-tBu >> 4-F >= 4-H`). Conversely, if `4-tBu` clashes sterically in the narrow tunnel (`MET419_A`/`TRP525_A`) or if `N-H` acidity is critical, `4-tBu` will lose potency relative to `4-CF3`.
     - **Asymmetry & regiochemistry**: Comparing **CID `15812076`** (`3-Me -> H`, holding `4-CF3`) against **CID `825799`** (`4-CF3 -> H`, holding `3-Me`) deconvolutes which wing drives affinity, while **CID `759456`** (`4-CF3 -> 3-Me`) tests whether `meta`-substitution is tolerated on both sides of the catalytic triad.

3. **Recommended Experimental Validation**:
   - Run a **7-point dose-response recombinant human sEH (EPHX2) hydrolase assay** (e.g., PHOME fluorogenic substrate, `10 uM` down to `0.15 nM`, `n=2` replicates) across the parent (if sourced) and the 6 commercially available panel compounds (`CID 15812076`, `CID 1085239`, `CID 4000919`, `CID 825799`, `CID 759456`, and negative control `CID 66742` / CAS `94-01-9`).
   - Confirm >=10-fold potency separation between active `4-CF3`/`4-tBu` bis-amides and `CID 66742` to validate the `ASP335_A`/`TYR383_A`/`TYR466_A` binding mode prior to any medicinal chemistry optimization.