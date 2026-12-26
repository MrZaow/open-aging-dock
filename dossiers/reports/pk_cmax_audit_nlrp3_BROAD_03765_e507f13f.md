<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03765 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Tier 10 PK & Cmax Audit: Risperidone (`nlrp3_BROAD_03765`)

## 1. Candidate & Target Overview
- **Candidate:** Risperidone (`BROAD_03765`, PubChem CID `5073`, CAS `106266-06-2`, MW `410.5 g/mol`, XLogP `2.7`)
- **SMILES:** `Cc1nc2n(c(=O)c1CCN1CCC(c3noc4cc(F)ccc34)CC1)CCCC2`
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (`nlrp3`)
- **In Silico Docking / MD:** Consensus ΔG = `-9.931 kcal/mol`, MD Verdict = `STABLE_BINDER`
- **Regulatory Phase:** Launched (FDA-approved atypical antipsychotic: schizophrenia, bipolar I mania, autism-associated irritability)
- **Final Verdict:** **`PK_SAFETY_BLOCK`**

---

## 2. Human Dosing & Clinical Pharmacokinetics (FDA Risperdal Label / PK Studies)
| Parameter | Verified Human Value | Notes / Source Context |
| :--- | :--- | :--- |
| **Typical Oral Regimen** | **Schizophrenia:** 2 mg/day start; **4–8 mg/day** target (effective 4–16 mg/day)<br>**Bipolar Mania:** 2–3 mg/day start; **1–6 mg/day** target | FDA Risperdal label; >6 mg/day BID increases EPS without added efficacy |
| **Oral Bioavailability (`%F`)** | **70%** (CV = 25%) absolute; tablet vs. solution **94%** (CV = 10%) | Food does not affect rate or extent of absorption |
| **Protein Binding (`fu`)** | Parent risperidone: **~90% bound** (`fu ≈ 0.10`)<br>9-OH-risperidone: **~77% bound** (`fu ≈ 0.23`) | Bound to albumin and $\alpha_1$-acid glycoprotein |
| **Time to Peak (`Tmax`)** | Parent: **~1 h**; 9-OH-risperidone: ~3 h (CYP2D6 EM) / ~17 h (PM) | Dose-proportional across 1–16 mg/day |
| **Half-Life (`t1/2`)** | Parent: **~3 h** (EM) / **~20 h** (PM)<br>9-OH-risperidone: **~21 h** (EM) / **~30 h** (PM); Active moiety: **~20 h** | Strong CYP2D6 polymorphism effect on parent vs. metabolite |
| **Total `Cmax` (Parent)** | **1 mg:** 4.3–6.1 ng/mL (mean ~4.8–5.5 ng/mL; **11.7–13.4 nM**)<br>**2 mg:** 8.5–16 ng/mL (mean ~9.1–12.6 ng/mL; **22.2–30.7 nM**)<br>**4 mg:** ~25–35 ng/mL avg (span ~15–50+ ng/mL; **61–85 nM** avg) | Active moiety steady-state `Cmax,ss` at 4 mg/day: ~20–60 ng/mL |
| **Unbound `Cmax` (Parent, `fu=0.10`)** | **1 mg:** ~1.2–1.3 nM<br>**2 mg:** ~2.2–3.1 nM (up to ~3.9 nM)<br>**4 mg:** **~6.1–8.5 nM** (span ~3.7–12.2 nM) | Unbound active moiety at 4 mg/day spans roughly ~8–30 nM |
| **BBB Penetration** | Lipophilic (`XLogP 2.7`), crosses BBB; **P-gp (`ABCB1`) substrate** | P-gp efflux limits net CNS entry for both parent and 9-OH-risperidone (metabolite has lower brain-to-plasma ratio) |

---

## 3. Exposure vs. Target Potency & Mechanistic Assessment
- **Thermodynamic Potency Estimate:** Converting `consensus_kcal = -9.931 kcal/mol` via $\Delta G = RT \ln(K_d)$ gives a theoretical $K_d \approx 52\text{ nM}$ at 298 K ($~100\text{ nM}$ at 310 K). Accounting for typical empirical docking score inflation (1–2 kcal/mol), true biochemical $IC_{50}/K_d$ would likely lie in the **50 nM – 3 µM** range.
- **PK Margin Deficit:** At the standard adult target oral dose of **4 mg/day**, unbound parent risperidone `Cmax` (**~6.1–8.5 nM**) is **~6–16× below** even the optimistic raw thermodynamic $K_d$ (52–100 nM), and P-gp efflux further constrains unbound brain ECF accumulation.
- **Contradictory NLRP3 Pharmacology:** Literature evidence (**PMID: 35615587**, *Front Aging Neurosci*, 2022) demonstrates that risperidone (alongside olanzapine, quetiapine, and haloperidol) **dose-dependently upregulates NLRP3, NLRP6, caspase-1, caspase-4, and GSDMD**, inducing membrane pore formation and **pyroptotic cell death in astrocytes** rather than inhibiting the NLRP3 inflammasome. (Other retrieved papers evaluate cognition via prolactin signaling, **PMID: 36641890**, or clozapine in microglia, **PMID: 32121312**.)

---

## 4. Safety Block & ClinicalTrials.gov Review
- **FDA Black Box Warning (Critical Aging Barrier):** Risperidone carries a strict FDA Boxed Warning for **increased mortality in elderly patients with dementia-related psychosis** (primarily cardiovascular events such as heart failure/sudden death and infections such as pneumonia) and a significantly elevated risk of **cerebrovascular adverse events (stroke and TIA, including fatalities)**. It is **not approved** for dementia-related psychosis.
- **Dose-Limiting Toxicities:** Potent $D_2$, $5\text{-HT}_{2A}$, $\alpha_1$, and $H_1$ receptor antagonism prevents dose escalation beyond clinical antipsychotic limits due to extrapyramidal symptoms (EPS), tardive dyskinesia, hyperprolactinemia, orthostatic hypotension, metabolic syndrome/weight gain, and QT prolongation.
- **ClinicalTrials.gov Audit:**
  - Pre-fetched trials (`NCT04094207`, `NCT00791232`, `NCT00571688`, `NCT00216554`, `NCT00147394`) cover schizophrenia, bipolar disorder, and pediatric PDD PK/tolerability.
  - Aging/dementia trials (`NCT00253123`, `NCT00249158`, `NCT00034762`, `NCT00249145`, `NCT00249275`, `NCT01119638`, and antipsychotic discontinuation trial `NCT00417482`) solely evaluated behavioral/psychological symptoms of dementia (BPSD) or Alzheimer's psychosis—not NLRP3 inhibition or geroprotection—and underscore clinical discontinuation/safety concerns in older adults.

---

## 5. Conclusion
**Verdict: `PK_SAFETY_BLOCK`**
Risperidone cannot be repurposed for chronic NLRP3 inhibition or aging-related indications. It is blocked by an **FDA Black Box Warning** against mortality and stroke in elderly dementia patients, severe $D_2$/metabolic/cardiovascular dose-limiting toxicities that preclude supra-therapeutic dosing, sub-potency unbound plasma `Cmax` (~6.1–8.5 nM at 4 mg/day vs. ≥52 nM estimated $K_d$), and direct experimental evidence that risperidone **activates** NLRP3/GSDMD-mediated pyroptosis in astrocytes (PMID: `35615587`).