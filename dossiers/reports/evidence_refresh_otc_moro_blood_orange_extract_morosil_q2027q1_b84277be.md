<!-- task_key=evidence_refresh:otc:moro_blood_orange_extract_morosil:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh (Q1 2027) — Moro Blood Orange Extract (Morosil®)

**Verdict: CONFIRMED (Tier 3 retained; `new_pmids: []`)**

#### 1. Search Scope & Verification
Targeted NCBI PubMed `esearch`/`esummary`/`efetch` queries covering 2024–2027 (plus unrestricted checks for `Morosil` and `Moro orange juice`) and regulatory web checks (EFSA, FDA, ANSES, ANSM, RASFF) were executed on 2 January 2027. All 8 baseline `current_pmids` were verified live via `esummary.fcgi`, and key abstracts (`40956687`, `35276783`, `25588369`, `37183065`, `42706579`, `40565191`) were inspected via `efetch.fcgi`.

#### 2. Baseline Evidence Already Captured in `current_pmids`
The existing atlas entry already incorporates the pivotal efficacy, pharmacokinetic, and safety records through late 2026:
- **Systematic Review & Meta-Analysis (`40956687`, 2026 Mar, *Nutr Health*):** Pools 3 RCTs (n = 252 overweight/obese adults). Reports modest reductions in body weight (MD −2.08 kg; 95% CI −3.50 to −0.67; I² = 0%; p < 0.01) and fat mass (MD −1.53 kg; 95% CI −2.92 to −0.15; I² = 0%; p = 0.03), with no significant change in lean mass. Waist circumference showed extreme heterogeneity (I² = 99%; p = 0.05; abstract prints "MD −3.25 kg", an apparent unit error for cm in the published abstract). Authors note further trials are required to define optimal dosage, duration, and mechanisms.
- **Human RCTs (`35276783`, 2022, *Nutrients*; `25588369`, 2015, *Nat Prod Res*):** 6-month and 12-week double-blind placebo-controlled studies (400 mg/day standardized extract in `25588369`) showing modest weight, BMI, waist/hip circumference, and fat-mass reductions vs placebo alongside normal routine liver enzyme markers (`35276783`).
- **Safety & Interaction Reports (`37183065`, 2023, *Transplant Proc*; `42706579`, 2026 Sep 7, *J Med Case Rep*):** One case of idiosyncratic acute liver failure (grade 4 encephalopathy, MELD 41, orthotopic liver transplantation) 30 days after initiating Morosil (`37183065`), and one case of a sixfold tacrolimus rise (4.5 to 30 µg/L) following sequential ingestion of ~1 L blood orange juice and 250 mL grapefruit juice in a kidney transplant recipient (causality unconfirmed; possible CYP3A4/CYP3A5 and/or P-gp synergy; `42706579`).
- **PK/Mechanistic Baseline (`23604435`, `37403833`, `28414144`):** Human cyanidin-3-glucoside ¹³C-tracer kinetics, absorption/bioactivity review, and intestinal OATP-mediated interaction systematic review.

#### 3. New Records Screened (2024–Jan 2027)
- **Human RCTs / Meta-analyses / Safety Alerts:** None found outside `current_pmids`.
- **Excluded Preclinical / Non-target Hits:** One animal study (`40565191`, 2025 Jun 15, *Int J Mol Sci*) reported metabolic, inflammatory, and oxidative-stress improvements in obese female rats given a *C. sinensis* Moro extract (7.15 mg/kg, characterized by citric acid, ferulic acid, and quercetin rather than standardized anthocyanin/Morosil® content). Remaining 2024–2026 hits covered unrelated agricultural, aquaculture feed, analytical chemistry, or multi-ingredient skin photoprotection outcomes (e.g., `40218997`). Because `40565191` is preclinical and non-standardized, it is not added to `new_pmids`.
- **Regulatory Watch:** No new EFSA, FDA, ANSES, ANSM, or RASFF safety alerts or recalls specifically targeting authenticated Moro blood orange extract / Morosil® were identified.

#### 4. Tier Assessment
Tier 3 remains appropriate: human efficacy evidence rests on a small RCT base (3 RCTs, n = 252) with modest short-to-medium-term anthropometric effects and no hard aging or cardiometabolic outcome data, tempered by rare post-marketing hepatotoxicity (`37183065`) and potential transplant drug-interaction caution (`42706579`).

```json
{
  "new_pmids": []
}
```