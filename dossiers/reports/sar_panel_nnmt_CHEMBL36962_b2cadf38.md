<!-- task_key=sar_panel:nnmt_CHEMBL36962 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel: `nnmt_CHEMBL36962`

## 1. Parent Candidate & Pocket Context

* **Parent Compound:** `CHEMBL36962` | **PubChem CID:** `44284966` | **InChIKey:** `DYKVUGYTSFVGRF-UHFFFAOYSA-N`
* **IUPAC Name:** 2-(8-chloro-1,2,3,4-tetrahydroquinolin-6-yl)acetic acid
* **SMILES:** `O=C(O)Cc1cc(Cl)c2c(c1)CCCN2` (**MW:** 225.67 g/mol, **cLogP:** 2.33)
* **Target:** Human Nicotinamide *N*-methyltransferase (NNMT)
* **Consensus Docking Score:** `-8.695 kcal/mol` (`md_verdict`: `null`; 0 prior NNMT nM records in ChEMBL)
* **Pocket Residues:** `LEU164_A`, `ASP167_A`, `ALA168_A`, `ASP197_A`, `ALA198_A`, `SER201_A`, `TYR204_A`, `SER213_A`, `ALA247_A`, and cofactor `SAH301_A`.

Structural analyses of the human NNMT ternary complex (e.g., PDB `3ROD`) establish that **Asp197** forms an essential direct hydrogen bond with the nicotinamide donor/amide pocket, **Tyr204** and **Leu164** form the aromatic/hydrophobic sandwich around the heterocycle, and **Ser201** / **Ser213** organize the adjacent polar hydrogen-bonding network near **SAH**. `CHEMBL36962` is a compact, fragment-like bicyclic acid (`MW 225.67`) that spans both pharmacophoric anchors: its **N1–H** (modulated electronically and sterically by the flanking **8-Cl**) and saturated tetrahydroquinoline ring pack into the `LEU164_A`/`ALA168_A`/`ALA198_A`/`ALA247_A`–`TYR204_A` subpocket toward `ASP197_A`, while its **C6-CH2COOH** side chain projects toward the `SER201_A`/`SER213_A`/`TYR204_A` polar triad near `SAH301_A`.

---

## 2. Commercially Purchasable Matched SAR Panel (5 Close Analogs + 1 Negative Control)

| Role | Name | PubChem CID | CAS | SMILES | Structural Perturbation vs. Parent | Commercial Source Basis |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | 2-(8-chloro-1,2,3,4-tetrahydroquinolin-6-yl)acetic acid | `44284966` | — *(CHEMBL36962)* | `O=C(O)Cc1cc(Cl)c2c(c1)CCCN2` | Reference hit (`-8.695 kcal/mol`) | Catalog screening compound |
| **Analog 1** *(8-Des-Cl MMP)* | 2-(1,2,3,4-tetrahydroquinolin-6-yl)acetic acid | `15157731` | `5622-49-1` | `O=C(O)Cc1ccc2c(c1)CCCN2` | **8-Cl → 8-H** (`CHEMBL37202`) | MilliporeSigma / catalog building block |
| **Analog 2** *(C0-Acid MMP)* | 8-chloro-1,2,3,4-tetrahydroquinoline-6-carboxylic acid | `84076262` | `1352526-31-8` | `O=C(O)c1cc(Cl)c2c(c1)CCCN2` | **C6 `-CH2COOH` → `-COOH`** (retains 8-Cl) | Chemtronica / building-block catalogs |
| **Analog 3** *(Double MMP)* | 1,2,3,4-tetrahydroquinoline-6-carboxylic acid | `2779641` | `5382-49-0` | `O=C(O)c1ccc2c(c1)CCCN2` | **8-Cl → 8-H & `-CH2COOH` → `-COOH`** (`CHEMBL1507634`) | Santa Cruz Biotechnology / catalog vendors |
| **Analog 4** *(Ring Contraction)* | 2-(2,3-dihydro-1H-indol-5-yl)acetic acid | `18794343` | `933751-96-3` | `O=C(O)Cc1ccc2c(c1)CCN2` | **6-membered THQ → 5-membered indoline** (8-H) | MilliporeSigma / ChemicalBook |
| **Analog 5** *(C2-Oxo Lactam)* | 2-(2-oxo-1,2,3,4-tetrahydroquinolin-6-yl)acetic acid | `82282952` | `933752-14-8` | `O=C(O)Cc1ccc2c(c1)CCC(=O)N2` | **C2-CH2 → C2=O lactam** (planarity & N1 acidity shift) | ChemicalBook / building-block catalogs |
| **Negative Control** *(Polar-Contact Block / Clash)* | methyl 2-(1,2,3,4-tetrahydroquinolin-6-yl)acetate | `20618975` | `5622-50-4` | `COC(=O)Cc1ccc2c(c1)CCCN2` | **C6 `-CH2COOH` → `-CH2COOCH3`** (neutral ester cap on Analog 1) | MilliporeSigma |

*(Optional secondary N1-donor-ablation probe if needed alongside the primary negative control: 2-(1-methyl-1,2,3,4-tetrahydroquinolin-6-yl)acetic acid, PubChem CID `39103900`, InChIKey `NLRHKYZSJBGPAM-UHFFFAOYSA-N`, SMILES `CN1CCCc2cc(CC(=O)O)ccc21`.)*

---

## 3. Testable SAR Hypotheses & Predicted Potency Cliffs

1. **Primary Potency-Cliff Hypothesis — Bidentate Polar Anchoring (`N1–H` / `C6-CH2COO-` Geometry):**
   * **Mechanism:** Productive NNMT binding requires simultaneous anchoring of the bicyclic core against `TYR204_A`/`LEU164_A` with two opposing polar contacts: (i) the `N1–H` donor engaging `ASP197_A` (or `ASP167_A`), and (ii) the flexible `C6-CH2COO-` carboxylate engaging the `SER201_A`/`SER213_A`/`TYR204_A` network adjacent to `SAH301_A`.
   * **Negative Control Cliff (`CID 20618975` / `CAS 5622-50-4` vs. Analog 1 `CID 15157731` / `CAS 5622-49-1`):** Converting the ionizable `-CH2COOH` to the neutral methyl ester (`-CH2COOCH3`) abolishes the formal anionic charge and H-bond donor capacity while adding a terminal `-CH3` group that sterically clashes inside the tight `SER201_A`/`SER213_A`/`TYR204_A`–`SAH301_A` subpocket. **Prediction:** `≥10–30×` loss in NNMT inhibition (flat baseline activity at top screening concentration) relative to Analog 1 and Parent.

2. **8-Chloro Orthosteric & Electronic Contribution (`Parent` vs. `Analog 1`):**
   * The **8-Cl** sits ortho to `N1–H`, lowering aniline basicity (reducing desolvation penalty and polarizing `N1–H` as a stronger H-bond donor) while filling a small hydrophobic/halophilic subcavity near `LEU164_A`/`ALA168_A`/`ALA247_A`.
   * **Prediction:** Removing 8-Cl (`Analog 1`, `CID 15157731`) will yield a measurable `3–10×` potency drop (or rescue if 8-Cl causes a mild steric clash with `ALA168_A`/`SAH301_A`), directly quantifying whether the 8-position substituent is an affinity driver.

3. **Linker-Length Cliff (`Parent`/`Analog 1` vs. `Analog 2`/`Analog 3`):**
   * Truncating the flexible `-CH2-` spacer to a conjugated C6-carboxylic acid (`Analog 2`, `CID 84076262`; `Analog 3`, `CID 2779641`) shortens the `N1-to-COO-` span by ~1.5 Å and locks the carboxylate coplanar with the aromatic ring.
   * **Prediction:** If `SER201_A`/`SER213_A` engagement requires the sp3 methylene bend, `Analogs 2 & 3` will exhibit a sharp `>10×` potency cliff despite retaining both `N1–H` and `-COOH`—distinguishing geometric reach from simple electrostatic complementarity via a clean 2×2 MMP matrix (`Parent`, `Analog 1`, `Analog 2`, `Analog 3`).

4. **Ring-Size & N1-Hybridization Sensitivity (`Analog 4` & `Analog 5`):**
   * Contracting the 6-membered tetrahydroquinoline to a flatter 5-membered indoline (`Analog 4`, `CID 18794343`) alters the `N1–H` exit vector toward `ASP197_A` and reduces `ALA168_A`/`ALA198_A` hydrophobic contact.
   * Oxidizing C2 to a lactam (`Analog 5`, `CID 82282952`) tests whether converting the pyramidal/aniline `N1–H` into a rigid, planar amide `NH` disrupts `ASP197_A` engagement or introduces a `C2=O` steric/electrostatic clash near `LEU164_A`/`ASP197_A`.

---

## 4. Recommended Experimental Validation Design

* **Assay:** Biochemical human NNMT methyltransferase activity assay (SAM/SAH-coupled fluorescence or LC-MS SAH formation) at 8-point dose–response (e.g., 100 µM top concentration, 3-fold dilutions) ± SAH competition check.
* **Decision Gate:** Proceed to hit-to-lead optimization on the `8-Cl-THQ` scaffold only if Parent shows reproducible IC50 ≤ 25 µM AND Negative Control `CID 20618975` (`CAS 5622-50-4`) shows ≥10× rightward shift / inactivity, confirming specific active-site engagement rather than nonspecific assay interference.