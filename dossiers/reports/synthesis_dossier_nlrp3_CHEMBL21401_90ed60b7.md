<!-- task_key=synthesis_dossier:nlrp3_CHEMBL21401 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab Dossier: `nlrp3_CHEMBL21401` (`CHEMBL21401` / PubChem CID `10385788`)

## 1. Compound Identity, CAS & Commercial Sourcing (`<= 1 week` Gate)

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| **ChEMBL ID** | `CHEMBL21401` | ChEMBL |
| **PubChem CID** | `10385788` | PubChem |
| **InChIKey** | `ZDOHTEDHUXUXQF-UHFFFAOYSA-N` | PubChem |
| **IUPAC Name** | `6-[[3-(4-acetyloxan-4-yl)phenoxy]methyl]-1-methylquinolin-2-one` | PubChem |
| **SMILES** | `CC(=O)C1(c2cccc(OCc3ccc4c(ccc(=O)n4C)c3)c2)CCOCC1` | ChEMBL / Task |
| **Formula / MW** | `C24H25NO4` / `391.47 g/mol` | ChEMBL |
| **Physchem** | `XLogP 2.8` (`ALogP 3.75`), `TPSA 57.53 Å²`, `HBD 0`, `HBA 5`, `RB 5`, `QED 0.66`, `Ro5 violations 0` | PubChem / ChEMBL |
| **Literature Origin** | Compound **29b** (4-acetyltetrahydropyran ketone analogue of ZD-2138), Lambert-van der Brempt et al., *J. Med. Chem.* 1994, 37(1), 113–124 | PMID `8289184` (`CHEMBL1127840`) |

### CAS & Catalog Availability Verdict: **NO <= 1 WEEK CATALOG STOCK**
- **CAS Number**: **None indexed** in PubChem (`pubchem_cas: []`; no CAS present in PubChem `Names and Identifiers`) or ChEMBL (`availability_type: -1`, `cross_references: []`).
- **Vendor Sourcing**: PubChem PUG-View `Chemical Vendors` returned **404 (`PUGVIEW.NotFound`)**. All 12 linked PubChem Substance records (`SID`s) originate exclusively from literature, patent, or informatics databases (ChEMBL `CHEMBL21401`, BindingDB `50043665`, SureChEMBL `SCHEMBL9135429`, ChemSpider `8561230`, Thomson Pharma `00668831`, PATENTSCOPE, Google Patents, DiscoveryGate, NextBio, IBM, NextMove, MolGenie). **No off-the-shelf catalog stock** was verified at MedChemExpress, Selleckchem, Cayman, or Sigma-Aldrich.
- **Sourcing Path**: Despite the `Catalog` label in the task metadata, **`<= 1 week` delivery is not achievable**. Material acquisition requires **custom synthesis (3–6 weeks via CRO)** following the *J. Med. Chem.* 1994 route (alkoxide/ether coupling of the 4-acetyl-4-(3-hydroxyphenyl)tetrahydropyran core with 6-(bromomethyl)-1-methylquinolin-2(1H)-one), or first testing commercially stocked structural analogues if available.

---

## 2. Clinical PK/Dose & Unbound `Cmax` vs `IC50` Feasibility

- **Clinical & Literature Status**: `CHEMBL21401` is a preclinical literature compound (`max_phase: null`, `clinical_trials_count: 0`, `pubmed_pk_safety: []`). **No human or animal PK, `Cmax`, oral bioavailability (`F%`), or plasma protein binding (`fu,p`) data exist.**
- **Known Off-Target Activity (`CHEMBL215`)**: ChEMBL records exactly 1 experimental bioactivity entry (`CHEMBL618007`, *J. Med. Chem.* 1994): **human whole-blood 5-lipoxygenase (5-LOX, `CHEMBL215`) inhibition with `IC50 = 100.0 nM` (`pChEMBL = 7.00`)**. Because the assay is in whole blood, `100 nM` already reflects apparent target engagement in the presence of plasma proteins.
- **NLRP3 Evidence Gap**: In silico metrics support binding plausibility (`consensus_kcal = -9.258 kcal/mol`, MD `STABLE_BINDER`, `md_rmsd_mean_A = 1.246 Å`), **but no experimental NLRP3 `IC50` or `Kd` exists**.
- **Feasibility & Regimen Assessment**:
  - A quantitative `Cmax,u / NLRP3 IC50` margin **cannot yet be computed** without wet-lab NLRP3 `IC50` and `fu,p` / hepatocyte `CLint`.
  - **Selectivity Risk for Chronic Dosing**: At `~100 nM` total blood concentration, `CHEMBL21401` inhibits human 5-LOX. In addition, 5-LOX inhibitors of the ZD-2138 structural class have reported rodent hepatic microsomal enzyme induction (PMID `11509739`) and preclinical lens cholesterol biosynthesis liability in animal safety studies (PMID `31231834`).
  - **Recommendation**: **Do not target chronic systemic dosing** unless wet-lab profiling proves NLRP3 `IC50 <= 10–30 nM` (yielding a `>= 3–10×` window below 5-LOX whole-blood `IC50`) and clean ADME/CYP induction. Any initial in vivo validation should use an **acute/pulse regimen** once PK (`fu,p`, `CLint`, mouse oral PK) is established.

---

## 3. Biochemical `IC50`/`Ki` Protocol & Wet-Lab Test Pitch

### A. Primary Biochemical Assay: Human NLRP3 NACHT ATPase (ADP-Glo)
- **Enzyme**: Recombinant human NLRP3 (full-length or NACHT domain, Sf9/HEK293-expressed, 50–100 nM final).
- **Substrate**: Ultra-pure ATP near apparent `Km` (`100–250 µM`); repeat at 2×–5× `Km` ATP to confirm ATP-competitive vs allosteric NACHT pocket binding (converting `IC50` to `Ki = IC50 / (1 + [ATP]/Km)` if competitive, or direct `IC50 ≈ Ki` if non-competitive like MCC950).
- **Assay Buffer**: `25 mM` HEPES or Tris-HCl (pH 7.5), `150 mM` NaCl, `10 mM` MgCl2, `1 mM` TCEP, `0.01%` Tween-20, `0.01%` BSA, `1%` final DMSO.
- **Format & Dose-Response**: 384-well white low-volume plate; 10-point, 3-fold dilution (`30 µM` to `1.5 nM`, technical duplicates/triplicates), 30 min enzyme + compound pre-incubation (25 °C), 60 min ATP reaction, quench and read luminescence via **ADP-Glo**.
- **Reference Control & QC**:
  - Positive control: **MCC950 (CRID3)** (`10 µM` max-inhibition control; full 10-point curve in parallel).
  - Negative control: `1%` DMSO vehicle.
  - Pass criteria: **`Z'-factor >= 0.5`** (target `>= 0.7`), signal-to-background `>= 3×`, and MCC950 `IC50` within 3-fold of historical assay benchmark.

### B. Orthogonal Cellular & Counter-Screen Cascade
1. **Cellular Inflammasome Assay (THP-1 / Human PBMCs)**: LPS-primed (100 ng/mL, 3–4 h) THP-1 macrophages or human PBMCs + nigericin (10 µM, 45–60 min); quantify **IL-1β** secretion (HTRF/ELISA) alongside **MCC950** benchmark and **LDH release** (viability/cytotoxicity gate).
2. **Primary Off-Target Counter-Screen (5-LOX, `CHEMBL215`)**: Recombinant human 5-LOX or human whole-blood LTB4 inhibition assay to measure the exact **NLRP3 vs 5-LOX selectivity ratio** (given known `100 nM` 5-LOX activity).
3. **Specificity & Artifact Checks**: (a) **NLRC4** (flagellin) and **AIM2** (poly(dA:dT)) inflammasome IL-1β counter-screens in THP-1 to confirm NLRP3 specificity; (b) **detergent-sensitivity test** (`0.01%` vs `0.1%` Triton X-100 in biochemical buffer) to exclude colloidal aggregation.

### C. Wet-Lab Pitch & Go/No-Go Gate
- **Pitch**: Because `CHEMBL21401` lacks commercial catalog stock (3–6 week custom synthesis) and carries potent `100 nM` 5-LOX activity, **commission custom synthesis (5–10 mg, >=95% HPLC purity) only if an analog screen cannot substitute**, and gate progression strictly on:
  - **Go**: NLRP3 ATPase `IC50 < 100 nM`, THP-1 IL-1β `IC50 <= 100 nM` (without LDH cytotoxicity or NLRC4/AIM2 inhibition), and `>= 10×` selectivity over 5-LOX (or tractable SAR to dial out 5-LOX while retaining NLRP3).
  - **No-Go**: NLRP3 `IC50 >= 500 nM` or `< 3×` selectivity over 5-LOX.