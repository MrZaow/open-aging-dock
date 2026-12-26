<!-- task_key=sar_panel:nnmt_CHEMBL58164 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## Tier 8 SAR Panel: `CHEMBL58164` vs. Nicotinamide N-Methyltransferase (NNMT)

### 1. Parent Hit Profile & Binding-Site Context
- **Parent Identifier:** `CHEMBL58164` | **PubChem CID:** `15168452` | **InChIKey:** `LJWQVSYHJDFKQC-UHFFFAOYSA-N`
- **Chemical Name:** 5-chloro-4-oxo-2,3-dihydro-1H-quinoline-2-carboxylic acid
- **SMILES:** `O=C1CC(C(=O)O)Nc2cccc(Cl)c21`
- **Physicochemical Properties:** MW `225.63`, aLogP `1.79` (XLogP `1.6`), PSA `66.40 Å²`, HBD `2`, HBA `3`, Ro5 violations `0`
- **Docking & MD Status:** Consensus score `-8.671 kcal/mol` (`md_verdict`: `null`, Phase: `Catalog`)
- **NNMT Pocket Residues:** `TYR20_A`, `TYR204_A`, `SER213_A`, `ASP167_A`, `ASP197_A`, `LEU164_A`, `ALA168_A`, `ALA198_A`, `ALA247_A`, `SAH301_A`
- **Known Public Bioactivity / Liability Context:** ChEMBL records 1 activity (`IC50 = 6,960 nM`, `pChEMBL = 5.16` at Glutamate NMDA receptor, `CHEMBL1907608`), with 0 PubMed novelty hits and 0 clinical trials. Because this scaffold is structurally related to kynurenate-class NMDA glycine-site ligands, off-target counter-screening against NMDA is warranted alongside NNMT potency profiling.

---

### 2. Matched Commercially Purchasable SAR Panel (5 Close Analogs + 1 Negative Control)

All 6 compounds below have verified PubChem CIDs and CAS numbers from PubChem/ChEMBL queries:

| Role | Name (ChEMBL ID if indexed) | PubChem CID | CAS | SMILES | MW / XLogP | Structural Delta vs. `CHEMBL58164` | Primary SAR Hypothesis Tested |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | 5-chloro-4-oxo-2,3-dihydro-1H-quinoline-2-carboxylic acid (`CHEMBL58164`) | `15168452` | — | `O=C1CC(C(=O)O)Nc2cccc(Cl)c21` | `225.63` / `1.6` | Reference hit | Baseline NNMT binding (`-8.671 kcal/mol`) |
| **Analog 1** | 4-oxo-2,3-dihydro-1H-quinoline-2-carboxylic acid (`CHEMBL58404`) | `589851` | `36920-53-3` | `C1C(NC2=CC=CC=C2C1=O)C(=O)O` | `191.18` / `1.0` | `C5-Cl → H` (des-chloro) | Quantifies C5-Cl hydrophobic/halogen contribution in `LEU164_A`/`ALA168_A`/`ALA198_A` |
| **Analog 2** | 5,7-dimethyl-4-oxo-2,3-dihydro-1H-quinoline-2-carboxylic acid (`CHEMBL294697`) | `15168443` | `132688-40-5` | `CC1=CC(=C2C(=O)CC(NC2=C1)C(=O)O)C` | `219.24` / `1.7` | `C5-Cl → C5-Me` + `C7-H → Me` | Separates steric/lipophilic filling (`ALA168_A`/`ALA198_A`/`ALA247_A`) from Cl electronics |
| **Analog 3** | 5-chloro-1,2,3,4-tetrahydroquinoline-2-carboxylic acid | `17955087` | `511231-71-3` | `C1CC2=C(C=CC=C2Cl)NC1C(=O)O` | `211.64` / `2.6` | `C4=O → CH2` (des-oxo) | Tests requirement of C4=O H-bond acceptor & vinylogous amide geometry |
| **Analog 4** | 7-chlorokynurenic acid | `1884` | `18000-24-3` | `C1=CC2=C(C=C1Cl)NC(=CC2=O)C(=O)O` | `223.61` / `1.9` | `C2–C3` unsaturation + `5-Cl → 7-Cl` | Probes planar quinolone π-stacking (`TYR20_A`/`TYR204_A`) and C7 vs. C5 Cl vector |
| **Analog 5** | 5,7-dichlorokynurenic acid | `1779` | `131123-76-7` | `C1=C(C=C(C2=C1NC(=CC2=O)C(=O)O)Cl)Cl` | `258.05` / `2.5` | `C2–C3` unsaturation + `C7-Cl` added | Deconvolutes 5-Cl vs. 7-Cl additivity on a rigid planar core |
| **Negative Control** | 5-chloro-2,3-dihydro-1H-quinolin-4-one | `12646069` | `21617-16-3` | `C1CNC2=C(C1=O)C(=CC=C2)Cl` | `181.62` / `2.0` | `C2-COOH → H` (decarboxylated) | **Deletes key polar anchor** while keeping the 5-Cl dihydroquinolinone core intact |

*(Note: Direct non-aromatized ChEMBL matched pairs `CHEMBL58163` [7-Cl, CID `15168453`] and `CHEMBL58586` [5,7-diCl, CID `15168442`] lack indexed CAS numbers in PubChem and can be queued for custom follow-up synthesis if Analog 4/5 confirm halogen-vector sensitivity.)*

---

### 3. Testable SAR Hypothesis & Predicted Potency Cliffs

1. **Primary Polar Anchor & Negative-Control Cliff (`C2-COOH` vs. `SER213_A` / `TYR20_A` / `TYR204_A` / `ASP197_A`):**
   - `CHEMBL58164` docks into the NNMT nicotinamide/SAH-adjacent cavity where the **C2-carboxylic acid** (and adjacent **N1-H**) engages the polar network formed by `SER213_A`, `TYR20_A`, `TYR204_A`, and `ASP197_A`/`ASP167_A` near `SAH301_A`.
   - **Prediction:** Removing the carboxylate in **Negative Control (`CID 12646069`, CAS `21617-16-3`)** will eliminate this electrostatic/H-bond anchor without perturbing the rest of the 5-chloro-4-oxo-2,3-dihydroquinoline ring, causing a **≥10–50× potency cliff** (or complete loss of NNMT inhibition at top screening concentration).

2. **Secondary Polar / Conjugation Cliff (`C4=O` carbonyl in Analog 3):**
   - Reducing `C4=O` to `CH2` (**Analog 3, `CID 17955087`, CAS `511231-71-3`**) removes the carbonyl H-bond acceptor and converts `N1` from a conjugated vinylogous amide-like NH into a more basic, pyramidalized tetrahydroquinoline aniline (`XLogP` rises from `1.6` to `2.6`).
   - **Prediction:** If `C4=O` accepts a productive H-bond from `TYR20_A`/`TYR204_A` or `SER213_A`, Analog 3 will show a sharp **>5–10× drop in potency**; retention of potency would instead indicate `C4=O` is solvent-exposed or replaceable for improved permeability.

3. **C5-Chloro Subpocket & Aromatic Clamp (`LEU164_A`, `ALA168_A`, `ALA198_A`, `ALA247_A`, `TYR20_A`/`TYR204_A`):**
   - Deleting `5-Cl` (**Analog 1, `CID 589851`**) tests whether the halogen makes a productive hydrophobic/polarizable contact with the `LEU164_A`/`ALA168_A`/`ALA198_A` wall; **Analog 2 (`CID 15168443`)** tests whether neutral methyl bulk (`5,7-diMe`) substitutes for `5-Cl` without halogen electronics.
   - Comparing **Analog 4 (`7-Cl`, `CID 1884`)** and **Analog 5 (`5,7-diCl`, `CID 1779`)** tests whether planarizing the bicycle (`C2=C3` quinolone) enhances π–π stacking with the `TYR20_A`/`TYR204_A` clamp and defines whether `5-Cl` or `7-Cl` drives NNMT vs. NMDA (`CHEMBL1907608`) selectivity.

---

### 4. Recommended Experimental Validation Cascade
1. **Primary Biochemical Assay:** Dose–response NNMT enzymatic inhibition (10-point IC50, e.g., 100 µM top) measuring SAH/1-methylnicotinamide turnover across all 6 compounds + parent `CHEMBL58164`.
2. **Orthogonal Biophysical Confirmation:** SPR or DSF (`ΔTm`) against recombinant NNMT in the presence and absence of `SAH` to verify `SAH301_A`-cooperative vs. competitive binding and confirm inactivity of `CID 12646069`.
3. **Selectivity Counter-Screen:** NMDA receptor (`CHEMBL1907608`) radioligand/functional counter-screen (especially for Analogs 4 and 5, known kynurenate-class ligands) to identify a vector separating NNMT potency from NMDA activity.