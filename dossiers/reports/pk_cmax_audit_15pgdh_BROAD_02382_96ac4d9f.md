<!-- task_key=pk_cmax_audit:15pgdh_BROAD_02382 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 PK & Cmax Audit: KD025 (Belumosudil) for 15-PGDH

**Candidate ID:** `15pgdh_BROAD_02382` | **Name:** KD025 (Belumosudil / REZUROCK® / SLx-2119)  
**PubChem CID:** `11950170` | **CAS:** `911417-87-3` | **MW:** `452.5 g/mol` | **XLogP:** `4.8`  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)  
**In Silico Profile:** `consensus_kcal = -10.977 kcal/mol` (`STABLE_BINDER`)  
**Verdict:** `PK_LOW_EXPOSURE`

---

## 1. Human Clinical Dosing & Oral Bioavailability (`%F`)

* **Approved Regimen (FDA REZUROCK® Label):** **200 mg orally once daily (QD) with food** for chronic graft-versus-host disease (cGVHD; PMID `35339032`, `40318736`).
* **Interaction-Adjusted Regimen:** Increased to **200 mg twice daily (BID)** only when co-administered with strong CYP3A inducers (e.g., rifampin reduces $C_{\max}$ by 59% and AUC by 72%) or proton pump inhibitors (PPIs).
* **Absolute Oral Bioavailability (`%F`):** **64%** (%CV = 17.3%) in healthy subjects (`NCT02557139`).
* **Food Effect:** High-fat, high-calorie meal increases $C_{\max}$ by **2.2-fold** and AUC by **2.0-fold**, delaying median $T_{\max}$ by ~0.5 h (fasted $T_{\max} \approx 1.3\text{–}2.5\text{ h}$).

---

## 2. Human Plasma PK, Unbound $C_{\max}$, & BBB Penetration

| Parameter | Value (200 mg QD, Fed Steady-State) | Source / Calculation |
| :--- | :--- | :--- |
| **Total $C_{\max}$** | **2,390 ng/mL** ($2.39\text{ }\mu\text{g/mL}$) | FDA Label / Clinical Pharmacology |
| **Total $C_{\max}$ (Molar)** | **5.28 µM** (`5,282 nM`) | $\text{2,390 ng/mL} \div 452.5\text{ g/mol}$ |
| **Total $\text{AUC}_{0\text{–}24\text{h}}$** | **22,700 h·ng/mL** ($22.7\text{ h}\cdot\mu\text{g/mL}$) | FDA Label ($C_{\text{avg,total}} \approx 2.09\text{ }\mu\text{M}$) |
| **Plasma Protein Binding** | **>99%** (~99.9% HSA; ~98.6% AAG) | FDA Label ($f_u \approx 0.001$ HSA-driven; up to $0.01$ conservative bound) |
| **Unbound $C_{\max}$ ($C_{\max,u}$)** | **~5.3 nM** (`0.0053 µM`; range 5.3–52.8 nM if $f_u = 0.001\text{–}0.01$) | $5,282\text{ nM} \times f_u$ ($C_{\text{avg},u} \approx 2.1\text{ nM}$ at $f_u=0.001$) |
| **Elimination Half-Life ($t_{1/2}$)** | **19 hours** (%CV = 39%) | FDA Label |
| **BBB Penetration** | **Crosses BBB** (preclinical brain exposure confirmed; human CSF PK unquantified) | EMA EPAR & preclinical cerebral ischemia studies |

* **BBB Notes:** EMA EPAR documentation and murine biodistribution studies confirm belumosudil penetrates the BBB and reaches measurable brain tissue levels (e.g., attenuating t-PA–induced BBB disruption in stroke models). However, human CSF-to-plasma ratios are not established, and extreme plasma protein binding (>99%) constrains free brain exposure ($C_{u,\text{brain}}$) to the low-nanomolar range.

---

## 3. Unbound Exposure vs. Target Potency & Aging/Fibrosis Trials

* **Potency Comparison (15-PGDH vs. On-Target ROCK2):**
  * Ideal thermodynamic conversion of `consensus_kcal = -10.977 kcal/mol` yields theoretical $K_d \approx 8.9\text{ nM}$ (298 K) to $18.2\text{ nM}$ (310 K). Even against this optimistic upper-bound theoretical affinity, $C_{\max,u} \approx 5.3\text{ nM}$ gives $C_{\max,u}/K_d \approx 0.3\text{–}0.6$ (sub-stoichiometric, and $C_{\text{avg},u} \approx 2.1\text{ nM}$ is even lower).
  * Because docking scores typically overestimate unoptimized off-target $IC_{50}$ by 1–2 orders of magnitude (likely $\ge 50\text{–}500\text{ nM}$) and no direct 15-PGDH enzymatic inhibition by KD025 is reported in literature, free systemic exposure at standard dosing is **insufficient** to reliably inhibit 15-PGDH.
  * By comparison, KD025's primary target is **ROCK2** ($IC_{50} \approx 60\text{–}105\text{ nM}$; ~200-fold selective over ROCK1, $IC_{50} \approx 24\text{ }\mu\text{M}$).
* **Safety & Dose-Escalation Constraints:**
  * No FDA Boxed Warning, but carries a major **Embryo-Fetal Toxicity** warning.
  * Common $\ge 20\%$ adverse reactions/lab abnormalities include **infections**, asthenia, nausea, diarrhea, dyspnea, cough, edema, hemorrhage, musculoskeletal/abdominal pain, headache, **hypertension**, hypophosphatemia, elevated GGT, and lymphopenia. Dose escalation for off-target 15-PGDH engagement would trigger dose-limiting ROCK2 immunosuppression and systemic toxicity.
* **ClinicalTrials.gov Aging / Fibrosis Relevance:**
  * **PK/Formulation:** `NCT02557139` (healthy bioavailability, Phase 1, COMPLETED), `NCT04735822` (oral suspension relative BA, Early Phase 1, COMPLETED).
  * **Age-Related Fibrosis / Tissue Remodeling:** `NCT02688647` (KD025-207, Phase 2 in Idiopathic Pulmonary Fibrosis [IPF], COMPLETED), `NCT03919799` (KD025-209, Phase 2 in diffuse cutaneous systemic sclerosis, TERMINATED), `NCT06751602` (kidney transplant interstitial fibrosis/tubular atrophy).
  * **Immunomodulation/Transplant:** `NCT02852967` (psoriasis, Phase 2, COMPLETED), `NCT05996627` (pre-emptive cGVHD, Phase 2, RECRUITING), `NCT05806749` (kidney transplant tolerance, Phase 1, ACTIVE_NOT_RECRUITING).
  * *No trials directly target chronological aging or 15-PGDH.*

---

## 4. Final Audit Verdict: `PK_LOW_EXPOSURE`

Although belumosudil demonstrates favorable oral bioavailability (`%F = 64%`), sustained half-life (`19 h`), high total plasma $C_{\max}$ (`5.28 µM`), and preclinical BBB permeability, **extreme plasma protein binding (`>99%`, ~99.9% HSA; $f_u \approx 0.001$)** restricts human unbound $C_{\max}$ to **~5.3 nM** ($C_{\text{avg},u} \approx 2.1\text{ nM}$). Because this free exposure falls below both realistic off-target 15-PGDH potency expectations and even idealized $\Delta G$-derived $K_d$ (~9–18 nM)—while fed dosing (`2.2×` $C_{\max}$) is already maximized in the approved label and dose escalation is blocked by ROCK2 immunosuppression/infections, hypertension, and embryo-fetal toxicity—KD025 is classified as **`PK_LOW_EXPOSURE`** for 15-PGDH repurposing.