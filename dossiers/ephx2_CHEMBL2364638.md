## Tier 1 Repurposing Audit: UBROGEPANT (`CHEMBL2364638`) -> Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

### 1. Verdict & Executive Summary
- **Overall Verdict:** `PROMISING_NOVEL`
- **Regimen Classification:** `INTERMITTENT_PULSE_ONLY`
- **Rationale:** Ubrogepant (Ubrelvy; CAS `1374248-77-7`, PubChem CID `68748835`) is an FDA-launched oral small-molecule CGRP receptor antagonist with **zero published literature** linking it to soluble epoxide hydrolase (`EPHX2` / `CHEMBL2409`). It exhibits strong predicted catalytic-site binding (`-11.364 kcal/mol`; predicted $K_d \approx 4.6\text{ nM}$), stable MD behavior (`STABLE_BINDER`, mean RMSD `1.017 Å`, interaction energy `-43.38 kcal/mol`), and clinically achievable unbound human plasma $C_{\max}$ (`33.8–64.8 nM` at `50–100 mg` PO) exceeding the predicted target affinity. However, potent primary CGRP receptor blockade (`Ki = 0.067 nM`), CYP3A4 interaction sensitivity, Rx-only cost, and acute-only FDA labeling restrict repurposing consideration to `INTERMITTENT_PULSE_ONLY` pending biochemical `EPHX2` `IC50`/`Ki` validation.

---

### 2. PubMed Novelty & Computational Target Engagement
- **PubMed Novelty:** `0` PubMed records associate ubrogepant with `EPHX2` or `soluble epoxide hydrolase` (pre-fetched `pubmed_novelty: []` and live PubMed E-utilities search confirmed `0` PMIDs). Structurally, ubrogepant (`MW 549.5 g/mol`, `XLogP 3.1`, `QED 0.5184`) is chemically distinct from canonical urea/amide sEH inhibitors (`max_tanimoto = 0.1863`).
- **Docking & Molecular Dynamics (`CHEMBL2409`):**
  - **Consensus Score:** `-11.364 kcal/mol` (`conf1: -11.525 kcal/mol`, `conf2: -11.203 kcal/mol`), corresponding to an estimated $K_d \approx 4.6\text{ nM}$ at `298 K`.
  - **Pocket Contacts:** `17` total contacts (`5` polar) directly engaging `EPHX2` epoxide-hydrolase active-site/catalytic residues: `ASP335_A`, `ASP496_A`, `GLN384_A`, `PHE267_A`, `PHE381_A`, `MET339_A`, `MET419_A`, `LEU408_A`, `LEU428_A`, `LEU499_A`.
  - **MD Stability:** `STABLE_BINDER` (`md_rmsd_mean_A = 1.017 Å`, `md_interaction_kcal = -43.38 kcal/mol`).

---

### 3. ChEMBL Pharmacology & Off-Target Selectivity
- **Curated ChEMBL Bioactivity (`chembl_total_nM_records: 4`):**
  - `CHEMBL2107838` (Calcitonin-gene-related peptide receptor, `CALCRL/RAMP1`): `Ki = 0.067 nM` (`pChEMBL = 10.17`)
  - `CHEMBL3798` (Calcitonin gene-related peptide type 1 receptor): `Ki = 0.067 nM` (`pChEMBL = 10.17`)
- **Selectivity Risk:** Ubrogepant binds the CGRP receptor at `0.067 nM`, roughly **~70-fold tighter** than its docking-predicted affinity for `EPHX2` (`~4.6 nM`). Any systemic exposure sufficient to engage `EPHX2` will simultaneously produce near-complete CGRP receptor antagonism. No experimental `EPHX2` (`CHEMBL2409`) `IC50` or `Ki` values currently exist.

---

### 4. Oral Bioavailability, Human PK & Dose Realism
- **Absorption & Formulation (`PMID:42212509`, FDA Ubrelvy Label):** Rapid oral absorption ($T_{\max} \approx 1.5\text{ h}$, range ~`1.0–1.9 h`) with dose-proportional PK across `40–400 mg` (`PMID:42212509`; formulation PK also studied in `NCT07680686`). A high-fat meal delays $T_{\max}$ by ~`2 h` and reduces $C_{\max}$ by `20–22%` without altering total AUC (may be taken with or without food). While exact absolute oral bioavailability (`%F`) is not explicitly stated in the FDA label summary, systemic oral exposure is robust without requiring liposomal, phytosome, or sublingual reformulation.
- **Metabolism & Distribution (`PMID:41562504`, FDA Label):** Eliminated predominantly via hepatic **CYP3A4** metabolism (`PMID:41562504` human `[14C]`-ubrogepant mass balance), with extensive tissue distribution ($V/F \approx 350\text{ L}$) and plasma protein binding of `~87%` (unbound fraction $f_u \approx 0.13$).
- **Clinical Unbound $C_{\max}$ vs. Predicted Affinity:**
  - **`50 mg` PO (migraine patients):** Mean total $C_{\max} \approx 143\text{ ng/mL}$ (`~260 nM`) $\rightarrow$ **unbound $C_{\max,u} \approx 33.8\text{ nM}$** (`~7.3×` above predicted $K_d \approx 4.6\text{ nM}$).
  - **`100 mg` PO (migraine patients / healthy):** Mean total $C_{\max} \approx 263\text{–}274\text{ ng/mL}$ (`~479–499 nM`) $\rightarrow$ **unbound $C_{\max,u} \approx 62.2\text{–}64.8\text{ nM}$** (`~13.5–14.1×` above predicted $K_d$).
  - Standard clinical doses (`50–100 mg` PO, max `200 mg/24 h`) therefore achieve realistic unbound plasma concentrations if wet-lab `EPHX2` potency matches docking.

---

### 5. Clinical Safety & Regimen Fit (`INTERMITTENT_PULSE_ONLY`)
- **Safety Profile:** No FDA black-box warning; no prominent clinical hepatotoxicity/DILI signal (rare transient transaminase elevations in trials) and no hERG/cytotoxicity black-box flag (`PMID:42212509`, `PMID:42265882`, `PMID:41357877`).
- **Key FDA Label Contraindications & Warnings:**
  - **Contraindicated** with strong **CYP3A4 inhibitors** (e.g., ketoconazole, itraconazole, clarithromycin) and in patients with serious hypersensitivity (anaphylaxis, dyspnea, rash).
  - **Drug Interactions & Hepatic Adjustment:** Avoid strong CYP3A4 inducers; cap dose at `50 mg` (`100 mg/24 h` max) in severe hepatic impairment (Child-Pugh C).
  - **Vascular Adverse Effects:** Label/post-marketing warnings include new-onset or worsening **hypertension** and **Raynaud's phenomenon** associated with CGRP-pathway blockade.
- **Regimen Justification:** Classified as `INTERMITTENT_PULSE_ONLY` (not `CHRONIC_DAILY_CANDIDATE`) because ubrogepant is approved strictly for acute intermittent migraine dosing (`NCT05827887`, `NCT06692881`, `NCT05503082`, `NCT05654298`), carries CYP3A4 interaction liability, and chronic daily high-dose exposure causes continuous CGRP antagonism (`Ki = 0.067 nM`) with potential vascular hypertension/Raynaud's risk.

---

### 6. Lab & OTC Access
- **CAS Number:** `1374248-77-7` (verified).
- **Clinical / OTC Access:** Prescription-only brand medication (**Ubrelvy**); **not available OTC** and **no generic** exists. Cash retail pricing is high (~`$1,100–$1,400+` per ~10-tablet pack; ~`$110–$145/tablet`).
- **Commercial Lab Supply:** Readily available for non-clinical research/biochemical validation from **Sigma-Aldrich**, **MedChemExpress**, and **Cayman Chemical** (typically ~`$100–$200+` per small mg analytical/reagent vial).

### 7. Recommended Next Step
1. Run cell-free human recombinant `EPHX2` (`CHEMBL2409`) hydrolase `IC50`/`Ki` assay using research-grade ubrogepant (`CAS 1374248-77-7`) to confirm whether in silico catalytic-site binding (`-11.364 kcal/mol`) translates to sub-`50 nM` biochemical inhibition.