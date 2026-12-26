<!-- task_key=pk_cmax_audit:rock2_BROAD_03802 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Tier 10 Clinical PK Audit: Rolapitant (`BROAD_03802`) for ROCK2

**Candidate:** Rolapitant (`PubChem CID: 10311306`, `CAS: 552292-08-7`, `ChEMBL: CHEMBL3707331` / `CHEMBL3707330`)  
**Target:** Rho-associated protein kinase 2 (`ROCK2`)  
**Pre-Audit Computational Metrics:** `consensus_kcal = -10.599 kcal/mol`, `md_verdict = STABLE_BINDER`  
**Audit Verdict:** **`PK_LOW_EXPOSURE`**

---

### 1. Human Dosing & Verified FDA/EMA Pharmacokinetics (Varubi)

Per FDA prescribing information and EMA assessment data for oral **Varubi (rolapitant)**:

| Parameter | Verified Value | Notes / Source Basis |
| :--- | :--- | :--- |
| **Approved Clinical Dose** | **180 mg PO** single dose | Administered prior to chemotherapy at **≥ 2-week (≥14-day) intervals**; no food effect |
| **Oral Bioavailability (`%F`)** | **~100%** | Extensive oral absorption with minimal first-pass metabolism; dose-proportional (4.5–180 mg) |
| **Total Plasma `Cmax`** | **968 ng/mL** (`%CV 28%`) | Mean fasting `Cmax` at median `Tmax ≈ 4 h` (`MW 500.5 g/mol` → **`1,934 nM`** / **`1.934 µM`**) |
| **Plasma Protein Binding / `fu`** | **99.8% bound** (`fu = 0.002`) | Extensive binding limits circulating free drug |
| **Unbound Plasma `Cmax,u`** | **`3.87 nM`** (`0.00387 µM`) | Calculated as `1,934 nM × 0.002` (`~1.94 ng/mL`) |
| **Elimination Half-Life (`t1/2`)** | **169–183 hours** (~7 days) | `Vd/F ≈ 460 L` (healthy) / `387 L` (cancer patients) |
| **BBB / CNS Penetration** | **High (PET-confirmed)** | `>90%` cortical & `73%` striatal NK1R occupancy at 120 h post-180 mg (`plasma >348 ng/mL`) |

---

### 2. Unbound Exposure vs. Target Potency (ROCK2 vs. NK1R)

* **On-Target Benchmark (NK1R):** In ChEMBL (`CHEMBL3707331`), rolapitant potently inhibits its primary target, the Substance-P / NK1 receptor, with `Ki = 0.66 nM`. An unbound `Cmax,u` of **`3.87 nM`** yields `Cmax,u / Ki ≈ 5.9`, fully consistent with `>90%` central NK1R engagement in human PET studies.
* **Predicted Off-Target (ROCK2):** No experimental ROCK2 bioactivity (`IC50`, `Ki`, or `Kd`) exists for rolapitant in ChEMBL (`CHEMBL3707331`). Structurally, rolapitant is a spirocyclic NK1R antagonist rather than a canonical hinge-binding kinase scaffold. Even treating `consensus_kcal = -10.599 kcal/mol` literally as a thermodynamic $\Delta G$ yields a theoretical $K_d \approx 16.8\text{ nM}$ (298 K) to $33.7\text{ nM}$ (310 K). Peak unbound human plasma concentration (**`3.87 nM`**) sits **~4.3–8.7× below** this optimistic docking-derived $K_d$ (implying <10–19% peak receptor occupancy even without docking error) and orders of magnitude below typical unvalidated off-target kinase potencies (`>100 nM–1 µM`).
* **Brain Unbound Caveat:** Although rolapitant readily crosses the BBB and accumulates in tissue (`Vd/F ≈ 460 L`), brain interstitial free concentration at steady equilibrium cannot substantially exceed plasma unbound concentration (`~3.87 nM`) in the absence of active influx transport.

---

### 3. ClinicalTrials.gov & Chronic Dosing Safety Constraints

* **ClinicalTrials.gov Audit (5 registered trials, 0 aging/ROCK2 trials):**
  * `NCT01500226` (Phase 3, Completed) — CINV in moderately emetogenic chemotherapy
  * `NCT00506545` (Phase 2, Completed) — Chronic cough of unknown cause
  * `NCT00539721` (Phase 2, Completed) — Postoperative nausea and vomiting (PONV)
  * `NCT03960151` (Phase 2, Withdrawn) — Multiday cisplatin CINV with olanzapine
  * `NCT07442890` (NA, Not Yet Recruiting) — Chemoradiotherapy-induced nausea/vomiting cohort in lung cancer
  * None evaluate aging, senescence, longevity, or ROCK2-mediated indications.
* **Chronic / Escalation Blockers:** Even if higher doses were considered to push `Cmax,u` toward double-digit nanomolar levels, the FDA label enforces **≥ 2-week intervals** between 180 mg doses because of the ~7-day `t1/2` and **moderate CYP2D6 inhibition persisting ≥ 28 days** post-dose (contraindicated with narrow-therapeutic-index CYP2D6 substrates such as thioridazine and pimozide due to QT prolongation / Torsades de Pointes risk).

---

### 4. Conclusion

Verdict: **`PK_LOW_EXPOSURE`**. Despite `~100%` oral bioavailability, high total `Cmax` (`1,934 nM`), and confirmed BBB penetration, **99.8% plasma protein binding (`fu = 0.002`) caps human unbound `Cmax` at `3.87 nM`** at the maximum labeled 180 mg dose—insufficient for credible ROCK2 engagement (`-10.599 kcal/mol` → theoretical $K_d \approx 17–34\text{ nM}$, no verified ROCK2 assay activity), while ~7-day `t1/2` and ≥28-day CYP2D6 inhibition preclude chronic daily dosing or safe dose escalation.