<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01534 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: Drospirenone (`BROAD_01534`) vs. NLRP3

**Candidate:** Drospirenone (`BROAD_01534` | PubChem CID: `68873` | CAS: `67392-87-4` | ChEMBL: `CHEMBL1509`)  
**Target:** NACHT, LRR and PYD domains-containing protein 3 (`nlrp3`)  
**Computational Score:** Consensus docking `-9.432 kcal/mol` (`md_verdict: null`)  
**Verdict:** `PK_LOW_EXPOSURE`

---

## 1. Human Dosing Regimen & Oral Bioavailability (`%F`)

Drospirenone (DRSP) is an FDA/EMA-approved synthetic 4th-generation progestin (spironolactone analog; MW `366.5 g/mol`, XLogP `3.5`, `0` rotatable bonds) administered orally once daily across multiple approved indications:
- **Contraception (Combined Oral Contraceptives, e.g., Yasmin / Yaz):** **3 mg/day** DRSP (+ 0.03 mg or 0.02 mg ethinyl estradiol).
- **Contraception (Progestin-Only Pill, e.g., Slynd):** **4 mg/day** DRSP (24/4-day cycle).
- **Postmenopausal Hormone Replacement Therapy (e.g., Angeliq):** **0.25–0.5 mg/day** DRSP (+ 0.5–1 mg estradiol).
- **Absolute Oral Bioavailability (`%F`):** **76% to 85%** per FDA prescribing information and EMA SmPCs.

---

## 2. Human Peak Plasma `Cmax` (Total & Unbound), `t1/2`, and BBB Penetration

- **Total Plasma `Cmax` (MW `366.5 g/mol`):**
  - **Yasmin (3 mg QD, FDA label):** Cycle Day 1 mean `Cmax` = **36.9 ng/mL** (**100.7 nM**, `Tmax` 1.7 h, `AUC0-24h` 288 ng·h/mL); Cycle Day 21 steady-state mean `Cmax` = **87.5 ng/mL** (**238.7 nM** / **0.239 µM**, `Tmax` 1.7 h, `AUC0-24h` 827 ng·h/mL), reflecting ~2–3× accumulation.
  - **Slynd (4 mg QD, FDA label):** Single-dose `Cmax` ≈ **27 ng/mL** (**73.7 nM**, `Tmax` 2–6 h); steady-state (achieved in 8–10 days) `Cmax` ≈ **41–42 ng/mL** (**111.9–114.6 nM**).
- **Plasma Protein Binding & Unbound Fraction (`fu`):** **95% to 97%** bound primarily to serum albumin (no binding to SHBG or CBG; `fu` unchanged upon multiple dosing), giving **`fu = 0.03–0.05`**.
- **Unbound Plasma `Cmax`:**
  - Single 3 mg dose (`100.7 nM`): **3.0–5.0 nM**
  - Steady-state 4 mg Slynd (`111.9–114.6 nM`): **3.4–5.7 nM**
  - Steady-state 3 mg Yasmin (`238.7 nM`): **7.2–11.9 nM** (`0.0072–0.0119 µM`)
  - **Overall clinical steady-state unbound `Cmax`:** **3.4–11.9 nM** (`0.003–0.012 µM`).
- **Terminal Half-Life (`t1/2`):** **30 to 38 hours** (Yasmin Day 21 mean `t1/2` = **30.9 h**).
- **Blood-Brain Barrier (BBB) Penetration:** As a small lipophilic steroid (MW `366.5`, XLogP `3.5`), drospirenone crosses the BBB and exhibits central neuroendocrine/cognitive modulation in preclinical and clinical studies, though quantitative human CSF/brain `Kp,uu` values are not reported on FDA/EMA labels.

---

## 3. Target Potency Comparison, Off-Target Liabilities, and ClinicalTrials.gov

- **Target Potency Gap:** No experimental biochemical or cellular `IC50`/`Kd` against NLRP3 (`nlrp3`) exists in PubMed or ChEMBL (`CHEMBL1509`); support is limited to the unvalidated docking score (`-9.432 kcal/mol`). Unoptimized repurposed hits typically require high-nanomolar to low-micromolar unbound exposure (`0.1–10 µM`), which is **10× to >1,000× higher** than drospirenone's steady-state unbound `Cmax` (**3.4–11.9 nM**).
- **Primary Endocrine Potency & Safety Constraints Preventing Dose Escalation:** Drospirenone already saturates or engages its primary nuclear receptors at clinical free concentrations:
  - **Progesterone Receptor (`CHEMBL208`):** agonist `IC50 ≈ 2 nM`
  - **Mineralocorticoid Receptor (`CHEMBL1994`):** antagonist `Ki ≈ 24 nM` (3 mg DRSP has antimineralocorticoid activity comparable to ~25 mg spironolactone).
  - Consequently, supratherapeutic dosing to achieve higher unbound concentrations is precluded by **hyperkalemia risk** (contraindicated in renal impairment, adrenal insufficiency, and hepatic impairment; interacts with ACEi/ARBs/NSAIDs) and **thromboembolic/cardiovascular risks** (venous/arterial thromboembolism contraindications; boxed warning for estrogen-containing combinations in smokers >35 years old), which are especially limiting in older/aging populations.
- **ClinicalTrials.gov Audit:**
  - Pre-fetched trial sample (`5` records) covers contraception, DDI, and metabolic/bone studies (`NCT00413062`, `NCT00640224`, `NCT04256200`, `NCT07340190`, `NCT07656792`).
  - Age-related/postmenopausal trials in ClinicalTrials.gov evaluate DRSP+estradiol HRT for climacteric symptoms, endothelial function, and safety surveillance (`NCT01109979`, `NCT00214903`, `NCT02384408`, `NCT00522873`). **Zero trials** investigate drospirenone for NLRP3 inhibition, inflammaging, or neurodegenerative disease.

---

## 4. Conclusion

**Verdict: `PK_LOW_EXPOSURE`**  
Although drospirenone has high oral bioavailability (`76–85%`) and a long half-life (`30–38 h`), extensive albumin binding (`95–97%`) restricts steady-state unbound plasma `Cmax` to **3.4–11.9 nM** at approved `3–4 mg/day` regimens. Without experimental NLRP3 inhibition data and with potent `2–24 nM` PR/MR engagement (plus hyperkalemia and VTE liabilities in aging cohorts) blocking dose escalation, systemic free exposure is insufficient to support NLRP3 repurposing.