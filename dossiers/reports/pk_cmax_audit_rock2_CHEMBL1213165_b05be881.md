<!-- task_key=pk_cmax_audit:rock2_CHEMBL1213165 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical PK Audit: Dolutegravir Sodium (`CHEMBL1213165`) for ROCK2

**Candidate:** `rock2_CHEMBL1213165` — **Dolutegravir sodium** (`CHEMBL1213165`; PubChem CID `46216142` [salt, MW `441.4` g/mol, CAS `1051375-19-9`]; free acid CID `54726191`, MW `419.4` g/mol)  
**Target:** Rho-associated protein kinase 2 (`ROCK2`) | **Docking / MD:** Consensus `−9.872 kcal/mol`, `STABLE_BINDER` | **Phase:** Launched (HIV-1 INSTI; Tivicay)  
**Verdict:** **`PK_LOW_EXPOSURE`**

---

## 1. Clinical Dosing Regimen & Oral Bioavailability (`%F`)

Per the FDA prescribing information for **Tivicay** (dolutegravir tablets, effective `20260522` in OpenFDA) and EMA evaluations:
- **Standard Adult Regimen:** **50 mg orally once daily (QD)** for treatment-naïve or INSTI-naïve adults (taken with or without food); **50 mg twice daily (BID)** when co-administered with certain UGT1A/CYP3A inducers or in documented/suspected INSTI resistance. (Note: `TIVICAY PD` oral suspension has ~1.6-fold higher relative bioavailability and is not mg-for-mg substitutable.)
- **Oral Bioavailability (`%F`):** **Absolute bioavailability in humans has not been established** (`%F` unknown). After a single oral `[14C]`-dolutegravir dose, `53%` is excreted unchanged in feces and `31%` in urine as metabolites (primarily ether glucuronide `18.9%` via UGT1A1, with minor CYP3A oxidation `3.0%` and N-dealkylation `3.6%`; `<1%` unchanged in urine).
- **Absorption & Non-Linearity:** Median $T_{\max}$ is **1–3 h** fasted; steady state is reached in ~5 days (accumulation ratio `1.2–1.5`). Plasma exposure increases **less than dose-proportionally above 50 mg**, creating a practical oral exposure ceiling. Low-, moderate-, and high-fat meals increase $\text{AUC}_{0\text{–}\infty}$ by `33%`, `41%`, and `66%`, and $C_{\max}$ by `46%`, `52%`, and `67%`, respectively.

---

## 2. Human Plasma $C_{\max}$ (Total & Unbound), Clearance & BBB Penetration

Using free-acid molecular weight (`419.4` g/mol) on FDA Tivicay steady-state geometric mean parameters:

| Regimen | Total $C_{\max}$ | Unbound $C_{\max}$ ($f_u \le 0.011$ / $0.010$) | Total $C_{\min}$ | Unbound $C_{\min}$ ($f_u \le 0.011$ / $0.010$) |
| :--- | :--- | :--- | :--- | :--- |
| **50 mg QD** (standard) | `3.67 mcg/mL` (`8.75 uM` / `8,751 nM`) | **`<= 96.3 nM`** (~`87.5 nM`) | `1.11 mcg/mL` (`2.65 uM`) | `<= 29.1 nM` (~`26.5 nM`) |
| **50 mg BID** (max label) | `4.15 mcg/mL` (`9.90 uM` / `9,896 nM`) | **`<= 108.9 nM`** (~`99.0 nM`) | `2.12 mcg/mL` (`5.06 uM`) | `<= 55.6 nM` (~`50.6 nM`) |

- **Protein Binding ($f_u$):** Highly bound (**`>= 98.9%`** in vivo, independent of concentration; $f_u \le 0.011$, typically ~`0.010`).
- **Elimination & Distribution:** Terminal $t_{1/2} \approx 14\text{ h}$; apparent clearance $CL/F = 1.0\text{ L/h}$; apparent volume of distribution $V_d/F = 17.4\text{ L}$ (P-gp substrate in vitro). ChEMBL (`CHEMBL372`, *Homo sapiens*) captures human single/multiple-dose `Cmax` values spanning `550.81 nM` to `19,409.6 nM` total plasma across ascending-dose studies.
- **BBB / CSF Penetration:** In `NCT01499199` (ING116070; 12 treatment-naïve subjects on 50 mg QD, sampled 2–6 h post-dose at week 16), the FDA label reports a median CSF concentration of **`13.2 ng/mL` (`31.5 nM`)** (range `3.74–18.3 ng/mL`, or `8.9–43.6 nM`), equivalent to ~`0.15%–0.65%` of total plasma and broadly tracking the unbound plasma fraction. CNS/CSF PK and neuro-compartment distribution are further documented in PubMed (`PMID: 42811541`, `PMID: 38900910`, `PMID: 33049035`, `PMID: 39284338`), with preclinical mouse brain-barrier inflammation signals noted in `PMID: 38982638`.

---

## 3. Target Potency Comparison & ClinicalTrials.gov Aging Context

- **On-Target vs. ROCK2 Potency Gap:** In ChEMBL, dolutegravir displays potent nanomolar activity against its primary viral target—HIV-1 integrase (`CHEMBL3471`, `IC50 = 2.7 nM`, `pChEMBL = 8.57`) and HIV-1 replication (`CHEMBL378`, `EC50 = 0.51–38.0 nM`, `EC90 = 152.0 nM`)—yielding a wide clinical margin at `<= 96.3 nM` unbound $C_{\max}$. By contrast, **no experimental ROCK2 $IC_{50}$, $K_i$, or kinase-panel binding data exist** for dolutegravir in ChEMBL or published literature.
- **Comparison Against Predicted Affinity:** Converting the consensus docking score (`−9.872 kcal/mol`) via $\Delta G = RT \ln K_d$ gives a theoretical nominal $K_d$ of `57.6 nM` (at 298.15 K) to **`109.7 nM`** (at 310.15 K). Even under this optimistic uncalibrated docking estimate:
  - Steady-state **unbound $C_{\max}$** at 50 mg QD (`87.5–96.3 nM`) sits **below the 310 K nominal $K_d$ (`109.7 nM`)**, and 50 mg BID (`99.0–108.9 nM`) barely approaches `1×` $K_d$ only at transient peak.
  - Chronic **unbound trough $C_{\min}$ (`26.5–29.1 nM`)** and **CSF exposure (`31.5 nM` median)** sit **3.5–4.1-fold below `109.7 nM`**.
  - Because uncalibrated docking frequently overestimates off-target kinase potency by 10–100× (typical weak off-targets $\ge 1\text{–}10\text{ }\mu\text{M}$), free human plasma/CNS concentrations are structurally insufficient for reliable ROCK2 engagement.
- **ClinicalTrials.gov Aging & Safety Landscape:** No clinical trials test dolutegravir for ROCK2 inhibition or primary human longevity/geroprotection. Trials in older adults and HIV-associated aging/neuroinflammation focus on antiretroviral PK, drug–drug interactions, and regimen switches:
  - `NCT02509195` (Phase 4, Completed): SSAT064 PK of abacavir/lamivudine/dolutegravir in HIV patients `>= 60` years.
  - `NCT05243602` (Phase 4, Completed) & `NCT03515772` (Completed): Elderly switch (`BFTAF`) and cardiovascular drug–drug interactions in elderly patients.
  - `NCT04887675` (Unknown): Neuroinflammation and neurodegeneration in INSTI-treated HIV-positive subjects.
  - Background HIV trials from pre-fetch (`NCT03547908`, `NCT05585307`, `NCT02370979`, `NCT03754803`, `NCT04487145`) support chronic tolerability (no FDA boxed warning; precautions include hypersensitivity, hepatotoxicity, and UGT1A1/OCT2 interactions).

---

## 4. Conclusion

**Verdict: `PK_LOW_EXPOSURE`.** Although dolutegravir has an established chronic safety profile at 50 mg QD and modest CSF entry (`31.5 nM`), extreme plasma protein binding (`>= 98.9%`) and less-than-dose-proportional oral absorption above 50 mg cap unbound $C_{\max}$ at `<= 96.3 nM` (`<= 108.9 nM` BID). Unbound peak, trough (`<= 29.1 nM`), and CSF exposures do not comfortably exceed even the raw 310 K docking-implied $K_d$ (`109.7 nM`), and without experimental sub-100 nM ROCK2 $IC_{50}$ validation, systemic and CNS free exposure is too low for credible target engagement.