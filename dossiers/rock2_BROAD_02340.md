## OpenAgingLab Tier 1 Primary Audit: JNJ-38877618 (`rock2_BROAD_02340`)

### 1. Compound Identity & Commercial Status
- **Identifier:** `JNJ-38877618` (also known as `OMO-1`, `BROAD_02340`)
- **Database IDs:** PubChem CID `57654476` | ChEMBL `CHEMBL5095255` | CAS `943540-74-7` | InChIKey `KOAWAWHSMVKCON-UHFFFAOYSA-N`
- **SMILES:** `FC(F)(c1ccc2ncccc2c1)c1nnc2ccc(-c3ccncc3)nn12`
- **Physicochemical Profile (PubChem):** MW `374.3` g/mol, XLogP `2.7`, Rotatable Bonds `3`, QED `0.4794`
- **Commercial / Regulatory Status:** Investigational Phase 1/2 oncology small molecule (originally Janssen Cilag N.V./S.A.; later developed by Octimet Oncology N.V.). **Not FDA/EMA-approved and not available OTC**; sold strictly as a research chemical (CAS `943540-74-7`) by biochemical vendors.

---

### 2. Target Novelty & In Silico Docking vs. Aging Target (`ROCK2`, `CHEMBL2973`)
- **Literature Novelty:** EuropePMC search across `(JNJ-38877618 OR OMO-1)` combined with `ROCK2`, `aging`, `senescence`, or `longevity` yielded **0 true biological hits** (7 raw hits on `OMO-1` were unrelated anthropology/oncology homonym matches). No published evidence links `JNJ-38877618` to `ROCK2` (`CHEMBL2973`) or geroprotection.
- **Structural Novelty & Docking:** Low structural similarity to known `CHEMBL2973` ligands (`max_tanimoto = 0.2206`) with strong predicted binding (`consensus_kcal = -11.138 kcal/mol`; `conf1 = -10.88 kcal/mol`, `conf2 = -11.396 kcal/mol`), `21` total contacts and `2` polar contacts across `ALA102_A`, `ALA119_A`, `ALA231_A`, `ARG100_A`, `ASP232_A`, `GLU105_A`, `GLU140_A`, `GLU170_A`, `GLY101_A`, `GLY104_A`. Molecular dynamics validation has not yet been performed (`md_verdict = null`).

---

### 3. Known Pharmacology & Off-Target Liability
- **Primary Mechanism (`c-Met` & `OCT-2`):** `JNJ-38877618` / `OMO-1` is a potent, selective, orally bioavailable dual inhibitor of the **MET receptor tyrosine kinase (c-Met / HGFR)** and **Organic Cation Transporter 2 (OCT-2)** (`PMID:37260332`, `PMID:33731699`).
- **Preclinical Potency:** Reported enzymatic `IC50 = 2 nM` against wild-type MET (`Kd ~1.2-1.4 nM`) and `IC50 = 3 nM` against M1268T mutant MET. *(Note: Live ChEMBL bioactivity API queries for `CHEMBL5095255` timed out / returned HTTP 500, so ChEMBL-tabulated off-target kinome panels could not be inspected).*
- **Selectivity & Target-Engagement Risk:** There is **no biochemical `ROCK2` `IC50` or `Ki`** confirming physical target engagement. Any systemic exposure required to engage `ROCK2` as an off-target will strongly inhibit `c-Met` (already near-completely suppressed in paired patient tumor biopsies at the 250 mg BID RP2D; `PMID:37260332`) and renal `OCT-2`.

---

### 4. Human Oral Bioavailability (`%F`) & PK vs. Predicted Affinity
- **Oral Exposure (`%F` Unknown):** Orally bioavailable in liquid and capsule formulations in humans (`NCT01964872`, `NCT03138083`), but **absolute human oral bioavailability (`%F`) and plasma protein binding (`fu`) are not published** in `PMID:37260332` (`PMC10712729`).
- **Human Clinical PK (`PMID:37260332`, Phase I oncology patients):**
  - Rapid oral absorption; dose-proportional `AUC(0-8 h)` without drug accumulation on BID dosing.
  - Short elimination half-life (`t1/2 = 2.5-3 h`); median `Tmax = 5-7.8 h` (reflecting the second BID dose taken 4-5 h post-first dose).
  - At the Recommended Phase 2 Dose (**RP2D: 250 mg BID**), total plasma `Cmax = 1,372 ng/mL` (**`3.67 uM`** at MW `374.3` g/mol) and `AUC(0-8 h) = 5,684 h*ng/mL`.
- **Affinity Margin Assessment:** While total clinical `Cmax` (`3.67 uM`) is well above sub-10 nM affinity implied by `-11.138 kcal/mol` docking, **unbound `Cmax,u` cannot be calculated without `fu`**, and true `ROCK2` `IC50`/`Ki` remains unmeasured. Moreover, at `3.67 uM` total `Cmax`, on-target `c-Met` (`IC50 = 2 nM`) and `OCT-2` inhibition are fully active.

---

### 5. Clinical Safety & Trial History
- **`NCT01964872` (COMPLETED, `n = 84` healthy male participants, Janssen):** Single ascending doses (6-1200 mg) and multiple ascending doses (up to 600 mg), including an older healthy male cohort. No renal toxicity was observed in healthy volunteers (`PMID:37260332`).
- **`NCT03138083` (TERMINATED, `n = 40` advanced solid tumor patients, Octimet):** Phase 1/2 study (100-400 mg BID) terminated explicitly for **"strategic reasons (not due to lack of efficacy or safety issues)"** per ClinicalTrials.gov.
- **Safety Signals (`PMID:37260332` / `PMC10712729`):**
  - **Dose-limiting tolerability:** `350 mg BID` and `400 mg BID` were deemed unsuitable for long-term dosing (fatigue, nausea, vomiting, influenza-like symptoms).
  - **AEs at 250 mg BID RP2D:** Frequent GI toxicity (all-grade nausea `57%`, vomiting `43%`, diarrhea `14%`), fatigue, headache, and higher toxicity-driven discontinuation rates than comparator MET TKIs (capmatinib, tepotinib).
  - **OCT-2 / Renal:** Elevated blood creatinine occurred frequently across doses due to competitive `OCT-2` inhibition of tubular creatinine secretion; sensitive injury markers (cystatin C, KIM-1) showed no actual kidney injury on monotherapy (unlike predecessor `JNJ-38877605`, which failed for frank renal toxicity). No peripheral edema was reported.
  - **Missing Chronic Tox Data:** No published human `hERG` `IC50`, long-term (>months) non-oncology safety, DILI, carcinogenicity, or endocrine toxicity datasets are available.

---

### 6. Regimen Fit & Audit Verdict
- **Regimen Fit Classification:** **`INTERMITTENT_PULSE_ONLY`** *(strictly conditional on experimental validation)*.
  - **Not a `CHRONIC_DAILY_CANDIDATE`:** At the established `250 mg BID` clinical dose, high GI AE burden (`57%` nausea / `43%` vomiting), pharmacodynamic `OCT-2` blockade (creatinine/tryptophan perturbation), and potent `2 nM` `c-Met` kinase inhibition preclude chronic daily geroprotective dosing in healthy humans.
  - **Not `REJECTED_CLINICAL_SAFETY`:** Healthy-volunteer Phase 1 (`NCT01964872`) completed without renal injury, and `NCT03138083` was stopped for strategic—not safety—reasons, with no black-box warning or confirmed organ toxicity at `<=250 mg BID`.
- **Overall Audit Verdict (`UNCERTAIN_NEEDS_DATA`):** Requires (1) biochemical `ROCK2` (`CHEMBL2973`) `IC50`/`Ki` and kinome selectivity profiling vs `c-Met`, (2) MD stability verification, and (3) human plasma `fu` and `%F` before considering low-dose intermittent repurposing.