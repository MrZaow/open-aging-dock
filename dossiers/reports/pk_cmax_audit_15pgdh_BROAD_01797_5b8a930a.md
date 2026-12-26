<!-- task_key=pk_cmax_audit:15pgdh_BROAD_01797 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

## Executive Summary & Verdict: `PK_SAFETY_BLOCK`

**Filgotinib** (`BROAD_01797`; PubChem CID `49831257`; CAS `1206161-97-8`, `1206101-20-3`; MW `425.5` g/mol; XLogP `1.4`) is a selective oral **JAK1 inhibitor** (approved in the EU/UK/Japan as *Jyseleca* for rheumatoid arthritis and ulcerative colitis, not approved in the US). While oral pharmacokinetics yield high unbound systemic exposure (**~2.04–2.27 µM** at 200 mg QD) well above the docking-derived thermodynamic potency estimate (**~55 nM** from `consensus_kcal = -9.898 kcal/mol`), repurposing for **15-PGDH (gerozyme)** inhibition in aging/sarcopenia is **blocked by severe regulatory and mechanistic safety liabilities** (`PK_SAFETY_BLOCK`).

---

## 1. Human Dosing, Oral Bioavailability (`%F`), and ADME

| Parameter | Value (EMA *Jyseleca* SmPC / EPAR) | Notes |
| :--- | :--- | :--- |
| **Clinical Oral Regimen** | **200 mg once daily (QD)** (standard adult); **100 mg QD** in adults ≥65 years, CV/malignancy risk, or CrCl 15–59 mL/min | Dose-proportional PK across 50–200 mg QD; no clinically relevant food effect |
| **Oral Bioavailability (`%F`)** | **Not formally determined** (no human IV study conducted) | Human $^{14}\text{C}$ mass-balance shows **~87% (80–94%)** urinary recovery (~15% fecal), confirming **extensive oral absorption** |
| **$T_{\max}$** | **2–3 hours** (fasted) | Steady state reached by Day 2 (parent) / Day 4 (metabolite) |
| **Plasma Protein Binding / $f_u$** | **55–59% bound** ($f_u = \mathbf{0.41–0.45}$) | Active metabolite GS-829845: 39–44% bound ($f_u = 0.56–0.61$) |
| **Steady-State Total $C_{\max}$ (200 mg QD)** | **2.12–2.15 µg/mL** (**4.98–5.05 µM**) | GS-829845 $C_{\max}$: 4.02–4.43 µg/mL (16–20× higher AUC, ~10× less potent at JAK1) |
| **Unbound Plasma $C_{\max}$ (200 mg QD)** | **2.04–2.27 µM** (~2,040–2,270 nM) | At 100 mg QD (elderly dose): ~1.0–1.1 µM unbound (by dose proportionality) |
| **Elimination Half-Life ($t_{1/2}$)** | **~7 h** (range 4.9–10.7 h) for parent; **~19 h** (19.6–27.3 h) for GS-829845 | Predominantly renal elimination of CES2-generated metabolites |
| **BBB / CNS Penetration** | **Restricted / Low (expected)** | Both filgotinib and GS-829845 are **P-gp efflux substrates**; human CSF partition data are sparse |

---

## 2. Exposure vs. Predicted 15-PGDH Potency

* **Docking & MD Signal:** `consensus_kcal = -9.898 kcal/mol` (`STABLE_BINDER`). Using $\Delta G \approx -1.364 \times \text{p}K_d$ at 298 K gives an idealized thermodynamic $K_d \approx \mathbf{55\text{ nM}}$ (empirical docking scores in this range typically translate to ~50 nM–1 µM biochemical potency; no experimental 15-PGDH assay data for filgotinib were found in PubMed novelty checks).
* **Exposure Margin:** Unbound human $C_{\max}$ at 200 mg QD (**2.04–2.27 µM**) exceeds the ~55 nM estimate by **~37–41×** (and ~18–20× even at the 100 mg elderly dose). Peripheral tissues relevant to 15-PGDH (skeletal muscle, gut, lung) are accessible (blood-to-plasma ratio 0.85–1.1), whereas CNS/brain exposure is P-gp-limited.

---

## 3. ClinicalTrials.gov & Regulatory Safety Block

* **ClinicalTrials.gov Audit:** Among the 5 pre-fetched records, filgotinib-specific studies target autoimmune/inflammatory disease—`NCT01384422` (Phase 2, rheumatoid arthritis, COMPLETED), `NCT02914561` (Phase 3, Crohn's disease, COMPLETED), and `NCT05653791` (ulcerative colitis ultrasound, UNKNOWN)—while `NCT03912714` and `NCT04916756` were non-filgotinib hits. **Zero trials** investigate filgotinib in aging, sarcopenia, or 15-PGDH modulation.
* **Why `PK_SAFETY_BLOCK` Applies:**
  1. **EMA Article 20 PRAC Restrictions (Aged ≥65 Years):** Following the EMA Article 20 safety review of JAK inhibitors, *Jyseleca* carries strict warnings for **major adverse cardiovascular events (MACE), malignancies, venous thromboembolism (VTE), serious infections, and increased all-cause mortality**. Its use in **adults aged ≥65 years**—the primary target demographic for 15-PGDH/sarcopenia interventions—is restricted to patients with *no suitable treatment alternatives*.
  2. **FDA Complete Response Letter (Aug 2020):** The FDA declined to approve filgotinib due to **preclinical testicular toxicity / impaired spermatogenesis** (requiring the MANTA/MANTA-RAy trials) and an **unfavorable benefit-risk profile for the 200 mg dose**.
  3. **On-Target JAK1 Immunosuppression:** Unbound micromolar exposures far exceed JAK1 potency, precluding chronic non-autoimmune geroprotective dosing without broad immunosuppression.