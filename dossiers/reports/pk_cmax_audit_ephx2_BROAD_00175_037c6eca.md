<!-- task_key=pk_cmax_audit:ephx2_BROAD_00175 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Tier 10 Clinical Pharmacokinetics Audit: Acefylline (`ephx2_BROAD_00175`)

**Verdict:** `PK_LOW_EXPOSURE`  
**Candidate:** Acefylline (theophylline-7-acetic acid) | **CID:** `69550` | **CAS:** `652-37-9` | **ChEMBL:** `CHEMBL70246` | **MW:** `238.20 g/mol`  
**Target:** Soluble epoxide hydrolase (`sEH` / `EPHX2`) | **Consensus Docking:** `-7.252 kcal/mol` (`md_verdict: null`)

---

### 1. Dosing Regimen & Oral Bioavailability (`%F`)
* **Regulatory & Formulation Status:** Marketed outside the US (`Launched`, ChEMBL max phase 4) as acefylline, acefylline piperazine (`CHEMBL2106660`), and co-salts/complexes such as acebrophylline (ambroxol acefyllinate, `CHEMBL4297663`). No FDA or EMA centralized label exists.
* **Human Oral Dosing:** Historical bronchodilator regimens used `350 mg` oral tablets/syrup (PMID `388714`) and `1.0 g` single oral PK doses (PMID `7248481`); modern acebrophylline regimens administer `100 mg BID` (PMID `4075364`, `8725993`) or `200 mg` single oral doses.
* **Oral Bioavailability (`%F`):** **1% to 2%** apparent bioavailability in humans after a single `1.0 g` oral dose (Sved et al., 1981, PMID `7248481`). Oral acefylline is **not** converted to free theophylline in humans (PMID `7248481`, `388714`), and rat `14C`-acephyllinate studies confirm minimal GI absorption with predominantly fecal excretion (PMID `6714267`).
* **Elimination:** Rapidly cleared with a short plasma half-life (`t1/2 = 1.0–2.4 h`; PMID `7248481`).

---

### 2. Human Plasma `Cmax`, Protein Binding (`fu`), & BBB Penetration
* **Total & Unbound `Cmax`:**
  * In a double-blind crossover study of `350 mg` oral tablets/syrup in 13 asthmatic patients and healthy volunteers, serum theophylline-7-acetic acid and theophylline were **undetectable** (PMID `388714`).
  * Following a `200 mg` oral dose of acebrophylline, reported mean plasma `Cmax` of theophylline-7-acetic acid is **`~0.008 µg/mL` (`8 ng/mL`)** at `~1 h`, corresponding to **`~33.6 nM` (`0.034 µM`)** total plasma concentration (`MW 238.20`).
  * **Plasma Protein Binding (`fu`):** Exact human `fu` for acefylline is **not established** in PubMed/regulatory literature (parent theophylline is ~40% bound, `fu ~ 0.60`). Because `fu ≤ 1.0`, **unbound `Cmax` is `≤ ~33.6 nM`** (and effectively undetectable at standard `350 mg` free-acid tablet/syrup dosing).
* **BBB Penetration:** No human CSF/brain PK measurements are available. Physicochemical properties strongly disfavor passive BBB transit: **`XLogP = -0.8`** (PubChem; ChEMBL `alogp = -1.48`), **`PSA = 99.12 Å²`** (`> 90 Å²` CNS threshold), and an ionizable N7-acetic acid carboxylate at physiological pH 7.4 (`Kp,uu << 1` expected).

---

### 3. Target Potency (`EPHX2`) Comparison & ClinicalTrials.gov
* **Target Engagement Gap:** ChEMBL (`CHEMBL70246`) lists **no `EPHX2` / sEH bioactivity data**; documented activities are weak (`Adenosine A2b Ki = 27,600 nM`; HTS/SARS-CoV-2 assays `> 19.9–39.8 µM`). With a moderate docking score (`-7.252 kcal/mol`) and no confirmed sub-micromolar potency, an unbound oral `Cmax` of `≤ ~34 nM` (and `t1/2 = 1.0–2.4 h`) is **~30- to >1,000-fold below** plausible micromolar target inhibition, and poor BBB permeability precludes CNS sEH coverage.
* **Safety Context:** Oral acebrophylline (`100 mg BID × 14 days`) was generally tolerated in COPD patients (3/30 reported mild epigastric pain; PMID `8725993`), likely reflecting minimal systemic absorption. However, high-dose IV infusion in guinea pigs decreased dynamic lung compliance, increased pulmonary resistance, and caused fatalities (PMID `7325766`), making parenteral dose escalation unsafe.
* **ClinicalTrials.gov:** **0 registered trials** for `acefylline` or `theophylline-7-acetic acid` (including zero aging/age-related trials).

---

### 4. Conclusion
Acefylline fails oral pharmacokinetic feasibility due to **1–2% oral bioavailability**, **rapid clearance (`t1/2 1.0–2.4 h`)**, **undetectable to low-nanomolar (`≤ 33.6 nM`) unbound `Cmax`**, and **poor predicted BBB permeability** (`PK_LOW_EXPOSURE`).