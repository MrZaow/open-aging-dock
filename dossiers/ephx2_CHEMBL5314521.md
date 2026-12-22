## Tier 1 Primary Audit: IMDATIFAN (`CHEMBL5314521`) for Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(not suitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`)*

---

### 1. Compound Identity & Commercial / CAS Verification
- **Name / Synonyms:** Imdatifan, NKT2152, HS-10516, HIF-2α-IN-7
- **Identifiers:** `CHEMBL5314521` | PubChem `CID:155214362` | CAS **`2511247-29-1`** (verified)
- **Physicochemical Properties (PubChem):** MW `385.3`, `XLogP = 3.4`, rotatable bonds `2`, `QED = 0.7536`
- **Commercial / Regulatory Status:** Investigational Phase 2 oncology drug (NiKang Therapeutics; `max_phase = 2.0` in ChEMBL). **Not FDA-approved and not available OTC**; commercially sold strictly as a **research-use-only** reagent (e.g., MedChemExpress `HY-148264`, MedKoo).

---

### 2. Target Novelty & In Silico Binding vs. EPHX2 (`CHEMBL2409`)
- **Docking Summary:** Consensus score **`-11.219 kcal/mol`** (`conf1: -11.233`, `conf2: -11.204`), `max_tanimoto = 0.1948` (structurally distinct from known sEH inhibitors), `11` contacts (`9` polar) involving `ASP335_A`, `TYR383_A`, `ASP496_A`, `TRP525_A`, `PHE267_A`, `PRO268_A`, `LEU408_A`, `MET419_A`, `PHE497_A`, and `LEU499_A`.
- **PubMed Novelty:** Automated NCBI `esearch` returned HTTP 500, and targeted literature search confirmed **zero published studies** linking imdatifan / NKT2152 / CAS `2511247-29-1` to `EPHX2` or soluble epoxide hydrolase (`sEH`).

---

### 3. ChEMBL Pharmacology & On-Target / Off-Target Dominance
- **Primary Mechanism (Clinical Oncology):** Selective, potent small-molecule **HIF-2α inhibitor** that disrupts the HIF-2α/HIF-1β transcription complex in VHL-deficient clear cell renal cell carcinoma (ccRCC) (`PMID:42445002`, `PMID:43104112`).
- **ChEMBL Bioactivity (`CHEMBL5314521`):** The only quantitative entries (`n = 2`) are for `CHEMBL1783` (Vascular endothelial growth factor A, long form) with **`EC50 = 6.0 nM`** (`pChEMBL = 8.22`), reflecting potent nanomolar suppression of HIF-2α-driven VEGF-A transcription.
- **Implication for Repurposing:** Any hypothetical micromolar/sub-micromolar EPHX2 engagement would be completely overshadowed by single-digit nanomolar on-target HIF-2α blockade (`EC50 = 6.0 nM`).

---

### 4. Human Oral Bioavailability, PK & Exposure vs. Affinity
- **Oral Bioavailability (`%F`) & `Cmax`:** NKT2152 is **orally bioavailable** in humans (`PMID:43104112`, `PMID:42445002`; ChEMBL's `oral: False` flag reflects uncurated metadata). Exact human absolute `%F` and unbound plasma `Cmax` are not disclosed in public abstracts, though preclinical species demonstrated favorable oral exposure, dose-linear PK, and high brain penetration (`PMID:42445002`).
- **Elimination Half-Life & Dosing:** In the Phase 1/2 trial (`NCT05119335`), NKT2152 exhibits **low clearance and an exceptionally prolonged human terminal half-life (`t1/2 ≈ 38 days`)** (`PMID:42445002`), requiring loading-and-maintenance schedules (e.g., `200 mg` QD loading for 14–28 days followed by `50 mg` QD maintenance).
- **PK Consequence:** Because `t1/2 ≈ 38 days`, even infrequent or intermittent dosing produces **continuous multi-month systemic target suppression**, making a clean `INTERMITTENT_PULSE_ONLY` washout regimen pharmacologically impossible.

---

### 5. Clinical Safety Profile & Regimen Fit Assessment
- **Human Trial Safety (`NCT05119335`, `PMID:43104112`):** Across 60 Phase 1 dose-escalation and 40 Phase 2 expansion patients with advanced ccRCC, NKT2152 caused **sustained erythropoietin (EPO) suppression** as a direct PD consequence of HIF-2α inhibition.
- **Observed Toxicities:**
  - **Most common AEs:** **Anemia, fatigue, and hypoxia** (`PMID:43104112`), along with nausea, dizziness, peripheral edema, and dyspnea (~92% any-grade TEAE rate reported in trial cohorts; Grade 3 anemia observed).
  - **Dose-Limiting Toxicities (DLTs):** **Fatigue and hypoxia** (reported in 200 mg loading regimens).
  - **Class Risk:** Systemic HIF-2α blockade carries severe on-target hematologic (EPO-depletion anemia), hypoxic, and developmental/teratogenic risks acceptable only in metastatic oncology.
- **Conclusion:** Despite strong docking to EPHX2 (`-11.219 kcal/mol`) and structural novelty (`Tanimoto 0.1948`), imdatifan is a potent (`EC50 = 6.0 nM`) HIF-2α inhibitor with an ultra-long `~38-day` human half-life that induces chronic EPO suppression, anemia, and hypoxia. It is **rejected for clinical safety** in aging/geroprotective applications.