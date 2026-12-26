<!-- task_key=pk_cmax_audit:cd38_BROAD_03271 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

## Tier 10 Clinical Pharmacokinetics Audit: Pazopanib (`BROAD_03271`) vs. CD38

**Candidate:** Pazopanib (`cd38_BROAD_03271`) | **PubChem CID:** `10113978` | **CAS:** `444731-52-6` (free base), `790713-33-6` (HCl) | **MW:** `437.5 g/mol` | **XLogP:** `3.1` | **Phase:** Launched (Votrient)  
**Target:** `cd38` — ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (CD38) | **In Silico:** `consensus_kcal = -10.505 kcal/mol` (`STABLE_BINDER`)  
**Verdict:** `PK_SAFETY_BLOCK`

---

### 1. Human Dosing Regimen & Oral Bioavailability (`%F`)
* **Approved Clinical Regimen (FDA Votrient Label):** **800 mg orally once daily** without food (at least 1 hour before or 2 hours after a meal) for advanced renal cell carcinoma (RCC) and soft tissue sarcoma (STS). In moderate hepatic impairment, the maximum tolerated dose drops to **200 mg once daily**.
* **Oral Bioavailability (`%F`):** Approximately **21% (range 14%–39%)**. Absorption is solubility-limited and saturates above 800 mg/day (no consistent increase in AUC or $C_{max}$ at higher doses).
* **Food & Formulation Effects:** Administration with a low-fat (~5% fat) or high-fat (~50% fat) meal increases systemic AUC and $C_{max}$ by **~2-fold**. Gastric acid-reducing agents (e.g., esomeprazole) decrease AUC and $C_{max}$ by **~40%**.
* **Metabolism & Elimination:** Primarily metabolized by **CYP3A4** (minor CYP1A2, CYP2C8) and excreted via feces (**<4%** renal elimination). Mean terminal half-life ($t_{1/2}$) is **30.9–31 hours**.

---

### 2. Peak Plasma Concentration ($C_{max}$), Unbound Exposure, & BBB Penetration
| PK Parameter | Value (800 mg QD Fasted) | Source / Notes |
| :--- | :--- | :--- |
| **Total $C_{max}$** | **58.1 µg/mL** (**132.8 µM** / 132,800 nM) | FDA Label (`AUC` = 1,037 µg·h/mL; `Tmax` = 2–4 h; Table 7 median steady-state $C_{max}$ = 52 µg/mL [range 17–86]) |
| **Plasma Protein Binding** | **>99%** (FDA label) / **>99.9%** ($f_u \approx 0.011\%$) | Concentration-independent (10–100 µg/mL); primarily bound to human serum albumin |
| **Unbound $C_{max,u}$ (Label Upper Bound)** | **< 1.33 µM** (< 1,328 nM) | Conservative limit assuming $f_u < 0.01$ |
| **Unbound $C_{max,u}$ (Published $f_u$)** | **~14.6 nM** (0.0146 µM) to **132.8 nM** | Using $f_u = 0.011\%$ (0.00011) vs. $0.1\%$ (0.001) |
| **BBB Penetration** | **Poor / Efflux-Limited** | Active substrate for **P-gp (ABCB1)** and **BCRP (ABCG2)**; intact BBB restricts CSF/brain parenchymal entry |

* Preclinical transport studies confirm that dual P-gp and BCRP efflux actively clears pazopanib from brain endothelial cells; brain accumulation increases ~2–5-fold only when co-administered with dual P-gp/BCRP inhibitors (e.g., elacridar).

---

### 3. Exposure vs. Target Potency & ClinicalTrials.gov Review
* **Target Potency Comparison:** There is **no experimentally validated biochemical IC50 or Ki** for pazopanib against CD38 in ChEMBL or PubMed. While computational docking/MD indicates `STABLE_BINDER` (`-10.505 kcal/mol`), pazopanib is a potent canonical multi-TKI (VEGFR-1/2/3, PDGFR-$\alpha$/$\beta$, FGFR-1/3, c-Kit) with low-nanomolar on-target kinase IC50s. At the estimated free plasma $C_{max}$ (~14.6 nM at $f_u = 0.011\%$), systemic exposure already drives potent VEGFR pathway inhibition and trough-dependent hypertension, leaving essentially no therapeutic window to engage an unvalidated off-target like CD38—especially in the CNS where P-gp/BCRP efflux limits unbound brain exposure.
* **ClinicalTrials.gov & Literature Audit:**
  * **No CD38 or systemic aging/senescence trials:** Zero trials evaluate pazopanib for CD38 inhibition, NAD+ preservation, or systemic geroprotection. (Pre-fetched `PMID: 39000399` is an oncology case report).
  * **Elderly / Frail Oncology Trials:** `NCT01861951` (Phase 2, elderly STS, COMPLETED), `NCT02300545` (Phase 2, STS non-chemo candidates, COMPLETED), `NCT05949424` (Phase 4 OPTI-DOSE in older adults, UNKNOWN), and `NCT01642017` (Phase 1 PK in frail elderly patients per SIOG criteria, **TERMINATED**). Other oncology trials include `NCT01498458` (Phase 1, COMPLETED), `NCT03200717` (Phase 2, COMPLETED), and `NCT01446809` (COMPLETED).
  * **Age-Related Ocular Trials (Topical Only):** Eye-drop formulations were tested in healthy adults/elderly (`NCT00463320`, `NCT01072214`, `NCT00659555`, Phase 1, COMPLETED) and neovascular AMD (`NCT00612456`, Phase 2, COMPLETED) to achieve local ocular delivery while avoiding systemic toxicity.

---

### 4. Safety & Verdict Rationale (`PK_SAFETY_BLOCK`)
* **FDA Boxed Warning:** **Severe and fatal hepatotoxicity** observed in clinical trials, requiring baseline and frequent hepatic transaminase/bilirubin monitoring and dose interruption/discontinuation.
* **Major Systemic Toxicities:** **QT prolongation and Torsades de Pointes**, **cardiac dysfunction** (decreased LVEF, congestive heart failure), **concentration-dependent hypertension** (correlated with steady-state trough plasma levels), arterial/venous thromboembolic events, hemorrhage, and GI perforation.
* **Conclusion:** Although pazopanib achieves high total plasma concentrations ($132.8\ \mu\text{M}$), extreme albumin binding ($>99.9\%$, $C_{max,u} \approx 14.6\ \text{nM}$), active P-gp/BCRP BBB efflux, and severe life-threatening organ toxicities (FDA Boxed Warning hepatotoxicity and cardiovascular VEGFR-TKI liabilities) prohibit chronic systemic repurposing in an aging/geroprotective population. **Verdict: `PK_SAFETY_BLOCK`.**