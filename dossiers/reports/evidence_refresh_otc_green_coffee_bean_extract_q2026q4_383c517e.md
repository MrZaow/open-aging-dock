<!-- task_key=evidence_refresh:otc:green_coffee_bean_extract:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 2 — Modest / Preliminary Cardiometabolic Evidence)

**Search Methodology Note:** Both pre-fetched NCBI `esearch.fcgi` calls (and a direct retry) returned HTTP 429 (`Too Many Requests`). To maintain complete coverage of the 2024–2026 PubMed window, MEDLINE-indexed records (`SRC:MED`) were screened via the Europe PMC REST API (178 broad records; 28 filtered for RCTs, meta-analyses, systematic/umbrella reviews, safety, and mislabelling), supplemented by web checks for FDA/EFSA/LiverTox alerts. All 8 existing PMIDs and all cited new PMIDs were then verified live via NCBI PubMed `esummary.fcgi`.

### Comparison Against Current Tier 2 Baseline
The existing atlas anchors remain the strongest quantitative syntheses and fully reflect the current clinical consensus:
- **Obesity indices (PMID 37341701, 2024, *Crit Rev Food Sci Nutr*):** Umbrella review of 5 meta-analyses showing modest reductions in body weight (WMD −1.22 kg; 95% CI −1.53 to −0.92), BMI (−0.48 kg/m²; −0.67 to −0.29), and waist circumference (−0.55 cm; −0.80 to −0.31), favoring ≤600 mg/day and >7 weeks.
- **Blood pressure & heart rate (PMID 39368321, 2024 Sep, *Diabetes Metab Syndr*):** Meta-analysis of 10 RCTs (n = 563) showing modest SBP (−2.95 mmHg; −4.27 to −1.62) and DBP (−2.15 mmHg; −2.59 to −1.72) reductions, no significant HR effect (−1.20 bpm; p = 0.170), and no dose- or duration-response relationship.
- **Metabolic, hepatic & PK baseline:** PMIDs 32665012 (2020), 33714861 (2021), 19022950 (2008), 19460943 (2009), 33337099 (2020), and 30888913 (2019) remain accurate and non-contradicted.

### Newly Verified 2024–2026 Evidence (Added to `new_pmids`)
1. **PMID 42531580 (2026 Jun, *Rev Peru Med Exp Salud Publica*):** 12-week double-blind, placebo-controlled pilot RCT in 48 women with type 2 diabetes (green coffee extract + magnesium di-malate vs placebo; 40/48 retained, 83.3%; adherence >82%). Biomarker effects were exploratory and imprecise, with no conclusive between-group glycemic benefit.
2. **PMID 41777919 (2025, *Gastroenterol Hepatol Bed Bench*):** Systematic review and meta-analysis of coffee/coffee extract in NAFLD (4 trials, 5 placebo-treatment pairs, through Nov 2024). No significant effect on serum ALT (p = 0.45) or AST (p = 0.54), reinforcing limited sample sizes and short durations.
3. **PMID 42154619 (2026 Jun, *Food Addit Contam Part A*):** HPLC-DAD analysis of 23 commercial GCBE supplements (updating PMID 30888913). Total CGAs (3-, 4-, 5-CQA) spanned non-detectable to 31.15% (two labelled 50% CGAs had none detected). Caffeine ranged from non-detectable to 3.82%; several "decaffeinated" samples exceeded regulatory limits, and 0/3 caffeine-declaring products complied with labels.
4. **PMID 39562530 (2024 Dec, *Osong Public Health Res Perspect*):** 6-week double-blind RCT in 44 women with PCOS (400 mg/day GCBE vs starch placebo). PON-1 rose (+3.5 units, p = 0.038) and total cholesterol fell (−18.8 units, p = 0.013; triglycerides −6.1, p = 0.053), with null effects on MDA, HDL, LDL, fasting glucose, insulin, and HOMA-IR.

### Other Screened Signals (Not Promoted to Tier Revision)
- **PMID 38227783 (2024 May–Jun, *J Am Nutr Assoc*):** 12-week trial of patented GCB70® (70% CGA, <1% caffeine, 500 mg BID, n = 105) reported ~6% weight loss and −13.05% fasting glucose, but the abstract describes no placebo control arm; treated cautiously pending independent blinded replication.
- **Safety / Regulatory:** No 2024–2026 FDA ban, EFSA intake cap, or LiverTox hepatotoxicity signal specific to pure GCBE emerged (unlike EGCG-rich green tea extract). Risk-assessment literature (e.g., PMID 43176707, 2026 Nov, *Molecules*) highlights multi-ingredient "fat-burner" confounding rather than pure GCBE toxicity. Commercial mislabelling and undeclared caffeine (PMID 42154619) remain the primary practical OTC risk.

### Conclusion
No landmark positive RCT or major regulatory safety alert warrants upgrading or downgrading Tier 2. Confirm Tier 2 and append the 4 verified PMIDs above.

```json
{
  "new_pmids": [
    "42531580",
    "41777919",
    "42154619",
    "39562530"
  ]
}
```