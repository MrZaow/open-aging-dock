<!-- task_key=supplement_red_team:inosine_urate_precursor | type=supplement_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

## Independent Red-Team Audit: `inosine_urate_precursor` (Proposed Tier 4)

**Verdict: `APPROVE` (Tier 4 confirmed).**  
No overhyped efficacy claims, no invalid PMIDs, and no material numerical errors were found. Tier 4 is fully justified: a definitive Phase 3 trial failed for futility, secondary trials are null, no healthy-aging RCT exists, and oral inosine causes a reproducible kidney-stone signal. (Promoting to Tier 2 or Tier 3 is clearly unwarranted.)

### 1. Live NCBI PubMed Verification (`efetch.fcgi`)
All 5 staged PMIDs were retrieved directly from NCBI PubMed and match their titles, journals, years, designs, and reported metrics verbatim:

| PMID | Ref Label | Verified Findings vs. Staged Entry | Status |
| :--- | :--- | :--- | :--- |
| **34519802** | SURE-PD3, *JAMA* 2021 (NCT02642393) | n=298 (149/149), 273 (92%) completed, up to 2 yrs, target 7.1–8.0 mg/dL. Serum urate +2.03 mg/dL (baseline 4.6 mg/dL, +44%) vs +0.01 placebo (diff 2.02; 95% CI 1.85–2.19; P<.001). MDS-UPDRS 11.1 vs 9.9 pts/yr (diff 1.26; 95% CI −0.59 to 3.11; P=.18), stopped early for futility. Kidney stones 7.0 vs 1.4/100 patient-years. *(Note: overall SAEs were lower on inosine: 7.4 vs 13.1/100 PY.)* | **Exact** |
| **24366103** | SURE-PD, *JAMA Neurol* 2014 (NCT00833690) | n=75, 500-mg capsules up to 2 caps 3×/day (targets 6.1–7.0 or 7.1–8.0 mg/dL). Serum urate +2.3 and +3.0 mg/dL (P<.001 each); CSF urate higher (P=.006 and <.001). Tolerated by 95% at 6 months; 0 gout; 3 symptomatic urolithiasis cases on inosine. | **Exact** |
| **36840949** | SURE-ALS2, *Muscle Nerve* 2023 | n=23 (14 inosine, 9 placebo), 20 wks, target 7–8 mg/dL (mean urate 5.68–6.82 mg/dL). Tolerated 71% vs 67%. Renal TEAEs 3/14 (21%), hypertension 1/14 (7%), treatment-related nephrolithiasis 2/14 (14%; 1 severe). ALSFRS-R decline P=.69. | **Exact** |
| **33586367** | *Arthritis Rheumatol* 2021 | n=120 postmenopausal women, 6 mo (excluded gout, kidney stones, urine pH ≤5.0). Week-26 urate +0.13 mmol/L (+2.2 mg/dL) vs 0.00 placebo (P<.0001). Null PINP, β-CTX, and BMD; similar AEs/SAEs. | **Exact** |
| **35902652** | *Sci Rep* 2022 (ACTRN12617000940370) | Same n=120 cohort. Week-6 urate +0.17 mmol/L (P<.0001). Null cardiometabolic endpoints except lower fasting glucose at week 19. Urate change correlated with serum creatinine (r=0.41, P=.0012; no between-group difference). Overall eGFR ANCOVA P=.13; week-13 difference −4.6 mL/min/1.73 m² (FDR P=.025). | **Exact** |

Pre-fetched noise hits (`43235414`, `42919695`, `42816855`, `42736200`, `42671677`, `42658342`, `42634029`, `43222144`, `43208979`, `43206681`, `43195985`, `43186299`, `43154743`, and fixed-dose combo `42713349`) are irrelevant or multi-ingredient and were appropriately excluded.

### 2. Safety, Regulatory Limits, and PK Check
- **EFSA / NIH UL**: Confirmed — neither EFSA nor NIH/IOM has established a Tolerable Upper Intake Level (UL) for inosine (non-essential purine nucleoside). Matches the staged entry.
- **LiverTox**: Confirmed — no dedicated monograph for inosine currently appears in NCBI LiverTox (`NBK547852`), so no formal DILI likelihood score is assigned.
- **PK / First-Pass Metabolism**: Consistent with clinical pharmacology — oral inosine undergoes extensive intestinal/hepatic first-pass degradation by purine nucleoside phosphorylase (PNP) to hypoxanthine and xanthine oxidase (XO) to xanthine/uric acid, yielding very low intact parent bioavailability while driving dose-dependent serum and CSF urate rises.
- **Clinical Framing**: Conservative, balanced, and non-promotional. Explicitly notes absence of healthy-aging trials, physician monitoring in RCTs, and stone risk.

### 3. Non-Blocking Editorial Polish Recommendations
1. **Resolve `(mémoire, non vérifié)` hedges**: Replace unverified tags with confirmed wording for PNP/XO first-pass catabolism and the absence of a dedicated LiverTox monograph; note standard medical caution in nephrolithiasis/gout/CKD and with xanthine oxidase inhibitors.
2. **Prevent double-counting**: Explicitly state that `33586367` and `35902652` report the **same n=120 trial** (ACTRN12617000940370), that week-6 urate in `35902652` was +0.17 mmol/L (whereas +2.2 mg/dL is week 26 in `33586367`), and that exclusion of prior stones/gout/urine pH ≤5.0 limits stone-risk sensitivity in that cohort.
3. **Balance secondary details**: Optionally note SURE-PD3's lower overall SAEs (7.4 vs 13.1/100 PY), the isolated week-19 glucose difference in `35902652`, and either cite or remove the passing reference to multiple sclerosis trials in `profile_fr`/`profile_en`.