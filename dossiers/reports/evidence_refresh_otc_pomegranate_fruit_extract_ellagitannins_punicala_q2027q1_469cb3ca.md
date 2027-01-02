<!-- task_key=evidence_refresh:otc:pomegranate_fruit_extract_ellagitannins_punicala:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Scope & Retrieval Note
The pre-fetched 2024–2026 PubMed query encountered HTTP 429; targeted live queries were executed via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`) covering 2024-01-01 to 2027-01-02 (21 RCT/SR/MA records matching extract/punicalagin/ellagitannins, 8 broader 2025-06+ RCT/MA records, and 7 title-filtered hepatotoxicity/interaction/case-report records). Web search was unavailable during this run (HTTP 429), so non-PubMed regulatory notices (FDA/EFSA press alerts) could not be independently cross-checked.

### Baseline Evidence (Current Tier 3)
Existing citations support modest, heterogeneous surrogate effects in adults:
- **Cardiometabolic & BP**: 53-RCT dose-response MA (PMID 40617711, Oct 2025, n=2,306) reported modest reductions in SBP, DBP, FBG, TC, body weight, and BMI plus a small HDL increase, with null HOMA-IR/WHR. A 22-RCT MA (PMID 38410857, May 2024) showed WMD SBP −7.87 mmHg (95% CI −10.34 to −5.39) and DBP −3.23 mmHg (−5.37 to −1.09), stronger at baseline SBP >130 mmHg, with high heterogeneity.
- **Glycemia & Endothelium**: An extract-focused 15-RCT MA (PMID 39499092, Jan 2025, n=673) found no efficacy on HOMA-IR, fasting insulin, or QUICKI. A 19-study MA (PMID 40296437, 2025) showed reduced IL-6 (SMD −0.58) and ICAM-1 (SMD −0.63), null VCAM-1, and sparse FMD/NO data (1 study each).
- **Aging-Cohort Extract RCTs**: Two 12-week double-blind RCTs of 740 mg/day PE in adults aged 55–70 reported reduced IL-6 (p=0.02), IL-1β (p=0.05), and SBP (−5.22 ± 1.26 mmHg SE, p=0.04; n=76 completers, PMID 40218993, Apr 2025), and elevated serum IGF-1 (p=0.04) with **null telomere length change** (n=72 completers, PMID 41010500, Sep 2025).

### New 2024–2026 Verified PubMed Evidence
1. **Glycemic SR/MA (PMID 40847381, Aug 2025, BMC Nutr)**: 34 RCTs (n=1,500) across pomegranate products showed small statistically significant reductions in FBS (WMD −3.036 mg/dL, p<0.001, I²=89.22%), insulin (−0.967 IU/mL, p<0.001, I²=83.82%), HOMA-IR (−0.338, p<0.001, I²=84.96%), and QUICKI (+0.003, p=0.011, I²=7.11%), with **no change in HbA1c** (+0.046, p=0.723, I²=60.62%). Diverges from extract-only PMID 39499092 likely due to broader product forms (juice/peel/extract) and substantial heterogeneity.
2. **Lipid SR/MA (PMID 40216355, Jun 2025, Prostaglandins Other Lipid Mediat)**: 37 RCTs (n=2,695) found significant HDL-C elevation (+2.50 mg/dL, 95% CI 1.00–4.00, p<0.05) and **null effects on TC, LDL-C, and TG**.
3. **NAFLD Peel Extract RCT (PMID 39608758, Feb 2025, Phytother Res)**: 10-week double-blind RCT (500 mg × 2/day peel extract vs maltodextrin on a 500-kcal deficit diet; 46 randomized, 42 completers). Significant vs-placebo improvements in TG (p=0.02), ALT (p=0.02), AST (p=0.01), hs-CRP (p=0.01), and HDL-C (p=0.04), with null between-group differences in LDL-C, TC, ALP, GGT, and fatty liver grade.
4. **Clinical Safety SR (PMID 37116077, Jun 2024, J Complement Integr Med)**: 66 clinical articles and 7 case reports. Eleven clinical studies reported mostly mild adverse events (GI, flu-like, urinary), 21 reported none, and 34 did not report AEs; allergic reaction was the most notable case-report event. Overall assessed as generally safe, though AE underreporting persists.

Additional supportive findings (not added to `new_pmids`): a 2026 rheumatic-disease SR (PMID 41265522, Apr 2026, *Clin Nutr ESPEN*; 5 clinical trials) graded certainty **low to very low** with no serious AEs, and a 9-RCT liver-enzyme SR/MA (PMID 38040096, Mar 2024) noted AST/ALT reductions mainly in >8-week or metabolic-disorder trials. No human hepatotoxicity/DILI case reports appeared in 2024–2026 PubMed title searches.

### Verdict Rationale
**CONFIRMED (Tier 3)**. New evidence reinforces modest, high-heterogeneity cardiometabolic/inflammatory surrogate shifts (null HbA1c, TC/LDL/TG, and telomere length) with a generally benign safety profile and no human longevity outcome trials. Neither an upgrade nor downgrade is warranted.

```json
{
  "new_pmids": [
    "40847381",
    "40216355",
    "39608758",
    "37116077"
  ]
}
```