<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01014 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

## Executive Summary

**Candidate:** Ceritinib (`BROAD_01014`, Zykadia®, PubChem CID `57379345`, MW `558.1 g/mol`)  
**Target:** NLRP3 (`consensus_kcal = -9.86 kcal/mol`, `STABLE_BINDER`)  
**Verdict:** `PK_SAFETY_BLOCK`

Chronic repurposing of ceritinib for NLRP3-driven aging/inflammaging is blocked by severe, multi-organ oncology Warnings & Precautions—including hepatotoxicity, interstitial lung disease (ILD)/pneumonitis, concentration-dependent QTc prolongation, hyperglycemia, bradycardia, pancreatitis, and high-incidence gastrointestinal toxicity—combined with strong CYP3A inhibition and only borderline unbound systemic exposure (~54 nM at steady state) and efflux-limited BBB penetration.

---

## 1. Human Oral Dosing & Bioavailability (%F)

Per the FDA Zykadia® prescribing information:
* **Approved Clinical Regimen:** **450 mg orally once daily with food** (updated from the legacy **750 mg once daily fasted** regimen following the ASCEND-8 dose-optimization study, [`NCT02299505`](https://clinicaltrials.gov/study/NCT02299505), which demonstrated bioequivalent steady-state systemic exposure—Cmax geometric mean ratio ~1.03—with improved GI tolerability).
* **Absolute Oral Bioavailability (%F):** **Not determined** in humans (FDA Label Section 12.3).
* **Food Effect & Absorption:** Peak plasma concentration ($T_{\max}$) occurs at **4–6 hours** post-dose. Oral absorption is strongly food-dependent: relative to fasted dosing (500–750 mg single dose), a low-fat meal (~330 kcal, 9 g fat) increases AUC by **39–58%** and $C_{\max}$ by **42–43%**, while a high-fat meal (~1,000 kcal, 58 g fat) increases AUC by **64–73%** and $C_{\max}$ by **41–58%**. Gastric acid suppression (esomeprazole) reduces fasted single-dose AUC by 76% and $C_{\max}$ by 79% (with no clinically meaningful steady-state effect when taken with food).
* **Elimination & Accumulation:** Terminal half-life ($t_{1/2}$) is **41 hours** (geometric mean, 750 mg single fasted dose). PK is nonlinear over time ($CL/F$ decreases from **88.5 L/h** single dose to **33.2 L/h** at steady state), reaching steady state by **15 days** with a **6.2-fold** accumulation ratio at 3 weeks.

---

## 2. Human Plasma Cmax (Total & Unbound) & BBB Penetration

Using MW = `558.1 g/mol` and FDA-reported plasma protein binding of **97%** ($f_u = 0.03$, concentration-independent):

| PK Parameter | Regimen | Total Concentration | Unbound Concentration ($f_u = 0.03$) |
| :--- | :--- | :--- | :--- |
| **Single-dose $C_{\max}$** | 750 mg fasted | 186–203 ng/mL (**333–364 nM**) | **10.0–10.9 nM** |
| **Steady-state $C_{\max,\text{ss}}$** | 750 mg fasted (≈ 450 mg fed) | ~1,010 ng/mL (**1,810 nM / 1.81 µM**) | **~54.3 nM** (0.054 µM) |
| **Steady-state $C_{\min,\text{ss}}$** | 750 mg fasted (≈ 450 mg fed) | 828–871 ng/mL (**1,484–1,561 nM**) | **44.5–46.8 nM** |

* **Blood-to-Plasma Ratio:** Mean *in vitro* human blood-to-plasma ratio is **1.35**.
* **BBB / CNS Penetration:** Restricted. Ceritinib is a substrate of **P-gp (ABCB1)** (FDA Label Section 12.3) and **BCRP (ABCG2)**, which actively efflux the drug across the blood-brain barrier. In rats, the brain-to-blood AUC ratio is **~15%**, and clinical CSF-to-plasma total drug ratios range from **0.13 to 0.35**, leaving unbound parenchymal brain exposure well below systemic free concentrations.

---

## 3. Potency Comparison, Mechanism & ClinicalTrials.gov Check

* **Docking/MD vs. Unbound $C_{\max}$:** A docking consensus score of `-9.86 kcal/mol` corresponds thermodynamically ($\Delta G = RT \ln K_d$) to a theoretical $K_d \approx 58\text{–}110\text{ nM}$ (298–310 K), though empirical biochemical $IC_{50}$ values for off-target binding frequently sit higher. Steady-state unbound plasma $C_{\max,u,\text{ss}}$ (**~54.3 nM**) barely reaches the optimistic lower bound of this range in peripheral plasma and falls short in the CNS.
* **Upstream ALK Mechanism (`PMID: 29723525`):** Published macrophage data (*Biochem Biophys Res Commun*, 2018) demonstrate that ceritinib suppresses ATP-induced NLRP3 inflammasome activation **indirectly via ALK inhibition** (blocking ALK-dependent NF-$\kappa$B priming and lipid peroxidation required for NLRP3–NEK7 complex formation), rather than through direct NLRP3 inhibition.
* **ClinicalTrials.gov Audit:** The 5 pre-fetched clinical trials are exclusively oncology/PK studies—`NCT02299505` (COMPLETED, Phase 1 ASCEND-8 PK/food study), `NCT02393625` (ACTIVE_NOT_RECRUITING, Phase 1 + nivolumab in ALK+ NSCLC), `NCT02780128` (TERMINATED, Phase 1 neuroblastoma), `NCT07893197` (NOT_YET_RECRUITING, Phase 2 meningioma), and `NCT07045610` (NOT_YET_RECRUITING, ALK TKI resistance). **No aging, inflammaging, or non-oncology NLRP3 trials** exist for ceritinib.

---

## 4. Safety Liabilities & Verdict Rationale (`PK_SAFETY_BLOCK`)

Although Zykadia® carries no FDA Boxed Warning, its **Warnings and Precautions** (FDA Label Section 5) preclude chronic non-oncology geroprotective repurposing:
1. **Gastrointestinal Toxicity:** 95% incidence at 750 mg fasted (14% Grade 3–4) and **79% even at the optimized 450 mg fed dose** (10% requiring dose interruption).
2. **Organ & Metabolic Toxicities:** **Hepatotoxicity** (requires at least monthly LFT monitoring), **ILD/Pneumonitis** (2.4% incidence; permanent discontinuation), **concentration-dependent QTc prolongation** (1.3% QTc > 500 ms; 6% $\Delta\text{QTc} > 60\text{ ms}$), **bradycardia** (1.1% < 50 bpm), **hyperglycemia** (consistent with off-target InsR/IGF-1R inhibition), **pancreatitis**, and **embryo-fetal toxicity**.
3. **Drug-Drug Interactions:** Strong CYP3A inhibition at clinical steady state (increases midazolam AUC **5.4-fold**) and CYP2C9 inhibition (S-warfarin AUC +54%).

Because dose escalation is blocked by concentration-dependent QTc prolongation and multi-organ toxicity while standard chronic dosing yields only ~54 nM unbound plasma $C_{\max}$ (and efflux-limited CNS entry), ceritinib receives **`PK_SAFETY_BLOCK`**.