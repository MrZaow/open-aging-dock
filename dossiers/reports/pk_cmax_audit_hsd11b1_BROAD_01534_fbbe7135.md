<!-- task_key=pk_cmax_audit:hsd11b1_BROAD_01534 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

## Clinical PK & Exposure Audit: Drospirenone (`BROAD_01534` / `CHEMBL1509`) vs. 11β-HSD1

### 1. Clinical Dosing, Bioavailability & PK Parameters
Per FDA-approved prescribing information (**Slynd** 4 mg drospirenone-only; **Yasmin** 3 mg drospirenone / 0.03 mg ethinyl estradiol; **Angeliq** 0.25–0.5 mg drospirenone / 0.5–1 mg estradiol; MW `366.5 g/mol`, CAS `67392-87-4`):

* **Typical Oral Dosing:** `4 mg/day` monotherapy (Slynd), `3 mg/day` in combined oral contraceptives (Yasmin/Yaz), or `0.25–0.5 mg/day` in postmenopausal hormone therapy (Angeliq). PK is dose-proportional across `1–10 mg` single doses.
* **Oral Bioavailability (`%F`):** `~76%` from a single-entity tablet (FDA Yasmin label; literature range `66–85%`). Food slows absorption rate (`Cmax` −40% in Yasmin) without altering extent of absorption.
* **Protein Binding (`fu`) & Distribution:** `95–97%` bound to serum albumin (`fu = 0.03–0.05`, Yasmin label `~97%`, `fu ≈ 0.03`), with no binding to SHBG or CBG. Apparent volume of distribution `Vd ≈ 4 L/kg`; terminal half-life `t1/2 ≈ 30–32.5 h`. Metabolized extensively via lactone ring opening, 4,5-dihydrodrospirenone-3-sulfate formation (inactive metabolites), and CYP3A4 oxidation.
* **Peak Plasma Exposure (`Cmax`, MW `366.5 g/mol`):**
  * **Slynd (`4 mg` DRSP-only):** Single-dose `Cmax ≈ 27 ng/mL` (`73.7 nM` total; **`2.21–3.68 nM` unbound** at `fu = 0.03–0.05`, `Tmax 2–6 h`). Steady-state (day 10, `1.5–2×` accumulation) `Cmax,ss ≈ 41 ng/mL` (`111.9 nM` total; **`3.36–5.59 nM` unbound**).
  * **Yasmin (`3 mg` DRSP + `0.03 mg` EE):** Day 1 `Cmax = 36.9 ng/mL` (`100.7 nM` total; **`3.02–5.03 nM` unbound**). Cycle 1 Day 21 steady-state `Cmax,ss = 87.5 ng/mL` (`238.7 nM` total; **`7.16–11.94 nM` unbound**; Cycles 6–13 `78.7–84.2 ng/mL`, `Tmax 1.6–1.8 h`).
* **BBB Penetration:** No human CSF `Cmax` is reported in FDA labels. As a small (`366.5 Da`), rigid (`0` rotatable bonds), lipophilic (`XLogP 3.5`) steroid with `Vd ≈ 4 L/kg`, drospirenone crosses the blood–brain barrier in preclinical rodent studies (distributing to cortex/hippocampus) and acts centrally on the HPG axis to suppress ovulation.

---

### 2. Unbound Cmax vs. Predicted 11β-HSD1 Potency & Trials
* **Target Potency Gap:** Consensus docking against `11β-HSD1` (`-13.696 kcal/mol`) predicts a favorable steroid-pocket fit, and *in silico* repurposing screens have flagged drospirenone as a putative `11β-HSD1` binder. However, **ChEMBL (`CHEMBL1509`) contains zero confirmed experimental `11β-HSD1` `IC50` assays**; verified experimental potencies are on **Progesterone Receptor (`CHEMBL208`, `IC50 = 43.3 nM`)** and **Mineralocorticoid Receptor (`CHEMBL3507`)**. Even if an unoptimized off-target `11β-HSD1` `IC50` were `~50–500 nM`, clinical unbound `Cmax,ss` (`3.36–5.59 nM` monotherapy; `7.16–11.94 nM` with EE) yields `Cmax,u / IC50 ≪ 1`, while fully engaging endocrine steroid receptors.
* **Aging / Bone / Vascular Trials:** ClinicalTrials.gov records postmenopausal and bone studies of drospirenone combinations—e.g., `NCT05303636` (bone mineral density), `NCT00640224` (insulin resistance/PCOS/bone), `NCT00102141` and `NCT00420342` (postmenopausal blood pressure/sodium sensitivity with Angeliq), and `NCT01432028` (menopausal hormone therapy pharmacogenetics)—but **no trials targeting `11β-HSD1` inhibition or non-hormonal geroprotection**.

---

### 3. Safety & Repurposing Verdict: `PK_SAFETY_BLOCK`
Repurposing drospirenone for chronic `11β-HSD1` inhibition in aging populations is **blocked by severe endocrine, hyperkalemic, and Boxed Warning liabilities** that also preclude dose escalation:
1. **FDA Boxed Warnings:** Postmenopausal **Angeliq** carries a Boxed Warning for **pulmonary embolism, DVT, stroke, myocardial infarction, probable dementia (WHI ages 50–79), breast cancer, and endometrial cancer**; **Yasmin** carries a thrombotic cardiovascular Boxed Warning (see also `PMID:42965049`).
2. **Hyperkalemia & Renal Contraindications:** As a spironolactone-derived antimineralocorticoid, **Slynd** is **contraindicated in renal impairment, adrenal insufficiency, hepatic impairment, and progestin-sensitive cancers**, and requires potassium monitoring with ACE inhibitors, ARBs, NSAIDs, and potassium-sparing diuretics—medications and comorbidities highly prevalent in older adults.
3. **On-Target Endocrine Suppression:** Chronic dosing exerts potent progestogenic and antiandrogenic effects (including testosterone suppression, `PMID:43152802`), unsuitable for broad aging/metabolic repurposing in men or older adults.