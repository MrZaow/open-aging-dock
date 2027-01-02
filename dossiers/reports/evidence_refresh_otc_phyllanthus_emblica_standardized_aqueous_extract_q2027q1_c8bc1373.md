<!-- task_key=evidence_refresh:otc:phyllanthus_emblica_standardized_aqueous_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Summary (90-Day Watch — Q1 2027)

Because the automated pre-fetch encountered an NCBI `HTTP 429` error, live E-utilities (`esearch`, `esummary`, `efetch`) queries were executed against PubMed to verify all 8 existing PMIDs and screen literature published from January 2024 through January 2027 (plus a targeted 2020–2027 safety/case-report/regulatory search). Web search was unavailable due to a transient `429` quota error, so regulatory monitoring reflects PubMed-indexed records only.

**Verdict: `CONFIRMED` at Tier 3.** No new cardiometabolic meta-analysis, landmark hard-endpoint RCT, or human safety/hepatotoxicity alert warrants revising the tier or core verdict.

### Baseline Context (`current_pmids`)
- The existing dossier rests on small-to-moderate endothelial/dyslipidemia RCTs (`23935377`, `24497739`, `30670010`, `31060549`, `31890983`), an antiplatelet pharmacodynamic interaction study (`24291054`), and two 2023 systematic reviews/meta-analyses:
  - **`37296402`** (*BMC Complement Med Ther*, 2023; 9 RCTs, n = 535, 500–1500 mg/d, 14–84 d): LDL-C MD −15.08 mg/dL (I² = 77%, PI −48.29 to 18.13), VLDL-C MD −5.43 mg/dL, TG MD −22.35 mg/dL (I² = 62%, PI −73.47 to 28.77), hsCRP MD −1.70 mg/L (I² = 0%). Authors cautioned about heterogeneity.
  - **`39678212`** (*Acta Med Philipp*, 2023; 4 RCTs, N = 227, 12 wk): lower TC (−21.23 mg/dL) and LDL-C (−25.12 mg/dL), higher HDL-C (+4.74 mg/dL), non-significant TG (−22.28 mg/dL, p = 0.16), with high heterogeneity (I² = 72–93%) and low certainty; mild dyspepsia only.

### Notable New Human Evidence (2024–2026)
- **`40573153`** (*Nutrients*, 2025; NCT06641596): Double-blind, placebo-controlled, 5-arm RCT (166 randomized, 109 completed; ~34% attrition) in sedentary adults with ≥2 MetSyn risk factors initiating diet and exercise for 12 weeks. Included standalone *P. emblica* fruit extract arms (500 mg/d and 1000 mg/d) alongside placebo and Cr+PE+Shilajit arms. Showed some favorable signals (`p < 0.05` or `p = 0.05–0.10`) for PWV, FMD, platelet aggregation, insulin sensitivity, lipids, and body composition, more consistent at 6 weeks than 12 weeks and at PE-1000/Cr-800. Consistent with Tier 3 rather than an upgrade.
- **`40621119`** (*Curr Ther Res Clin Exp*, 2025; CTRI/2017/02/007829): Open-label clinical study (n = 39 allocated) of Tri-Low® amla extract 500 mg BID for 90 days after a 14-day lifestyle lead-in. Reduced TG (p = 0.007), TC (p < 0.001), LDL (p = 0.006), VLDL (p = 0.014), and AIP (p < 0.001); HDL (p = 0.967), fasting glucose (p = 1.00), HMG-CoA, ApoB, and CoQ10 were unchanged. Open-label, no parallel placebo.
- **`40262554`** (*Complement Med Res*, 2025; CTRI/2019/01/017201): Randomized open-label study (n = 40 obese adults) of AMX-160/Tri-Low® 500 mg QD vs BID for 90 days (no placebo). Reported reductions in visceral/subcutaneous fat, waist circumference, BMI, lipids, and bioimpedance body age (p < 0.05). Note minor 2026 author-name erratum (`42085340`, no data changes).
- **`41887337`** (*Complement Ther Med*, 2026): AMBER double-blind, placebo-controlled RCT (n = 118) of *E. officinalis* extract 600 mg vs dextromethorphan 60 mg vs combination for EBUS-related cough; reduced median cough count vs placebo (27.0 vs 61.0, p < 0.05) with zero adverse events. Confirms acute tolerability in a non-cardiometabolic indication.

### Additional Lower-Weight / Non-Standalone Records Reviewed
- Hair/oral/dermatology/co-formulation trials: `37487962` (2024 triple-blind alopecia RCT, n = 60/52; 1 mild constipation), `38922243` (2024 5% PE mouthwash halitosis RCTs), `39421612` (2024 observational *Cholesfytol NG®* amla + olive study, n = 191, no AEs), `42487522` (2026 DB-PC acne RCT of *P. emblica* + *T. cordifolia*, n = 88; lesion count vs placebo NS, hepatic/renal/hematologic labs normal), `42924871` (2026 open-label T2DM juice RCT, n = 120/112; ANCOVA FBG p = 0.060), `42360298` (2026 DB-PC multi-ingredient nutraceutical RCT, n = 86; no AEs), and protocol-only `43085720` (2027 TULIP hyperuricemia trial).
- **Extract heterogeneity note:** Recent studies test heterogeneous preparations (Tri-Low®, unspecified PE extracts, blends), not uniformly identical standardized aqueous extracts.

### Safety & Regulatory Watch
- No PubMed-indexed human DILI, hepatotoxicity, nephrotoxicity, severe bleeding, FDA, or EFSA safety alerts were identified (2020–2027 query: 13 hits, all preclinical/unrelated/oncology case reports). Hepatic/renal labs and AEs in `40621119`, `41887337`, `42360298`, and `42487522` remained reassuring; existing caution with antiplatelet therapy (`24291054`) remains appropriate.

```json
{
  "new_pmids": [
    "40573153",
    "40621119",
    "40262554",
    "41887337"
  ]
}
```