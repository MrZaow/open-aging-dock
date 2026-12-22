# Primary Audit: Upidosin (`CHEMBL278865`) vs. ROCK2 (`CHEMBL2973` / UniProt `O75116`)

## 1. Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` (conditional; currently unsuitable as a `CHRONIC_DAILY_CANDIDATE` due to sub-nanomolar $\alpha_1$-adrenoceptor off-target saturation and missing human PK/ROCK2 potency data).

---

## 2. Compound Identity & Commercial / Regulatory Status
- **Name / Synonyms:** Upidosin (`CHEMBL278865`, PubChem `CID:148842`, `CAS:152735-23-4`); research codes `REC 15/2739`, `SB 216469`, `SB 216469-S`.
- **Structure & Physicochemical Properties:** Flavone-8-carboxamide piperazine (`C31H33N3O4`, MW `511.62` Da, `XLogP` `4.8` / `ALogP` `4.72`, `TPSA` `75.02` Å², `8` rotatable bonds, `QED` `0.3453`, `1` Lipinski violation for MW > 500).
- **Development & Availability:** Advanced to **Phase 2** clinical trials for benign prostatic hyperplasia (BPH) by Recordati / SmithKline Beecham (`max_phase: 2.0`, `withdrawn_flag: false`, `clinical_trials_count: 0` on ClinicalTrials.gov). Development stalled prior to Phase 3/approval; upidosin is **not** an approved prescription drug or OTC supplement and is available only as a research chemical.

---

## 3. Target Novelty & Docking Assessment (ROCK2)
- **PubMed Novelty:** Zero PubMed publications associate upidosin (`REC 15/2739` / `SB 216469`) with **Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`)** or geroscience/aging pathways (`pubmed_novelty: []`).
- **Computational Binding & Scaffold Novelty:** Strong consensus docking score of **`-10.724 kcal/mol`** (`conf1_kcal: -10.79`, `conf2_kcal: -10.659`) with `17` contacts (`2` polar) across residues `ALA102_A, ALA119_A, ALA231_A, ARG100_A, ASP218_A, ASP232_A, GLU105_A, GLY101_A, GLY104_A, GLY99_A`, and low structural similarity to known ROCK2 ligands (`max_tanimoto: 0.2371`).
- **Validation Gap:** No biochemical `IC50`/`Ki` against `ROCK2` exists in ChEMBL, and molecular dynamics validation has not yet been performed (`md_verdict: null`).

---

## 4. Known Pharmacology & Off-Target Liability (ChEMBL & Literature)
Upidosin is a potent, sub-nanomolar to low-nanomolar **$\alpha_1$-adrenergic receptor antagonist** originally designed for uroselectivity (`PMID:9190863`, `PMID:8937710`), with additional potent serotonergic and $\alpha_2$-adrenergic activity (`13` ChEMBL nM records):
- **$\alpha_{1A}$-AR (`CHEMBL229`, `CHEMBL319`):** `Ki = 0.34 nM` (`pChEMBL 9.47`), `Ki = 1.0 nM` (`pChEMBL 9.00`), `IC50 = 2.0 nM` (`pChEMBL 8.70`), `Kd = 3.802 nM`.
- **$\alpha_{1D}$-AR (`CHEMBL223`):** `Ki = 1.5 nM` (`pChEMBL 8.82`) and `2.512 nM` (`pChEMBL 8.60`).
- **$\alpha_{1B}$-AR (`CHEMBL232`, `CHEMBL315`):** `Ki = 3.9 nM` (`pChEMBL 8.41`), `Ki = 31.62 nM`, `IC50 = 24.0 nM`.
- **5-HT1A Receptor (`CHEMBL214`):** `Ki = 5.9 nM` (`pChEMBL 8.23`).
- **$\alpha_2$-AR (`CHEMBL2093864`):** `Ki = 33.3 nM` (`pChEMBL 7.48`).
- **Functional Ex Vivo Potency:** Potent smooth muscle relaxation in rabbit prostate/urethra (`Kb = 2–3 nM`, `PMID:9190863`), rabbit bladder neck (`pKb = 9.3`, `PMID:9579731`), rat vas deferens (`pA2 = 9.5–10.0`), and human prostate (`pA2 = 8.1`, `PMID:8937710`, `PMID:8667184`).

---

## 5. Human Pharmacokinetics, Oral Bioavailability & Plasma Cmax vs. Affinity
- **Oral Dosing Evidence:** Despite ChEMBL flagging `oral: false` (unapproved drug metadata), upidosin was formulated as film-coated oral tablets (`1.5–6.0% w/w`, `PMID:8887715`) and administered orally to healthy elderly men at **`40 mg BID` (`80 mg/day`), `60 mg BID` (`120 mg/day`), and `40 mg TID` (`120 mg/day`) for 7 consecutive days** without inducing CYP3A (`PMID:9663175`).
- **Critical PK Data Gap:** Exact human oral bioavailability (`%F`), gut-liver first-pass extraction, plasma protein binding (`fu`), and unbound plasma `Cmax` at the `40–60 mg` doses are **not publicly disclosed** in PubMed, ChEMBL, or ClinicalTrials.gov.
- **Selectivity Window Risk:** Because upidosin engages human $\alpha_{1A}$-AR at `Ki = 0.34–1.0 nM`, $\alpha_{1D}$-AR at `1.5 nM`, $\alpha_{1B}$-AR at `3.9 nM`, and `5-HT1A` at `5.9 nM`, any systemic unbound `Cmax` reaching double-digit nanomolar concentrations to engage `ROCK2` would heavily saturate vascular/prostatic $\alpha_1$-adrenoceptors and central `5-HT1A` receptors.

---

## 6. Clinical Safety & Next Steps
- **Safety Profile:** No ChEMBL `drug_warning`, black-box warning, DILI signal, or published hERG `IC50` exists (development terminated at Phase 2), and 7-day oral dosing up to `120 mg/day` was tolerated in elderly male volunteers without CYP3A induction (`PMID:9663175`). However, systemic $\alpha_{1B}/\alpha_{1D}$ blockade (`Ki 1.5–3.9 nM`) carries inherent class risks of **orthostatic hypotension** (in vivo hypotensive potency correlates with $\alpha_{1D}$ affinity, `PMID:9190864`), dizziness, syncope, ejaculatory dysfunction, and intraoperative floppy iris syndrome (IFIS), precluding unmitigated chronic daily geroprotective dosing (`CHRONIC_DAILY_CANDIDATE` rejected).
- **Recommended Gatekeeping Actions:**
  1. Run MD simulation (`md_verdict`) on the `ROCK2` (`CHEMBL2973`) docked pose.
  2. Measure experimental `ROCK2` enzymatic `IC50` (and `ROCK1` selectivity) vs. $\alpha_{1A}/\alpha_{1D}$ (`0.34–1.5 nM`) and hERG (`IC50`).
  3. Abandon or restrict to `INTERMITTENT_PULSE_ONLY` unless `ROCK2` potency is $\le 1\text{–}5\text{ nM}$ with verified oral `%F` and acceptable hemodynamic margin.