<!-- task_key=evidence_refresh:otc:ginkgo_biloba:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Scope & Method
Pre-fetched PubMed queries returned HTTP 429, so a targeted live check was executed via NCBI E-utilities (`esearch`, `esummary`, and `efetch`) covering 2024–2026 human RCTs, systematic reviews, meta-analyses, and pharmacovigilance reports alongside the 8 existing Atlas PMIDs (`19017911`, `22959217`, `28931444`, `43030747`, `41678913`, `21923430`, `13130386`, `43153410`). All PMIDs and numeric outcomes cited below were verified directly from PubMed records.

### Key New Syntheses & Trials (2025–2026)
- **Cochrane Database Syst Rev (Feb 2026; Wieland LS et al., PMID `41641880`)** — Flagship synthesis of 82 RCTs (n = 10,613; 72 studies / n = 9,783 extractable; search updated Nov 2024; only 4 studies at low risk of bias across all domains):
  - **Dementia (13 RCTs, n = 3,288, 6 mo):** *Low-certainty* evidence of small-to-moderate benefits in global clinical status (5 RCTs, n = 1,359, I² = 88%), cognition on SKT (MD −1.86, 95% CI −3.48 to −0.24; 9 RCTs, n = 2,801; I² = 96%), and ADLs on ADL-IS (MD −0.19, 95% CI −0.35 to −0.03; 8 RCTs, n = 2,571; I² = 91%). Adverse events (AEs) up to 12 mo: RR 0.95 (95% CI 0.90–1.00; I² = 0%; moderate certainty); SAEs at 6 mo: RR 0.88 (95% CI 0.58–1.33; I² = 0%; low certainty).
  - **Mild cognitive impairment (MCI; 12 RCTs, n = 1,913, 6 mo):** *Moderate-certainty* evidence of little or no effect on global status (CDR MD −0.03, 95% CI −0.06 to 0.01; 3 RCTs, n = 631), ADAS-Cog (MD −0.07, 95% CI −0.67 to 0.51; 2 RCTs, n = 508), or IADL (MD −0.05, 95% CI −0.29 to 0.19; 1 RCT, n = 350). High-certainty evidence of no SAE difference up to 12 mo (RR 0.95, 95% CI 0.82–1.09; 3 RCTs, n = 714).
  - **Subjective cognitive complaints (3 RCTs, n = 597):** Very uncertain 6-month global status (MD 0.00, 95% CI −0.33 to 0.33); a larger 3-month trial suggested possible higher AE risk vs placebo.
  - **MS cognitive impairment (2 RCTs, n = 164):** Moderate-certainty little or no cognitive effect (PDQ MD −0.09, 95% CI −0.41 to 0.22).
- **Mild Dementia Subgroup MA (Mar 2025; Riepe M et al., *World J Biol Psychiatry*, PMID `39895346`)** — Pooled 4 RCTs (n = 782, SKT 9–15); 240 mg/day EGb 761 improved cognition (p = 0.04), global assessment (p = 0.01), ADLs (p = 0.01), and QoL (p = 0.02), with placebo-like AE rates (p = 0.66).
- **Vascular Cognitive Impairment (Nov 2025; Masserini F et al., *Alzheimers Dement*, PMID `41198594`)** — Across 173 VCI trials (n = 22,347), Ginkgo extracts showed the largest pooled cognitive (Cohen's d 0.83, 95% CI 0.00–1.67) and functional (d 0.50, 95% CI 0.25–0.75) signals, tempered by substantial heterogeneity and low overall certainty. Consistent with post-infarction dementia pooling (`41908799`, 4 RCTs, n = 488, 240 mg/day) and a 2026 VaD meta-analysis (`42635820`, 3 EGb 761 RCTs, n = 283, SKT MD −2.65, I² = 92.8%, very low certainty).
- **Exploratory / Secondary Updates:** ACE-2020-EGb 761 open-label MCI trial (`42810842`, n = 100, 12 mo + 12 mo extension) reported nominally significant shifts in 15 inflammatory/axon-guidance plasma proteins (hypothesis-generating). Dosing review (`42269907`, 29 human studies, 120–450 mg/day) confirms ≥240 mg/day in symptomatic cohorts and highlights extract variability.

### Safety & Pharmacovigilance
A FAERS study (2004–2023; Yao Y et al., *J Ethnopharmacol*, Jan 2025, PMID `39476880`) identified 700 reports across 23 organ systems and 88 disproportionality signals (median onset 7 days, IQR 0–109 days). Spontaneous reporting cannot establish incidence or causality and does not overturn placebo-controlled AE/SAE parity in dementia and MCI (`41641880`), but supports ongoing vigilance and existing anticoagulant/antiplatelet and perioperative bleeding cautions.

### Tier Verdict Rationale
**CONFIRMED (Tier 2).** Primary prevention remains negative (GEM `19017911`, GuidAge `22959217`), MCI efficacy is now moderate-certainty null (`41641880`), and symptomatic dementia/VCI gains remain low certainty with high heterogeneity — precluding promotion to Tier 1. Conversely, reproducible symptomatic signals at 240 mg/day of standardized EGb 761 and acceptable RCT safety preclude demotion. No repository changes were made.

```json
{
  "new_pmids": [
    "41641880",
    "39895346",
    "41198594",
    "39476880"
  ]
}
```