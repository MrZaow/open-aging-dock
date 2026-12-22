## Tier 1 Scientific Audit: MK-0557 (`CHEMBL595573`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

### 1. Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `CHRONIC_DAILY_CANDIDATE` *(safety-compatible with chronic daily oral dosing based on 52-week Phase 3 human trials, but target engagement against EPHX2 is unvalidated)*

---

### 2. Target & Structural Novelty (`EPHX2` / `UniProt:P34913`)
- **Literature Novelty:** Zero PubMed publications link MK-0557 to soluble epoxide hydrolase (`EPHX2`, `CHEMBL2409`, `UniProt:P34913`), and structural similarity to known EPHX2 inhibitors is low (`max_tanimoto = 0.2414`).
- **Docking vs. Molecular Dynamics (MD):**
  - **Docking:** Strong consensus score (`-11.203 kcal/mol`; conf1 `-10.957 kcal/mol`, conf2 `-11.449 kcal/mol`) with `14` total contacts and `3` polar contacts, engaging the human EPHX2 catalytic nucleophile `ASP335_A` alongside pocket residues (`GLN384_A`, `LEU499_A`, `MET339_A`, `MET419_A`, `PHE267_A`, `PHE381_A`, `PRO361_A`, `THR360_A`, `TRP336_A`).
  - **MD Stability Concern:** Explicitly classified as **`MARGINAL_BINDER`** (`md_rmsd_mean_A = 3.539 Å`; `md_interaction_kcal = -22.08 kcal/mol`), indicating significant ligand drift in the binding site during dynamics and no experimental `IC50` or `Ki` against `CHEMBL2409`.

---

### 3. ChEMBL Pharmacology & Off-Target Profile
MK-0557 is a potent, centrally acting, highly selective **Neuropeptide Y receptor type 5 (NPY5R) antagonist** (`PMID:17979781`, `PMID:22445286`):
- **NPY5R (`CHEMBL4561`):** `IC50 = 1.259 nM` (`pChEMBL = 8.90`), `IC50 = 1.3 nM` (`pChEMBL = 8.89`), `Ki = 1.6 nM` (`pChEMBL = 8.80`).
- **NPY5R (`CHEMBL2548`):** `IC50 = 2.1 nM` (`pChEMBL = 8.68`).
- **D(3) Dopamine Receptor (`CHEMBL234`):** `Ki = 3566.15 nM` (`~3.57 µM`, `pChEMBL = 5.45`), representing >2,000-fold selectivity against D3R.
- **Implication for Repurposing:** At any systemic exposure required to engage a putative low-affinity/marginal EPHX2 site, near-complete NPY5R blockade in the CNS and periphery will occur as the dominant primary pharmacology.

---

### 4. Human Pharmacokinetics, Oral Bioavailability & Exposure Gap
- **Physicochemical Properties (PubChem CID `11491176`):** `MW = 406.4 Da`, `XLogP = 2.6`, `RotatableBondCount = 3`, `QED = 0.6719`; CNS-penetrant oral small molecule.
- **Clinical Dose & Target Engagement:** In Phase 2/3 trials (`NCT00092859`, `NCT00092872`, `NCT00533598`, `NCT00533481`), MK-0557 was dosed orally at **1 mg/day**, which achieved near-complete human brain NPY5R occupancy by PET imaging (`PMID:17011500`).
- **Exposure vs. Affinity Gap:** Exact quantitative human absolute oral bioavailability (`%F`), plasma `Cmax`, and unbound plasma fraction (`fu`) are not disclosed in the open peer-reviewed literature (`PMID:17011500`, `PMID:17426325`, `PMID:17712121`). Given the low `1 mg/day` clinical dose calibrated to ~`1.3–1.6 nM` NPY5R potency, unbound plasma `Cmax` is likely in the low-nanomolar range. Without an experimental EPHX2 `IC50`/`Ki` and human unbound `Cmax` data, therapeutic target coverage of `EPHX2` cannot be established.

---

### 5. Clinical Safety & Commercial Availability
- **Human Safety Profile:** Evaluated across 5 completed Phase 2/3 clinical trials (`NCT00092859`, `NCT00092872`, `NCT00533598`, `NCT00533481`, `NCT00482430`), including a 52-week randomized placebo-controlled Phase 3 trial in 1,661 overweight/obese adults (`PMID:17011500`) and a weight-regain maintenance study (`PMID:17426325`). Daily oral dosing at `1 mg/day` was **safe and well-tolerated** with no excess of serious adverse events and no clinically meaningful adverse changes in blood pressure, heart rate, lipids, or metabolic labs. No black-box warnings, hERG, or DILI signals were reported; development was discontinued due to **insufficient clinical weight-loss efficacy** (~1.1–1.6 kg placebo-subtracted difference, `PMID:17011500`).
- **CAS & Availability:** Verified CAS **`328232-95-7`** (alternate PubChem CAS `935765-76-7`). Not an approved or OTC drug; available exclusively as a research reagent (>98% purity) from Cayman Chemical and MedChemExpress.

---

### 6. Recommended Next Steps
1. Perform a biochemical human recombinant `EPHX2` (`UniProt:P34913`) enzymatic inhibition assay (`IC50`/`Ki`) for MK-0557 (`CAS 328232-95-7`).
2. Retrieve or measure human/mammalian oral `%F`, `fu`, and unbound `Cmax` at `>=1 mg/day` to determine whether an `EPHX2` therapeutic window exists above NPY5R saturation without CNS/off-target liabilities.