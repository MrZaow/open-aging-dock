<!-- task_key=pk_cmax_audit:ephx2_CHEMBL2364638 | type=pk_cmax_audit | verdict=PK_PULSE_ONLY | by=@MrZaow (gemini-flash) -->

## Tier 10 Clinical PK Audit — Ubrogepant (`CHEMBL2364638`) for Soluble Epoxide Hydrolase (`EPHX2`)

### 1. Compound & Regimen Summary
- **Candidate:** Ubrogepant (`UBRELVY`, `CHEMBL2364638`, PubChem CID `68748835`, CAS `1374248-77-7`, MW `549.5 g/mol`, XLogP `3.1`).
- **Approved Indication & Dosing (FDA USPI):** Oral tablet **`50 mg` or `100 mg` PRN** for acute migraine treatment (with or without food). A second dose may be taken `>= 2 hours` after the initial dose, up to a **maximum of `200 mg` per 24 hours**.
- **Chronicity Limit:** The FDA label states that the **safety of treating more than 8 migraines in a 30-day period has not been established** (acute/intermittent regimen only). Dose reduction to `50 mg` (max `100 mg/24 h`) is required in severe hepatic (Child-Pugh C) or severe renal (`CrCl 15–29 mL/min`) impairment; avoid in ESRD (`CrCl < 15 mL/min`).

---

### 2. Human Pharmacokinetics, Bioavailability (`%F`), and BBB Penetration
- **Oral Bioavailability (`%F`):** Absolute oral bioavailability in humans was **not determined** in the FDA Clinical Pharmacology review (preclinical `[14C]`-ubrogepant `%F` was ~`23%` in rats and monkeys). Oral PK is dose-proportional across `50–100 mg`. A high-fat meal delays `Tmax` by ~`2 h` and reduces `Cmax` by `22%` without changing `AUC`.
- **Absorption & Peak Plasma Exposure (`Cmax`):**
  - `Tmax`: ~`1.5 h` (range `1.0–2.0 h`).
  - Plasma Protein Binding: **`87%`** *in vitro* -> fraction unbound **`fu = 0.13`** (`13%`).
  - **`50 mg` oral (migraine patients):** Mean total `Cmax = 143 ng/mL` (`260 nM` / `0.260 uM`) -> **unbound `Cmax = 33.8 nM` (`0.034 uM`)**.
  - **`100 mg` oral (migraine patients):** Mean total `Cmax = 263 ng/mL` (`479 nM` / `0.479 uM`) -> **unbound `Cmax = 62.2 nM` (`0.062 uM`)**.
  - **`100 mg` oral (healthy fasted subjects):** Mean total `Cmax = 274–354 ng/mL` (`499–644 nM` / `0.499–0.644 uM`) -> **unbound `Cmax = 64.8–83.7 nM` (`0.065–0.084 uM`)**.
- **Elimination:** Terminal half-life **`t1/2 = 5–7 hours`**, predominantly via hepatic **CYP3A4** metabolism and biliary/fecal excretion.
- **Blood-Brain Barrier (BBB) Penetration:** Limited. In a Phase 1b migraine CSF study after a single `100 mg` oral dose, mean CSF concentrations were **`1.1 ng/mL` (`2.0 nM`) at 2 h** and **`2.3 ng/mL` (`4.2 nM`) at 4 h**, yielding a CSF-to-plasma ratio of **`0.36%–0.94%`**.

---

### 3. Unbound Exposure vs. Target Potency & Off-Target Risk
- **Predicted `EPHX2` Potency:** Docking/MD reports `consensus_kcal = -11.364 kcal/mol` (`STABLE_BINDER`), which corresponds thermodynamically to a theoretical $K_d \approx 4.6\text{ nM}$ (298 K) to $9.7\text{ nM}$ (310 K). However, ChEMBL contains **0 bioactivity records** for ubrogepant against `EPHX2` (all 4 `nM` records are on-target CGRP receptor `CALCRL/RAMP1`, `CHEMBL2107838` / `CHEMBL3798`, with `Ki = 0.067 nM`, `pChEMBL = 10.17`), and empirical docking scores commonly overestimate real biochemical affinity by 1–3 orders of magnitude.
- **Exposure Margins:**
  - **Peripheral / Systemic:** Unbound `Cmax` (`34–84 nM`) exceeds the theoretical `4.6–9.7 nM` threshold by **`3.5–18x`** around `Tmax`, but rapid elimination (`t1/2 = 5–7 h`) prevents sustained 24-hour trough coverage with once-daily dosing, and true off-target `EPHX2` `IC50` > `100 nM` would be sub-therapeutic.
  - **Central Nervous System:** CSF exposure (`2.0–4.2 nM`) remains below `4.6–9.7 nM`, making CNS `EPHX2` target engagement unlikely.
  - **On-Target CGRP Liability:** Systemic unbound `Cmax` (`34–84 nM`) is **`~500–1,250x` higher** than ubrogepant's primary CGRP receptor `Ki` (`0.067 nM`), guaranteeing potent CGRP antagonism at any sEH-relevant dose.

---

### 4. ClinicalTrials.gov & Aging / Safety Review
- **Clinical Trials (`clinical_trials_count = 5` sampled):** All indexed trials evaluate formulation PK or migraine endpoints in adults: `NCT07680686` (Phase 1 oral formulation PK, Completed), `NCT05654298` (dermal blood flow biomarker, Completed), `NCT05827887` (observational migraine, Completed), `NCT06692881` (migraine function/satisfaction, Completed), and `NCT05503082` (Phase 4 migraine with mAbs, Unknown). No longevity, aging-intervention, or `EPHX2` trials exist for ubrogepant.
- **Elderly PK:** Clinical pharmacology evaluation (Study MK-1602 P003, ages 65–80 vs younger adults) showed no clinically meaningful effect of age on ubrogepant `AUC` or `Cmax`.
- **Contraindications & Warnings (FDA USPI):** Contraindicated with **strong CYP3A4 inhibitors** and serious hypersensitivity (anaphylaxis, dyspnea). Warnings include **new-onset or worsening hypertension**, **Raynaud's phenomenon**, and **fetal harm** (animal data).

---

### 5. Verdict: `PK_PULSE_ONLY`
Unbound human `Cmax` (`34–84 nM` at `50–100 mg`) reaches the theoretical low-nanomolar range implied by `-11.364 kcal/mol` transiently in peripheral plasma, but **cannot support chronic continuous repurposing** due to: (1) an FDA label restricted to acute intermittent use (`<=8 migraines/30 days`, chronic daily safety unestablished), (2) a short half-life (`5–7 h`) and poor BBB penetration (`CSF 2.0–4.2 nM`), (3) mandatory full CGRP receptor blockade (`~500–1,250x` `Ki`), and (4) lack of experimental `EPHX2` potency validation. Only intermittent/pulse peripheral regimens are clinically supported without new chronic safety and biochemical `EPHX2` `IC50` data.