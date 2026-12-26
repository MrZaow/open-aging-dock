<!-- task_key=synthesis_dossier:cd38_CHEMBL59397 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Tier 7 Synthesis Dossier: `CHEMBL59397` for Human CD38 (`CHEMBL4660`)

**Candidate:** `CHEMBL59397` (PubChem `CID 14969530`, BindingDB `BDBM50045159`, SureChEMBL `SCHEMBL27302473`)  
**IUPAC:** `4-[4-(2-oxo-3,4-dihydroquinolin-1-yl)piperidine-1-carbonyl]benzamide`  
**InChIKey:** `DKQSFOJXTNEPGS-UHFFFAOYSA-N`  
**SMILES:** `NC(=O)c1ccc(C(=O)N2CCC(N3C(=O)CCc4ccccc43)CC2)cc1`  
**Target:** ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 / CD38 (`CHEMBL4660`)  
**In Silico Profile:** Consensus docking `-10.579 kcal/mol` | MD verdict: `STABLE_BINDER` (mean RMSD `2.114 Å`)  
**Physicochemical Properties (ChEMBL / PubChem):** Formula `C22H23N3O3`, MW `377.44`, XLogP `1.8` (ALogP `2.37`), TPSA `83.71 Å²`, HBD `1`, HBA `3`, Rotatable bonds `3`, Ro5 violations `0`, QED `0.89`

---

## 1. CAS Number & Commercial Vendor Sourcing (<= 1 Week Delivery Check)

- **CAS Status:** **Unregistered / Not found.** PubChem (`pubchem_cas: []`) and ChEMBL cross-references list no CAS Registry Number. Synonyms are limited to `CHEMBL59397`, `SCHEMBL27302473`, `BDBM50045159`, and the IUPAC name.
- **Commercial Stock Availability:** **No verified off-the-shelf vendor stock (<= 1 week delivery not met).**
  - PubChem `Chemical Vendors` (`pug_view`) returned `404 PUGVIEW.NotFound` (no `Chemical Vendors` section on `CID 14969530`).
  - UniChem lookup for `DKQSFOJXTNEPGS-UHFFFAOYSA-N` confirms indexing in only 4 non-vendor databases: ChEMBL (`CHEMBL59397`), SureChEMBL (`27302473`), PubChem (`14969530`), and BindingDB (`50045159`), with **zero listings** in ZINC, Enamine stock, MolPort, eMolecules, MedChemExpress, Selleckchem, Cayman, or Sigma-Aldrich.
- **Actionable Sourcing Path:**
  1. Run a structure/SMILES quote against on-demand synthesis catalogs (e.g., Enamine REAL / WuXi LabNetwork) for the exact structure.
  2. **1-Step Custom Synthesis Route (2–4 weeks typical CRO turnaround):** Standard amide coupling (HATU/DIPEA or EDC/HOBt) of `1-(piperidin-4-yl)-3,4-dihydroquinolin-2(1H)-one` with `4-carbamoylbenzoic acid` (terephthalamic acid) directly yields the target benzamide.
  3. **Alternative Fast-Track Option:** If strict <= 1 week delivery is required prior to custom synthesis, screen commercially stocked close 1-(piperidin-4-yl)-3,4-dihydroquinolin-2(1H)-one benzamide analogs from the `CHEMBL1126733` series that carry verified CAS numbers.

---

## 2. Clinical PK, Dose & Unbound `Cmax` vs `IC50` Feasibility

- **Clinical & Literature Footprint:** `clinical_trials_count = 0` (`max_phase = null`, `availability_type = -1`). The sole ChEMBL bioactivity document (`CHEMBL1126733`; PMID `8393113`, DOI `10.1021/jm00066a010`, *J. Med. Chem.* 1993) reports only in vitro rat liver `[3H]`-arginine vasopressin displacement assays:
  - **Vasopressin V1a receptor (`CHEMBL2868`, `CHEMBL821118`):** `IC50 = 11,000.0 nM` (`pChEMBL = 4.96`)
  - **Vasopressin V2 receptor (`CHEMBL3766`, `CHEMBL817092`):** `IC50 > 100,000.0 nM`
- **PK / Unbound `Cmax` Feasibility Assessment:**
  - **Current Data Gap:** Neither human/rodent PK (`Cmax`, `fu`, `t1/2`, oral bioavailability `%F`) nor experimental CD38 `IC50` has been measured; therefore, the therapeutic `Cmax,u / IC50` ratio is currently undetermined.
  - **Developability & Selectivity Window:** The physicochemical profile (`MW 377.44`, `XLogP 1.8`, `TPSA 83.71 Å²`, `0` Ro5 violations, `QED 0.89`) supports oral absorption and low-to-moderate plasma protein binding (`fu` favorable compared to lipophilic scaffolds). However, because `CHEMBL59397` has documented **V1a off-target activity at `11 µM`**, viable translational dosing requires **CD38 `IC50 <= 100–500 nM`** (>= 20–100× selectivity over V1a).
  - **Regimen Implications (Chronic vs Pulse):**
    - *Chronic daily dosing (NAD+-sparing / inflammaging):* Demands sustained `Cmin,u >= IC50` and `Cmax,u << 11 µM` (target `Cmax,u / V1a IC50 < 0.1`, i.e., `Cmax,u < 1.1 µM`), requiring sub-micromolar CD38 potency and low metabolic clearance.
    - *Pulse dosing:* Could tolerate higher transient peaks (`Cmax,u` briefly 3–10× CD38 `IC50`), but still requires CD38 `IC50 < 500 nM` to avoid V1a-mediated hemodynamic effects.
  - **Pre-PK Gate:** Do not initiate rodent PK until biochemical CD38 `IC50 < 1 µM` is confirmed, followed by mouse/human liver microsome stability (`t1/2`) and plasma protein binding (`fu`).

---

## 3. Biochemical `IC50` / `Ki` Wet-Lab Assay Protocol & Translational Pitch

### Assay Setup (Fluorescence Kinetic Dual-Readout)
- **Enzyme:** Recombinant human CD38 extracellular domain (`CHEMBL4660`), titrated to linear initial-velocity ($V_0$) conditions (typically `0.5–10 ng/µL`).
- **Substrates:**
  - *NAD+ Glycohydrolase readout:* $\varepsilon$-NAD ($1,N^6$-etheno-$\mathrm{NAD}^+$, `200–500 µM` or near $K_m$), monitoring $\varepsilon$-ADPR fluorescence (`Ex 300–320 nm / Em 410 nm`).
  - *ADP-Ribosyl Cyclase readout:* $\mathrm{NGD}^+$ (`100–200 µM`), monitoring cGDPR fluorescence (`Ex 300–330 nm / Em 410 nm`).
- **Assay Buffer & Plates:** `40–50 mM` Tris-HCl or PBS (`pH 7.4`) supplemented with `0.001%–0.01%` BSA or detergent (Tween-20 or Brij-35) in 96- or 384-well white, low-binding, opaque-bottom microplates (`40–100 µL` final volume; final DMSO <= `1%`).
- **Reference Control & QC:**
  - *Positive control (100% activity):* Enzyme + substrate + DMSO vehicle.
  - *Negative control (0% activity / 100% inhibition):* Reference reversible uncompetitive small-molecule CD38 inhibitor **78c** (`50 nM – 1 µM` final) and no-enzyme blank wells.
  - *Assay Acceptance Gate:* Plate $Z' \ge 0.6$, calculated as $Z' = 1 - \frac{3(\sigma_{\max} + \sigma_{\min})}{|\mu_{\max} - \mu_{\min}|}$.

### Execution, `IC50` / `Ki` Determination & Counter-Screens
1. **Primary Dose-Response:** Test `CHEMBL59397` across a 10-point 3-fold serial dilution (`100 µM` to `5 nM`, `n=2–3` technical replicates) alongside a matched `78c` control curve. Pre-incubate compound with rhCD38 for `15–30 min` at `25°C`, initiate with substrate, and read kinetically every `1–2 min` for `30–60 min`. Fit normalized initial velocities ($V_0$) with 4-parameter logistic regression to obtain `IC50`.
2. **Mechanism & `Ki` Follow-up (Go Gate: `IC50 < 5 µM`):** Vary $\varepsilon$-NAD across `0.25×–4× Km` at 5 inhibitor concentrations (`0.25×–4× IC50`) to resolve competitive vs uncompetitive/mixed $K_i$; compare `0 min` vs `30 min` pre-incubation to check slow-binding kinetics.
3. **Counter-Screens:**
   - *Artifact & Aggregation:* Fluorescence quenching check (`CHEMBL59397` + $\varepsilon$-ADPR/cGDPR without enzyme) and detergent-shift test (`0.01%` vs `0.05%` Tween-20).
   - *Selectivity Panel:* Human Vasopressin V1a (`CHEMBL2868`) functional/binding assay (validating margin over the `11 µM` rat V1a hit) plus NADase/ADP-ribosyltransferase off-targets (e.g., SARM1, PARP1).

### Wet-Lab Validation Pitch
`CHEMBL59397` offers an attractive, drug-like starting scaffold (`MW 377.44`, `XLogP 1.8`, `QED 0.89`) with top-tier consensus docking (`-10.579 kcal/mol`) and MD stability (`2.114 Å`) on CD38 (`CHEMBL4660`), paired with only weak known V1a affinity (`11 µM`). While off-the-shelf `<= 1 week` catalog stock is currently unavailable (no CAS or commercial vendor listing), a rapid 1-step amide synthesis unlocks a low-cost (`Z' >= 0.6`) $\varepsilon$-NAD / $\mathrm{NGD}^+$ biochemical screen benchmarked directly against `78c`. Confirming CD38 `IC50 <= 500 nM` would establish a clear >= 20× selectivity window over V1a and justify Tier 8 microsome stability and rodent PK profiling.