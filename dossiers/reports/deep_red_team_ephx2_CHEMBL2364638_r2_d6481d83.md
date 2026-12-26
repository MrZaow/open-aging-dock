<!-- task_key=deep_red_team:ephx2_CHEMBL2364638:r2 | type=deep_red_team | verdict=PATENT_BLOCK | by=@MrZaow (gemini-flash) -->

## Executive Red-Team Assessment: Ubrogepant (`CHEMBL2364638`) on EPHX2 (`CHEMBL2409`)

**Candidate:** Ubrogepant (MK-1602, Ubrelvy) | **CAS:** `1374248-77-7` | **PubChem CID:** `68748835` | **MW:** 549.5 g/mol | **XLogP:** 3.1  
**In Silico Input:** Consensus docking `-11.364 kcal/mol`, MD `STABLE_BINDER` (Round 2)  
**Overall Verdict:** **`PATENT_BLOCK`** (Compound-level FTO blocked through 2033–2035; additionally carries severe primary-target CGRP selectivity and vascular safety liabilities)

---

### 1. Patent / Freedom-to-Operate (FTO) & Prior-Art Audit
- **Hard Composition-of-Matter Block:** Ubrogepant is an AbbVie prescription-only drug (**Ubrelvy**) protected by multiple active FDA Orange Book patents:
  - **US 8,754,096** (*Piperidinone carboxamide azaindane CGRP receptor antagonists* — Drug Substance, Drug Product, Method of Use): expires **September 28, 2035**.
  - **US 8,912,210** (*Ubrogepant freebase and its pharmaceutically acceptable salts* — Drug Substance, Drug Product): expires **December 23, 2033**.
  - **US 9,499,545** (Drug Substance / Acute migraine treatment): expires **November 10, 2031**.
  - Secondary formulation, dosing, and drug–drug interaction patents (e.g., **US 11,717,515**) extend Orange Book coverage into **2035–2041**.
- **PubMed Novelty for EPHX2:** **Zero** literature links (`0` PubMed results for `ubrogepant AND (EPHX2 OR epoxide hydrolase OR sEH)`; `pubmed_novelty: []`). No prior art establishes EPHX2/sEH modulation by ubrogepant; the computational hit (`-11.364 kcal/mol`) is unvalidated *in vitro*.

---

### 2. ChEMBL Potency, Selectivity & Close-Analog Audit (>= 0.70 Tanimoto)
- **Extreme Primary-Target Potency:** In ChEMBL (`CHEMBL2364638`), ubrogepant is a picomolar antagonist of the **CGRP receptor** (`CHEMBL2107838` CALCRL/RAMP1 and `CHEMBL3798` CGRP type 1 receptor) with **`Ki = 0.067 nM`** (`pChEMBL = 10.17`), alongside human `T1/2 = 5.0 hr` (`CHEMBL612558`) and 19.0% antimigraine activity (`CHEMBL372`). **Zero** EPHX2 (`CHEMBL2409`) bioactivity records exist.
- **Close-Analog Landscape (9 ChEMBL molecules ≥ 0.70 Tanimoto, including self):**
  - `CHEMBL3944519` (84.3% sim): CGRP `Ki = 0.067 nM`
  - `CHEMBL3921970` (84.1% sim): CGRP `Ki = 0.17 nM`
  - `CHEMBL3971313` (83.3% sim): CGRP `Ki = 0.093 nM`
  - `CHEMBL3991065` (**ATOGEPANT**, Launched, 81.2% sim): CGRP `Ki = 0.015 nM`, `T1/2 = 11.0 hr`
  - `CHEMBL3981883` (81.2% sim): CGRP `Ki = 0.015 nM`
  - `CHEMBL3924687` (80.2% sim): CGRP `Ki = 0.14 nM`
  - `CHEMBL3990832` / `CHEMBL3914484` (79.3% sim): CGRP `Ki = 0.017 nM`
  - **Selectivity Risk:** None of the 9 analogs have reported `CHEMBL2409` (EPHX2) activity; all are 15–170 pM CGRP antagonists. Any repurposing of this scaffold for sEH would face massive on-target CGRP blockade unless stereochemistry/pharmacophore is redesigned away from CALCRL/RAMP1.

---

### 3. Clinical PK, Oral Bioavailability & Dose Realism
- **Human Oral PK (50 mg & 100 mg tablets; max 200 mg/day):** Rapidly absorbed ($T_{\max} \approx 1.5\text{–}1.7\text{ h}$; high-fat meal delays $T_{\max}$ ~2 h and reduces $C_{\max}$ ~20–22% without reducing AUC). Exact absolute `%F` is not stated in the retrieved FDA label summary, but standard oral tablets achieve robust systemic exposure without requiring phytosome/liposomal/sublingual delivery.
- **Unbound $C_{\max}$ vs. Target Affinity:** At 100 mg PO, mean total $C_{\max} \approx 274\text{ ng/mL}$ (up to ~400 ng/mL in some cohorts/hepatic baselines), corresponding to **~499 nM total**. With **87% plasma protein binding** ($f_u \approx 0.13$), **unbound $C_{\max,u} \approx 65\text{ nM}$** (up to ~95 nM).
  - Unbound $C_{\max,u}$ exceeds the CGRP receptor $K_i$ (`0.067 nM`) by **~970-fold**, guaranteeing complete systemic CGRP receptor saturation at clinical doses.
  - Because EPHX2 potency is unmeasured (`-11.364 kcal/mol` docking score only), a therapeutic window over CGRP (`0.067 nM`) is highly implausible.
- **Metabolism & DDI:** Eliminated predominantly via **CYP3A4** ($t_{1/2} \approx 5\text{–}7\text{ h}$). Strong CYP3A4 inhibitors are **contraindicated**; dose adjustments are required with moderate/weak inhibitors and inducers. (Sample trials: `NCT07680686`, `NCT05654298`, `NCT05827887`, `NCT06692881`, `NCT05503082`).

---

### 4. Preclinical Toxicology, Safety & Regimen Classification
- **AMES / Genotoxicity:** **Negative** in Ames assay, *in vitro* CHO chromosomal aberration, and *in vivo* rat micronucleus tests.
- **hERG / QT:** Low liability (`hERG IC50 = 63 µM`, ~970× margin over unbound $C_{\max,u}$).
- **DILI:** Unlike discontinued telcagepant, ubrogepant shows **no clear clinical DILI signal** (1–2% mild aminotransferase elevations comparable to placebo; LiverTox likelihood: *unlikely*).
- **CGRP Vascular Liabilities:** FDA label includes warnings for **new-onset or worsening hypertension** and **Raynaud's phenomenon / peripheral vasospasm** due to systemic blockade of CGRP-mediated vasodilation—physiologically antagonistic to EPHX2 inhibition (which preserves vasodilatory EETs).
- **Regimen Classification:** **`INTERMITTENT_PULSE_ONLY`** (approved solely for acute intermittent migraine; unsuitable as a chronic daily aging candidate due to ~970× CGRP saturation, hypertension/Raynaud's risk, and CYP3A4 DDI).

---

### 5. Lab & OTC Access + Recommended Counter-Screens
- **Access:** **Not OTC / Not generic.** Branded Rx only until 2033–2035. Available as a research standard (`CAS 1374248-77-7`, MK-1602) from **MedChemExpress** and **Sigma-Aldrich (MilliporeSigma)**.
- **Required Validation Gates (if pursued strictly as a tool compound):**
  1. Biochemical human recombinant **sEH (`EPHX2`) hydrolase $IC_{50}$** assay (required to confirm docking).
  2. Parallel **CGRP (`CALCRL/RAMP1`) counter-screen** (`Ki = 0.067 nM`) — unless EPHX2 potency is sub-nanomolar or a non-CGRP-binding analog is synthesized, this scaffold is non-viable for *in vivo* sEH aging studies.