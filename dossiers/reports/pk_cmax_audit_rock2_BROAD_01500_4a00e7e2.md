<!-- task_key=pk_cmax_audit:rock2_BROAD_01500 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Dolutegravir (`rock2_BROAD_01500`)

## 1. Candidate & Target Overview
- **Candidate:** Dolutegravir (`BROAD_01500`; PubChem CID `54726191`; CAS `1051375-16-6`; MW `419.4 g/mol`; XLogP `2.4`; Phase: Launched HIV-1 integrase strand transfer inhibitor, Tivicay)
- **Target:** Rho-associated protein kinase 2 (`ROCK2`)
- **In Silico Docking Score:** Consensus `-10.174 kcal/mol` (`md_verdict: null`)

---

## 2. Human Dosing, Bioavailability (%F), and Plasma PK (FDA Tivicay Label)
- **Clinical Oral Dosing:** Standard adult regimen is **50 mg once daily (QD)** (or **50 mg twice daily [BID]** with certain UGT1A1/CYP3A4 inducers or documented INSTI resistance).
- **Oral Bioavailability (`%F`):** **Absolute bioavailability has not been established** in humans per the FDA prescribing information. Food enhances absorption in a fat-dependent manner: low-, moderate-, and high-fat meals increase AUC by **33% to 66%** and $C_{\max}$ by **46% to 67%**.
- **Absorption & Elimination:** Median $T_{\max}$ is **2–3 hours** post-dose; terminal elimination half-life ($t_{1/2}$) is **~14 hours**.
- **Total Peak Plasma Concentration ($C_{\max}$):**
  - **50 mg QD (steady state):** Geometric mean $C_{\max} = \mathbf{3.67\ \mu\text{g/mL}}$ (CV 20%) = **$8.75\ \mu\text{M}$** ($8,751\ \text{nM}$).
  - **50 mg BID (steady state):** Geometric mean $C_{\max} = \mathbf{4.15\ \mu\text{g/mL}}$ = **$9.89\ \mu\text{M}$** ($9,895\ \text{nM}$).
- **Plasma Protein Binding & Unbound $C_{\max}$:**
  - Dolutegravir is **$\ge 98.9\%$ to $\ge 99.3\%$ bound** to human plasma proteins (albumin and $\alpha_1$-acid glycoprotein), independent of drug concentration ($f_u \approx 0.007\text{–}0.011$).
  - **Unbound $C_{\max}$ (50 mg QD):** **$61.3\text{–}96.3\ \text{nM}$** ($0.061\text{–}0.096\ \mu\text{M}$; ~87.5 nM at 1% free fraction).
  - **Unbound $C_{\max}$ (50 mg BID):** **$69.3\text{–}108.8\ \text{nM}$** ($0.069\text{–}0.109\ \mu\text{M}$).

---

## 3. Blood-Brain Barrier (BBB) Penetration
- **CSF-to-Plasma Ratio:** Total CSF-to-plasma ratio is **~0.5% to 1%** (median **~0.65%**).
- **CSF Concentrations:** In clinical PK evaluations (e.g., ING116070 at 50 mg QD), median CSF concentration is **~18 ng/mL** (range ~4–23 ng/mL), corresponding to **~42.9 nM** (range ~9.5–54.8 nM).
- **Mechanistic Interpretation:** Because CSF concentrations closely track plasma unbound levels (~43 nM CSF vs. ~61–96 nM plasma $C_{\max,u}$), dolutegravir crosses the BBB primarily via passive diffusion of its unbound fraction, with postmortem brain tissue levels averaging ~84% of concurrent CSF concentrations.

---

## 4. Exposure vs. Predicted ROCK2 Potency & Clinical Context
- **Potency Comparison:** Converting `consensus_kcal = -10.174 kcal/mol` directly via $\Delta G = RT \ln(K_d)$ at 298 K yields an idealized theoretical $K_d \approx \mathbf{35\ \text{nM}}$. However, unvalidated rigid/consensus docking scores (`md_verdict: null`) without experimental kinase assays routinely overestimate binding affinity by 10–100× due to desolvation and entropic penalties, implying a plausible biochemical/cellular $IC_{50}$ of **~0.35 to $\ge 3.5\ \mu\text{M}$** (particularly given dolutegravir is an $\text{Mg}^{2+}$-chelating INSTI rather than a canonical hinge-binding kinase inhibitor).
- **PK Margin Assessment:** Against a realistic $IC_{50} \ge 0.35\text{–}3.5\ \mu\text{M}$, unbound human $C_{\max}$ (**61–96 nM** at 50 mg QD; **69–109 nM** at 50 mg BID) and CSF exposure (**~43 nM**) fall **~3.5× to >35× below** likely target inhibition thresholds. Even against the idealized 35 nM docking $K_d$, free $C_{\max}$ provides only ~1.8–2.8× coverage at peak and falls below 35 nM before the end of the 24 h dosing interval ($t_{1/2} \approx 14\ \text{h}$).
- **Safety & Tolerability Notes:** Chronic 50 mg QD dosing is clinically well established in HIV-1 without a boxed warning for monotherapy, though the FDA label carries Warnings/Precautions for **hypersensitivity reactions** (<1% in Phase 3) and **hepatotoxicity** (acute hepatic events, higher risk with HBV/HCV co-infection).
- **ClinicalTrials.gov & Aging Relevance:** Pre-fetched registered trials evaluate dolutegravir exclusively in HIV/antiretroviral contexts (e.g., `NCT03547908` [Phase 3], `NCT05585307` [Phase 1], `NCT02370979` [Phase 4], `NCT03754803`, `NCT04487145`). Literature on aging/senescence with dolutegravir examines older adults living with HIV (≥50–60 years), telomere length, and oxidative stress/lifespan in *C. elegans*, with **no clinical trials or experimental validation linking dolutegravir to ROCK2 inhibition or non-HIV geroprotection**.
- **Formulation / Workaround Note:** Co-administration with a high-fat meal increases $C_{\max}$ by up to 67%, and splitting/increasing to 50 mg BID increases steady-state $C_{\max}$ modestly (4.15 vs. 3.67 µg/mL), neither of which overcomes the >99% plasma protein binding ceiling capping free exposure near ~0.1 µM.

---

## 5. Verdict
**`PK_LOW_EXPOSURE`** — Although dolutegravir achieves high total plasma concentrations (3.67 µg/mL; 8.75 µM) on standard chronic 50 mg QD dosing, extreme plasma protein binding ($\ge 98.9\text{–}99.3\%$) restricts unbound $C_{\max}$ to **61–96 nM** (CSF **~43 nM**), which is too low relative to plausible off-target ROCK2 potency (~0.35–3.5+ µM) without experimental biochemical validation and higher free-drug exposure.