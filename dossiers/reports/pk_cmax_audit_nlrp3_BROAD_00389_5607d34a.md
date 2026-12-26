<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00389 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Tier 10 PK & Cmax Audit: Apalutamide (`BROAD_00389`) vs. NLRP3

## 1. Candidate & Physicochemical Profile
- **Candidate ID:** `nlrp3_BROAD_00389` (`BROAD_00389`)
- **Compound:** Apalutamide (`ERLEADA`, `ARN-509`)
- **Identifiers:** CAS `956104-40-8` | PubChem CID `24872560`
- **Properties:** MW `477.4 g/mol` | `XLogP = 3` | Rotatable bonds `3`
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`)
- **Docking Consensus:** `-9.362 kcal/mol` (corresponding to nominal thermodynamic $K_d \approx 135\text{ nM}$ at 298 K; unvalidated experimentally for NLRP3)

---

## 2. Human Dosing, Oral Bioavailability & Clinical PK (FDA USPI)
Source: FDA Prescribing Information for **ERLEADA** (Section 2 & Section 12.3 Pharmacokinetics, openFDA label) and PBPK literature (`PMID: 32338346`).

| Parameter | Value at Approved Regimen | Notes / Source |
| :--- | :--- | :--- |
| **Clinical Oral Regimen** | **240 mg once daily (QD)** | With or without food; 120 mg QD in severe hepatic impairment (Child-Pugh C). Co-administered with GnRH analog or orchiectomy. |
| **Oral Bioavailability (`%F`)** | **~100%** | Median $t_{\max}$ = 2 h (range 1–5 h); food delays $t_{\max}$ by ~2 h without changing $C_{\max}$ or AUC. |
| **Total Steady-State $C_{\max}$** | **6.0 mcg/mL** (SD 1.7) = **12.57 uM (12,568 nM)** | Calculated using MW 477.4 g/mol. Steady-state AUC = 100 mcg·h/mL (SD 32). |
| **Plasma Protein Binding ($f_u$)** | **96% bound** ($f_u = 0.04$) | Concentration-independent (primarily albumin). |
| **Unbound Steady-State $C_{\max}$** | **0.503 uM (502.7 nM)** | $12.568\ \mu\text{M} \times 0.04 = 502.7\text{ nM}$. |
| **Active Metabolite (*N*-desmethyl)** | $C_{\max}$ = **5.9 mcg/mL** (SD 1); 95% bound ($f_u = 0.05$) | AUC = 124 mcg·h/mL (ratio 1.3 vs parent); 1/3 AR potency of parent. |
| **Half-Life ($t_{1/2}$) & Accumulation** | **~3 days** (steady state at 4 weeks) | ~5-fold accumulation; $V_d/F \approx 276\text{ L}$; $CL/F$ rises from 1.3 to 2.0 L/h (CYP3A4 auto-induction). |
| **Elderly PK Effect** | No significant PK difference (ages 18–94 y) | Child-Pugh C increases active moieties AUC 2.1-fold. |

---

## 3. Blood-Brain Barrier (BBB) Penetration & CNS Pharmacology
- **BBB Permeability:** Preclinical rodent quantitative whole-body autoradiography (QWBA) studies show apalutamide crosses the blood-brain barrier (reported mouse brain-to-plasma ratio ~62%, approximately 2-fold lower than enzalutamide and substantially higher than darolutamide).
- **CNS Off-Target Mechanism:** Like enzalutamide, apalutamide penetrates the CNS and inhibits $\text{GABA}_\text{A}$ receptors (`PMID: 31844181`), lowering the seizure threshold.
- **Clinical CNS Incidence:** Seizures occurred in **0.4%** of patients in Phase 3 trials (FDA USPI Section 5.4; 0.4%–0.6% across SPARTAN/TITAN), mandating permanent discontinuation if a seizure occurs.

---

## 4. Target Potency Comparison, ClinicalTrials.gov & Safety Assessment
- **PK-Potency Gap:** At 240 mg QD, steady-state unbound plasma $C_{\max}$ (**502.7 nM**) exceeds the docking-implied thermodynamic $K_d$ (~135 nM for `-9.362 kcal/mol`) by ~3.7-fold and is sustained by a ~3-day half-life. However, **zero** published studies (`PubMed`) demonstrate biochemical or cellular NLRP3 inhibition by apalutamide, nor any geroprotective or anti-senescence activity.
- **ClinicalTrials.gov Audit:** 200 registered trials involve apalutamide (`13` matching elderly/frailty/cognitive search terms), **all restricted to prostate cancer / ADT settings**—none investigate aging, inflammaging, or NLRP3-driven disorders:
  - `NCT01946204` (SPARTAN, Phase 3, nmCRPC, ACTIVE_NOT_RECRUITING)
  - `NCT06902441` (French healthcare claims study on cardiovascular event risk of new hormonotherapy drugs, COMPLETED)
  - `NCT05362149` (DEAR real-world observational study in nmCRPC, COMPLETED)
  - `NCT04513717` (PREDICT-RT Phase 3 prostate cancer, ACTIVE_NOT_RECRUITING)
  - `NCT07224009` (Low-dose naltrexone for ADT-related fatigue, Phase 2, RECRUITING)
- **Safety Block for Chronic Repurposing (`PK_SAFETY_BLOCK`):**
  Achieving 503 nM unbound $C_{\max}$ requires oncology-level systemic androgen receptor (AR) blockade (240 mg/day), which carries major FDA Warnings and Precautions directly detrimental to an aging population:
  1. **Cerebrovascular & ischemic cardiovascular events** (FDA USPI 5.1; investigated in `NCT06902441`).
  2. **Falls & Fractures** — increased fall incidence explicitly documented in the elderly (FDA USPI 5.2, 5.3; $\ge 10\%$ adverse reaction rate).
  3. **CNS Seizures (0.4%)** via BBB penetration and $\text{GABA}_\text{A}$ antagonism (FDA USPI 5.4).
  4. **Severe Cutaneous Adverse Reactions (SCARs: SJS/TEN, DRESS)** (5.5), **ILD/pneumonitis** (5.6), **QTcF prolongation** (+12.4 ms mean; 90% upper CI 16.0 ms), and **endocrine hypogonadal toxicities** (fatigue, hypertension, weight/muscle loss).

---

## 5. Final Verdict: `PK_SAFETY_BLOCK`
Although apalutamide achieves high oral bioavailability (`~100%`), sustained exposure ($t_{1/2} \approx 3\text{ days}$), substantial BBB penetration, and an unbound steady-state $C_{\max}$ (`502.7 nM`) nominally above the `-9.362 kcal/mol` docking estimate (~135 nM), it has no validated NLRP3 activity and its systemic exposure is inseparably tied to potent anti-androgen oncology toxicity (ischemic CV/cerebrovascular events, elderly falls/fractures, seizures, SCARs, ILD, and QTc prolongation). Chronic geroprotective repurposing is blocked on safety grounds.