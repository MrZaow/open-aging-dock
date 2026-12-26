<!-- task_key=sar_panel:nlrp3_CHEMBL11988 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel — `CHEMBL11988` (`nlrp3_CHEMBL11988`)

**Target:** NACHT, LRR and PYD domains-containing protein 3 (NLRP3)  
**Parent Hit:** `CHEMBL11988` (`PubChem CID 10994144`; `MW 457.5`, `XLogP 3.5`, `RotB 4`) — `consensus_kcal = -9.845`, `md_verdict = STABLE_BINDER`  
**Binding-Site Context:** `ALA227_A`, `ALA228_A`, `ARG578_A`, `ASP662_A`, `ILE411_A`, `MET408_A`, `MET661_A`, `PHE575_A`, `PRO352_A`, `TYR443_A`  
**Prior Bioactivity Context:** ChEMBL reports `0` nM potency records (`CHEMBL1135733` notes SUR2A `pKD = 5.25` in rat-heart myocyte membranes) and `0` clinical trials.

---

## 1. Matched Commercially Purchasable SAR Panel

Because most direct `2,2-dimethyl-4-(2-oxopyridin-1-yl)-2H-chromene-6-sulfonamide/sulfonylurea` ChEMBL analogs (`CHEMBL12139`, `CHEMBL268972`, `CHEMBL12339`, `CHEMBL12305`) currently have no commercial vendors listed in PubChem, the panel pairs the **one vendor-backed chromene-pyridone sulfonamide (`CID 10949696`)** and **exact-core negative control (`Bimakalim`, `CID 60674`)** with **four multi-vendor matched sulfonylurea analogs** probing the cyclohexylsulfonylurea warhead and bicyclic headgroup.

| Role | Name / ID | PubChem CID | CAS | Vendors (PubChem) | MW / XLogP / HBD / HBA | Key Structural Perturbation vs `CHEMBL11988` | Verified Connectivity SMILES |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | `CHEMBL11988` | `10994144` | — | — | `457.5` / `3.5` / `2` / `5` | `2,2-Me2-4-(2-oxopyridin-1-yl)chromene` + `cyclohexylsulfonylurea` | `CC1(C)C=C(n2ccccc2=O)c2cc(S(=O)(=O)NC(=O)NC3CCCCC3)ccc2O1` |
| **Analog 1** (Core-matched warhead truncation) | `CHEMBL275679` (`N-(phenyl-d5)-chromene-6-sulfonamide`) | `10949696` | — | RR Scientific (`1`) | `413.5` / `3.1` / `1` / `5` | Exact chromene-pyridone core; deletes `-C(=O)NH-` urea spacer and swaps cyclohexyl → phenyl-d5 (pKa ~5 → ~9–10) | `CC1(C=C(C2=C(O1)C=CC(=C2)S(=O)(=O)NC3=CC=CC=C3)N4C=CC=CC4=O)C` |
| **Analog 2** (Bicyclic lactam/imide headgroup) | `Gliquidone` | `91610` | `33342-05-1` | MedChemexpress MCE, LGC Standards (`98`) | `527.6` / `4.6` / `2` / `6` | Exact `cyclohexylsulfonylurea` warhead; swaps chromene-pyridone → `4,4-Me2-7-OMe-isoquinoline-1,3-dione` ethyl linker | `CC1(C2=C(C=C(C=C2)OC)C(=O)N(C1=O)CCC3=CC=C(C=C3)S(=O)(=O)NC(=O)NC4CCCCC4)C` |
| **Analog 3** (Flexible benzamide headgroup) | `Glibenclamide` (`Glyburide`) | `3488` | `10238-21-8` | 10X CHEM, Chem-Impex, Innovapharm (`138`) | `494.0` / `4.8` / `3` / `5` | Exact `cyclohexylsulfonylurea` warhead; swaps rigid bicyclic core → flexible `5-Cl-2-OMe-benzamidoethyl` | `COC1=C(C=C(C=C1)Cl)C(=O)NCCC2=CC=C(C=C2)S(=O)(=O)NC(=O)NC3CCCCC3` |
| **Analog 4** (Ring contraction, XLogP-matched) | `Glisentide` | `65779` | `32797-92-5` | Adooq BioScience, Biorbyt (`22`) | `445.5` / `3.5` / `3` / `5` | `Cyclohexyl` → `cyclopentyl` (5-membered) on sulfonylurea; `2-OMe-benzamidoethyl` headgroup | `COC1=CC=CC=C1C(=O)NCCC2=CC=C(C=C2)S(=O)(=O)NC(=O)NC3CCCC3` |
| **Analog 5** (Terminal hydrophobic truncation) | `Glicondamide` | `219108` | `52994-25-9` | BOC Sciences, RR Scientific, Smolecule (`12`) | `425.9` / `2.4` / `3` / `5` | Matched to `CID 3488` with `cyclohexyl` → `methyl` (`-SO2NHC(=O)NHMe`), removing alicyclic bulk | `CNC(=O)NS(=O)(=O)C1=CC=C(C=C1)CCNC(=O)C2=C(C=CC(=C2)Cl)OC` |
| **Negative Control** (Polar warhead deletion) | `Bimakalim` | `60674` | `117545-11-6` | MedChemexpress MCE, MuseChem, BenchChem (`23`) | `278.30` / `2.3` / `0` / `3` | Exact `2,2-Me2-4-(2-oxopyridin-1-yl)chromene` core; replaces `-SO2NHC(=O)NH-Cy` with neutral `-C#N` (`HBD = 0`) | `CC1(C=C(C2=C(O1)C=CC(=C2)C#N)N3C=CC=CC3=O)C` |

---

## 2. Testable SAR & Potency-Cliff Hypotheses

1. **Sulfonylurea Ionic/Bidentate Polar Anchor (`ARG578_A`, `ALA227_A`, `ALA228_A`, `ASP662_A`) — Primary Potency Cliff:**  
   - **Hypothesis:** `CHEMBL11988` relies on its acidic sulfonylurea motif (`pKa ~5`, deprotonated at physiological pH) to form a charge-assisted bidentate interaction with `ARG578_A` and Walker-A backbone NH donors (`ALA227_A`/`ALA228_A`), with the urea carbonyl/NH orienting toward `ASP662_A`.  
   - **Test:** `Bimakalim` (`CID 60674`, neutral `-C#N`, `HBD = 0`) keeps the entire chromene-pyridone core intact while deleting the sulfonylurea; it is predicted to show a **complete potency cliff (>100-fold loss / inactive)** in NLRP3 ATPase and IL-1β cellular release assays. `CID 10949696` (non-acidic arylsulfonamide, `HBD = 1`, missing the urea carbonyl) separates urea-bridge geometry/acidity from sulfonyl H-bonding and is predicted to suffer a **≥10–50-fold drop** if anionic bidentate engagement is essential.
2. **Alicyclic Hydrophobic Subpocket (`ILE411_A`, `MET408_A`, `MET661_A`) — Steric & Lipophilic Cliff:**  
   - **Hypothesis:** The terminal `cyclohexyl` group fills the hydrophobic subpocket lined by `ILE411_A`, `MET408_A`, and `MET661_A`.  
   - **Test:** Across the matched `sulfonylurea` series (`CID 3488` cyclohexyl → `CID 65779` cyclopentyl → `CID 219108` methyl), activity should track buried hydrophobic surface area: `CID 3488 ≥ CID 65779 >> CID 219108`, with `Glicondamide` (`CID 219108`) displaying a sharp loss in potency despite preserving the intact acidic sulfonylurea warhead.
3. **Headgroup Rigidity & π-Stacking (`PHE575_A`, `TYR443_A`, `PRO352_A`):**  
   - **Hypothesis:** The rigid `2,2-dimethyl-4-(2-oxopyridin-1-yl)-2H-chromene` scaffold of `CHEMBL11988` pre-organizes aromatic stacking (`PHE575_A`, `TYR443_A`) and `gem`-dimethyl packing (`PRO352_A`) with lower entropic cost than flexible benzamidoethyl sulfonylureas (`CID 3488`).  
   - **Test:** Comparing `CHEMBL11988` against `Gliquidone` (`CID 91610`, rigid `gem`-dimethyl bicyclic dione) and `Glibenclamide` (`CID 3488`, flexible linker) directly quantifies the contribution of the rigid chromene-pyridone headgroup vs off-target SUR2A liability (`pKD = 5.25` noted for `CHEMBL11988` in `CHEMBL1135733`).