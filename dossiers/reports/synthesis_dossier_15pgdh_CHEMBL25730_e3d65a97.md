<!-- task_key=synthesis_dossier:15pgdh_CHEMBL25730 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Tier 7 Synthesis & Translational Dossier: `15pgdh_CHEMBL25730`

## 1. Candidate Identity & Computational Profile
| Field | Verified Value |
| :--- | :--- |
| **Candidate / Target** | `15pgdh_CHEMBL25730` → 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15pgdh`) |
| **ChEMBL / PubChem / DB IDs** | `CHEMBL25730` · PubChem CID `10021240` · `SCHEMBL7856718` · `BDBM50034468` |
| **IUPAC Name** | `4-(benzylamino)-N-(3,4-dimethyl-1,2-oxazol-5-yl)benzenesulfonamide` |
| **InChIKey** | `HADQVLLXWGMTEP-UHFFFAOYSA-N` |
| **SMILES** | `Cc1noc(NS(=O)(=O)c2ccc(NCc3ccccc3)cc2)c1C` |
| **Physicochemical (PubChem / ChEMBL)** | `C18H19N3O3S` · MW `357.44` · `XLogP 3.2` (`ALogP 3.70`) · `TPSA 92.6 Å²` · HBD `2` / HBA `6` · RotBonds `6` · `0` Ro5 violations · `QED 0.70` |
| **In Silico 15-PGDH Score** | Consensus docking `-9.782 kcal/mol` · MD verdict `STABLE_BINDER` · Mean RMSD `2.821 Å` |

---

## 2. CAS Verification & Commercial Sourcing Assessment (Deliverable 1)
* **CAS Number Status:** **No CAS Registry Number assigned or indexed** (`pubchem_cas: []`; PubChem Synonyms list and ChEMBL contain no CAS RN).
* **Catalog Availability Gap (<= 1 Week Delivery Not Met):**
  * Querying PubChem `Chemical Vendors` (PUG-View 404 `NotFound`) and UniChem cross-references (`src_id` 1 ChEMBL, 15 SureChEMBL, 22 PubChem, 31 BindingDB only) confirms **zero active off-the-shelf vendor listings** (absent from MedChemExpress, Selleckchem, Cayman, Sigma-Aldrich, Enamine, MolPort, and ZINC).
  * **Sourcing Action:** Although tagged `phase: "Catalog"` in the queue, `CHEMBL25730` requires **custom synthesis / on-demand synthesis** (typical CRO lead time **2–4 weeks**, not <= 1 week).
  * **Synthetic Accessibility:** High—straightforward **1-step reductive amination** of commercially stocked `4-amino-N-(3,4-dimethylisoxazol-5-yl)benzenesulfonamide` (sulfisoxazole) with benzaldehyde (e.g., `NaBH(OAc)3` or `NaBH3CN` / AcOH), or sulfonylation of 3,4-dimethylisoxazol-5-amine with 4-(benzylamino)benzenesulfonyl chloride. Request >= 95% HPLC purity, `1H NMR`, and `LC-MS` CoA.

---

## 3. Clinical PK/Dose, Off-Target Risk & Unbound Cmax vs IC50 Feasibility (Deliverable 2)
* **Human Clinical & PK Status:** `CHEMBL25730` has `max_phase = None`, `clinical_trials_count = 0`, and **zero PubMed PK/safety records** (`pubmed_pk_safety: []`). **No human dose, plasma protein binding (`fu`), or `Cmax,u` data exist.**
* **Literature Provenance & Off-Target Liability:**
  * Originated in 1994–1995 endothelin receptor antagonist SAR publications (`PMID: 8308857`, `DOI: 10.1021/jm00029a001`, doc `CHEMBL1127313`; `PMID: 7731020`, `DOI: 10.1021/jm00008a013`, doc `CHEMBL1128709`).
  * Measured ChEMBL bioactivity: **Endothelin-1 receptor** (`CHEMBL4566` / `CHEMBL252`, rat VSM-A10 `[125I]ET-1` binding) `IC50 = 9,800 nM` (`9.8 µM`, `pChEMBL = 5.01`); rabbit carotid artery ring functional antagonism `Kb = 100,000 nM` (`100 µM`, `CHEMBL374`).
* **Translational Feasibility Gate (Chronic vs. Pulse Regimen):**
  * Acidic *N*-(3,4-dimethylisoxazol-5-yl)benzenesulfonamides typically exhibit moderate-to-high plasma protein binding (`fu` often `0.01–0.10`), requiring low nanomolar target potency to achieve `Cmax,u / IC50 >= 1–3x`.
  * **Pulse vs. Chronic:** 15-PGDH inhibition for tissue repair/geroprotection favors an **intermittent/pulse regimen** over chronic dosing to avoid sustained systemic `PGE2` elevation. Even for pulse dosing, `CHEMBL25730` must achieve **15-PGDH `IC50 <= 100–300 nM`** (ideally `< 50 nM`) in wet-lab testing to provide both an attainable `Cmax,u` and a **>= 30–100x selectivity margin** over its `9.8 µM` Endothelin-1 receptor activity. If measured 15-PGDH `IC50 >= 1 µM`, the compound is not viable without SAR optimization.

---

## 4. Biochemical 15-PGDH IC50 / Ki Assay Protocol & Wet-Lab Pitch (Deliverable 3)
### A. Primary Fluorometric NADH Assay (384- or 96-Well Format)
* **Enzyme & Buffer:** `5 nM` recombinant human 15-PGDH in `50 mM Tris-HCl (pH 7.5)`, `0.01% Tween-20` at `25°C`.
* **Cofactor & Substrate:** `150 µM NAD+` (pre-incubated with enzyme and compound) and `25 µM PGE2` (added to initiate reaction).
* **Reference Inhibitor (Positive Control):** **SW033291** (PubChem CID `3337839`, CAS `459147-39-8`; reported fluorescence `IC50 ~ 1.5–1.6 nM`, `Ki ~ 0.1 nM`). Test in 2-fold serial dilutions (`2,500 nM` to `0.15 nM`).
* **Test Compound Titration:** `CHEMBL25730` 12-point 3-fold serial dilution from `100 µM` down to `~0.5 nM` (final DMSO `<= 0.5–1%`, matched across all wells).
* **Readout & Kinetics:** Continuous fluorescence monitoring of **NADH** formation (`Ex = 340 nm` / `Em = 485 nm`) every `30 s` for `3 min` immediately after `PGE2` addition (e.g., EnVision plate reader); fit initial linear slopes (`dF/dt`) via 4-parameter sigmoidal dose-response in GraphPad Prism.
* **Assay QC Target:** Verify **Z'-factor >= 0.6** (robust NADH fluorometric 15-PGDH assays typically reach `0.6–0.7+`) using DMSO vehicle (100% activity) vs. `1 µM` SW033291 (0% activity).

### B. Mechanism (`Ki`) & Essential Counter-Screens
1. **Optical Interference / Quench Control (Critical):** 4-(benzylamino)benzenesulfonamides absorb/fluoresce near `340 nm`. Run enzyme-free `CHEMBL25730` + `NADH` (`0–25 µM`) fluorescence controls to correct inner-filter or autofluorescence artifacts.
2. **Aggregation Counter-Screen:** Repeat IC50 at `0.05% Tween-20` or `+0.1 mg/mL BSA` to exclude non-specific colloidal inhibition.
3. **Ki & Mode of Inhibition:** If `IC50 < 5 µM`, titrate `PGE2` (`2–100 µM`) and `NAD+` (`25–400 µM`) across 5 inhibitor concentrations (`0`, `0.5x`, `1x`, `2x`, `4x IC50`) and confirm `15-keto-PGE2` product suppression by orthogonal `LC-MS/MS` (immune to optical interference).
4. **Go/No-Go Decision:** Advance to mouse PK/microsomal stability and `ETA` counter-screen only if orthogonal `15-PGDH IC50 <= 300 nM` (`>= 30x` window vs. `9.8 µM` ET-1 binding).