<!-- task_key=synthesis_dossier:nlrp3_CHEMBL21908 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab Synthesis Dossier: `nlrp3_CHEMBL21908` (`CHEMBL21908`)

## 1. Candidate Summary & Identifiers
- **Candidate ID:** `nlrp3_CHEMBL21908` | **Target:** Human NLRP3 (`NACHT, LRR and PYD domains-containing protein 3`)
- **ChEMBL ID:** `CHEMBL21908` | **PubChem CID:** `10090114` | **InChIKey:** `BXQNKIDKQSPDNB-UHFFFAOYSA-N`
- **Cross-References:** BindingDB `BDBM50043664`; SureChEMBL `SCHEMBL9139351`; Literature source `CHEMBL1127840` (PMID `8289184`, DOI `10.1021/jm00027a014`, *J. Med. Chem.* 1994, 37(1), 113–124, compound `23b`, 4-methyltetrahydropyran analog of `ZD-2138`)
- **Systematic Name:** `4-methyl-4-[3-(1-methyl-2-oxo-1,2-dihydroquinolin-6-ylmethoxy)phenyl]tetrahydropyran`
- **Canonical SMILES:** `Cn1c(=O)ccc2cc(COc3cccc(C4(C)CCOCC4)c3)ccc21`
- **Physicochemical Profile:** `C23H25NO3` | MW `363.46 g/mol` | XLogP `3.9` (ALogP `4.19`) | TPSA `40.46 Å²` | HBD `0`, HBA `4` | Rotatable bonds `4` | Ro5 violations `0` | QED `0.70`
- **Computational NLRP3 Score:** Consensus docking `-9.509 kcal/mol` | MD verdict `STABLE_BINDER` | Mean MD RMSD `1.892 Å`

---

## 2. CAS Verification & Commercial Sourcing (`<= 1 week` Gate)
- **CAS Registry Number:** **Not assigned / not indexed** in PubChem (`pubchem_cas: []`) or ChEMBL cross-references.
- **Commercial Catalog Status (`<= 1 week` check):** **No verified off-the-shelf catalog vendor listing** (MedChemExpress, Selleckchem, Cayman, Sigma-Aldrich) was found. PubChem PUG-View returned no `Chemical Vendors` entry (`PUGVIEW.NotFound`) for CID `10090114`, and ZINC20 returned no record for InChIKey `BXQNKIDKQSPDNB-UHFFFAOYSA-N`.
- **Actionable Sourcing Plan:**
  1. **Custom / Make-on-Demand Synthesis (2–4 weeks):** Request quotes from **Enamine**, **WuXi AppTec**, or **ChemBridge** using exact SMILES `Cn1c(=O)ccc2cc(COc3cccc(C4(C)CCOCC4)c3)ccc21`. Literature synthesis proceeds via O-alkylation of `3-(4-methyltetrahydro-2H-pyran-4-yl)phenol` with `6-(bromomethyl)-1-methylquinolin-2(1H)-one` (PMID `8289184`). Target `10–25 mg` at `>= 95%` purity (LC-MS/¹H-NMR QC).
  2. **Note on `<= 1 week` SLA:** This compound fails the `<= 1 week` immediate catalog-delivery threshold unless a private screening library (e.g., Enamine/ChemDiv internal stock) confirms availability upon direct structure search.

---

## 3. Clinical PK / Dose & Unbound `Cmax` vs `IC50` Feasibility
- **Clinical & PK Status:** `0` clinical trials (`clinical_trials_count: 0`, ChEMBL `max_phase: null`). No human or animal PK, `Cmax`, plasma protein binding (`fu`), or clearance data are published for `CHEMBL21908`.
- **Known Bioactivity & Off-Target Liability:**
  - `CHEMBL21908` has one experimental record in ChEMBL (`CHEMBL618007`, PMID `8289184`): **human whole-blood 5-lipoxygenase (`CHEMBL215`) inhibition with `IC50 = 440.0 nM` (`0.44 µM`, `pChEMBL = 6.36`)**.
  - Because `440 nM` was measured in *human whole blood* (already buffered by plasma protein binding), systemic free or total exposures reaching `~0.4–1 µM` will significantly inhibit 5-LOX.
- **Unbound `Cmax / IC50` Feasibility Assessment (Chronic vs Pulse):**
  - As a neutral, lipophilic scaffold (`XLogP 3.9`, `TPSA 40.46 Å²`, `HBD 0`), `CHEMBL21908` carries moderate-to-high predicted plasma protein binding (low `fu`) and potential CYP oxidative liability (N-methyl / benzylic ether sites).
  - **Go/No-Go Quantitative Gate:** Experimental NLRP3 potency must achieve **biochemical `IC50 <= 50–100 nM`** (ideally `<= 20 nM`) and cellular IL-1β `IC50 <= 100 nM` to establish selectivity over 5-LOX (`440 nM` whole-blood IC50) or justify a dual 5-LOX/NLRP3 anti-inflammatory hypothesis.
  - **Regimen Decision:** Neither chronic nor pulse dosing can be parameterized until Tier-1 ADME/PK (`fu,plasma`, kinetic solubility at pH 7.4, mouse/human hepatocyte `CLint`, Caco-2 permeability) and cellular NLRP3 `IC50` are generated to calculate `Cmax,u / IC50`.

---

## 4. Biochemical `IC50 / Ki` Assay Protocol & Wet-Lab Validation Pitch

### A. Primary Biochemical Assay: NLRP3 NACHT ATPase (384-Well ADP-Glo™)
- **Enzyme:** Recombinant human NLRP3 (full-length or NACHT domain, MBP- or His-tagged), optimized to **`1–5 nM` final**.
- **Substrate:** Ultra-pure ATP at **`10–25 µM`** (near/below apparent `Km`; expand to a 6-point ATP matrix `5–200 µM` for `Ki` and mechanism-of-inhibition determination, or Morrison tight-binding fit if `IC50 <= 5 × [E]`).
- **Assay Buffer:** `20 mM Tris-HCl (pH 7.5)`, `50 mM NaCl`, `5 mM MgCl2`, `1 mM DTT`, `0.01% Tween-20` (plus `0.01% Triton X-100` sensitivity check for colloidal aggregation). Final DMSO `<= 1.0%`.
- **Procedure (10 µL reaction in 384-well white plates):**
  1. Dispense `5 µL` recombinant NLRP3 into assay wells.
  2. Acoustic/pin-transfer `CHEMBL21908` (10-point, 3-fold serial dilution from `100 µM` down to `5 nM`, `n = 3`) or controls.
  3. **Pre-incubate `15–30 min`** at RT or `37 °C` to permit slow-onset NACHT pocket engagement.
  4. Add `4–5 µL` ATP in assay buffer to initiate hydrolysis; incubate **`30–60 min` at `37 °C`** within the linear steady-state velocity window.
  5. Stop and detect via **ADP-Glo™** (`10 µL` ADP-Glo Reagent, `40 min` RT, followed by `20 µL` Kinase Detection Reagent, `30–60 min` RT); read luminescence.
- **Controls & QC Gate:**
  - **Reference Inhibitor:** **MCC950** (`0.1 nM–10 µM` 10-point curve on every plate).
  - **Max Signal (0% inhibition):** Enzyme + ATP + DMSO vehicle.
  - **Min Signal (100% inhibition):** Enzyme + ATP + saturating `10 µM` MCC950 (and parallel no-enzyme blank).
  - **Acceptance Criteria:** **`Z'-factor >= 0.5`** (target `0.7–1.0`) and MCC950 `IC50` within historical benchmark.

### B. Essential Counter-Screens & Orthogonal Cascade
1. **Luciferase / Detection Interference Counter-Screen:** Incubate `CHEMBL21908` (up to `100 µM`) with fixed `ADP/ATP` mixture + ADP-Glo detection reagents in the absence of NLRP3 to exclude assay artifacts.
2. **5-LOX Selectivity Counter-Screen:** Profile `CHEMBL21908` in recombinant human 5-LOX biochemical and/or human whole-blood LTB4 assays alongside NLRP3 to quantify selectivity vs its known `440 nM` 5-LOX activity.
3. **Orthogonal Cellular & Pathway-Specificity Assays:**
   - **On-target cellular readout:** LPS-primed human THP-1 / PBMCs + nigericin (`IL-1β` HTRF/ELISA + CellTiter-Glo viability).
   - **Specificity counter-screens:** NLRC4 (flagellin) and AIM2 (`poly(dA:dT)`) inflammasome activation in THP-1 cells to confirm selective NLRP3 inhibition rather than upstream NF-κB or downstream caspase-1 block.