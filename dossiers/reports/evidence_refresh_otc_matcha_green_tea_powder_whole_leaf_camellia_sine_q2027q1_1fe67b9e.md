<!-- task_key=evidence_refresh:otc:matcha_green_tea_powder_whole_leaf_camellia_sine:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Watch Method & Baseline Check
Pre-fetched PubMed results returned HTTP 429, so verification ran directly via live NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`, 2024-01-01 to 2027-01-02) alongside a web safety check for EFSA/FDA alerts. All 8 baseline PMIDs (`39213264`, `37403052`, `33256220`, `32875933`, `29345213`, `32625874`, `32140423`, `24419562`) were verified via `esummary.fcgi`.

### New Human Evidence Added (`new_pmids`, n = 4)
- **PMID 43000126** (Huang et al., Nov 2026, *J Epidemiol*): Systematic review and meta-analysis of 4 repeated-intake matcha RCTs in adults >=18 years without dementia (search to Apr 13, 2026). Most studies showed no significant change in MoCA or MMSE, though an exploratory random-effects meta-analysis suggested potential MoCA improvement (SMD = 0.84; 95% CI, 0.04–1.64). Authors conclude evidence remains limited and inconclusive, lacking consistent global cognitive gains despite selected-domain signals (language, attention, social acuity, emotion).
- **PMID 42775228** (Alanazi et al., 2026, *Front Nutr*): PRISMA/SWiM systematic review and evidence map of endocrine stress regulation (22 studies, 700 human participants; 673 endocrine-relevant; search to Mar 31, 2026), stratified by the caffeine+EGCG to L-theanine+arginine (CE/TA) molar ratio. Lower CE/TA preparations (~<=2.0) were most consistently linked to cortisol/stress attenuation, yet no matcha-specific human trial measured cortisol and testosterone concurrently. GRADE certainty was low (cortisol, testosterone) and very low (T:C ratio).
- **PMID 39275223** (Baba et al., Aug 2024, *Nutrients*): 4-week double-blind placebo-controlled RCT in healthy adults aged 27–64 consuming 2.7 g/day matcha (50.3 mg theanine, 301.4 mg catechins, 71.5 mg caffeine). Objective EEG sleep parameters (total sleep time, latency, WASO, efficiency) did not differ significantly from control, while wake-up time after waking shortened significantly (p < 0.05) and OSA-MA sleep-time satisfaction and BDI-II scores trended favorably (p < 0.1).
- **PMID 42068075** (Taniguchi et al., May 2026, *Physiol Rep*): Single-blind crossover RCT (n = 30 healthy young women; single 3 g matcha dose vs placebo). Overall cold-induced brown adipose tissue (BAT) activity did not differ between trials, but tertile-stratified analysis showed significantly higher maximal BAT activity difference vs placebo in the low-activity tertile.

### Other Screened Records (Not Added to Cap)
- **PMID 39657179** (Dec 2024, *JMIR Mhealth Uhealth*; NCT05832645): 8-week unblinded RCT (n = 100) pairing matcha with guided meditation vs breathing meditation; stress/mood improved in both arms with higher premeditation relaxed/calm increases (P = .04, .048), confounded by the behavioral app.
- **PMID 40806117** (Jul 2025, *Nutrients*): Review of matcha/catechins in MASLD calling for larger, longer human trials.
- **PMID 38764154** (Feb 2025, *Int J Dent Hyg*): Small gingivitis oral-health RCT outside core aging scope.

### Safety & Drug-Interaction Watch
No new PubMed-indexed human hepatotoxicity case reports or EFSA/FDA safety revisions targeting whole-leaf matcha were identified for 2024–2026. Established limits remain anchored by EFSA (**32625874**, EGCG >=800 mg/day concern threshold for extracts; traditional infusions generally safe), Regulation (EU) 2022/2340 restrictions on added green tea extract EGCG supplements, and the USP review (**32140423**). Whole-leaf intake continues to warrant batch heavy-metal screening (ICP-MS) and avoiding stacking with concentrated green tea extract supplements.

**PMID 41686841** (Mashaqbeh et al., 2026, *PLoS One*) evaluated single and 21-day matcha (250 mg/kg) on nadolol (10 mg/kg) pharmacokinetics in male Sprague-Dawley rats (n = 32): Cmax/AUC shifts were non-significant (p > .05), whereas multiple-dose matcha prolonged t1/2 from 4.0 +/- 1.6 h to 7.7 +/- 4.2 h (p = .039). This preclinical signal does not revise the established human green tea–nadolol warning (**24419562**).

### Verdict Rationale
**CONFIRMED (Tier 3):** New human RCTs and the first matcha cognition meta-analysis confirm modest, domain-specific benefits (social acuity in **39213264**, subjective sleep, low-BAT thermogenesis) alongside inconclusive global cognitive outcomes, low endocrine certainty, and no hard human longevity endpoints or new safety downgrades.

```json
{
  "new_pmids": [
    "43000126",
    "42775228",
    "39275223",
    "42068075"
  ]
}
```