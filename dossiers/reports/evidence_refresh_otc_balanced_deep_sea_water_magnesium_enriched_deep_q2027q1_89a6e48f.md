<!-- task_key=evidence_refresh:otc:balanced_deep_sea_water_magnesium_enriched_deep:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Watch Summary (`evidence_refresh`, Q1 2027)
- **Candidate:** Balanced Deep-Sea Water (BDSW) (`balanced_deep_sea_water_magnesium_enriched_deep`, OTC)
- **Decision:** **CONFIRMED — Tier 3** (no tier or core-verdict revision warranted)
- **Baseline corpus verified live:** All 8 `current_pmids` (`32085495`, `39202546`, `39947040`, `32878045`, `35276942`, `36364871`, `30947727`, `38130469`) confirmed on NCBI PubMed `esummary.fcgi`. Notably, the corpus already includes the two most directly relevant 2024–2025 metabolic RCTs: **PMID 39202546** (*Medicina*, Aug 2024; 12 weeks, n=37 vs n=38, impaired glucose tolerance; improved insulin-sensitivity indices such as HOMA-IR and C-peptide, but no significant between-group differences in fasting glucose, postprandial glucose, HbA1c, or iAUC; retrospectively registered KCT0008695) and **PMID 39947040** (*Diabetes Metab Syndr*, Feb 2025; 4 weeks, N=30, 80 mg vs 6 mg Mg per 2 L/day; improvements in BMI, insulin, triglycerides, glucose-BMI, fatigue, and microbiome diversity, while urinary 1-hydroxypyrene and MDA decreased regardless of Mg content).

### Newly Verified PubMed Clinical Evidence (`new_pmids`)
Because the pre-fetched 2024–2026 queue was empty, expanded live NCBI PubMed searches covered phrasing variants (`"deep-sea water"`, `"deep seawater"`, `"deep-ocean mineral"`, `"refined deep-sea water"`, `"balanced deep-sea water"`). Most hits were unrelated (deep-sea fungal metabolites, ecology, fertilizer, or preclinical mouse work). Three additional human clinical trials not in `current_pmids` were verified via `esummary.fcgi` and `efetch.fcgi`:

1. **PMID 42860741** (*Phys Act Nutr*, Sep 2026; 30(3):114–123; Shin H; DOI: 10.20463/pan.2026.0046) — **New 2026 RCT:** 8-week, 4-arm trial in 56 randomized adults (48 completed, aged 30–65 y) with metabolic syndrome comparing control (CG), 440 mL/day deep-sea water (WG; compliance 99.2%), Kinect mixed-reality exercise 40 min 3x/week (EG; compliance 98.4%), and combined intervention (WEG). Waist circumference declined in all intervention groups (WG p = 0.002; EG p < 0.0001; WEG p < 0.0001), with significant CG vs EG separation reported (p = 0.020). Metabolic syndrome component scores declined significantly in EG (p = 0.004) and WEG (p = 0.002), falling below diagnostic threshold; standalone WG vs CG significance for the syndrome score was not reported in the abstract.
2. **PMID 38673531** (*J Clin Med*, Apr 2024; 13(8); Aragón-Vela J; DOI: 10.3390/jcm13082258) — **New 2024 acute crossover trial:** 19 trained male triathletes (mean age 39.0 ± 4.25 y) completing three triathlons with DSW (Totum SPORT 30 AB, Laboratories Quinton International, S.L., Spain), isotonic placebo, or tap water. Peak net isometric force dropped post-exercise in placebo (p = 0.045) and tap water (p = 0.026) but not in DSW (p = 0.121); countermovement vertical jump did not differ across conditions. Note: tests a commercial seawater ampoule rather than specifically Mg-enriched desalinated BDSW.
3. **PMID 31137724** (*Mar Drugs*, May 2019; 17(5); Higgins MF; DOI: 10.3390/md17050309) — **2019 crossover backfill:** Double-blind, placebo-controlled trial in 9 recreational male soccer players (22 ± 1 y); 1.38 ± 0.51 L deep ocean mineral water vs placebo (both with 6% sucrose) during 2 h recovery improved high-intensity intermittent running capacity by ~25% without differences in lactate, glucose, or urine osmolality.

### Safety & Regulatory Watch
- No new PubMed adverse-event, toxicity, or hypermagnesemia alerts linked to oral deep-sea drinking water were identified for 2024–2026.
- Web search identified no specific FDA warnings, product recalls, or EFSA safety alerts targeting deep-sea water or BDSW beverages during 2024–2026.

### Rationale for Maintaining Tier 3
All newly identified trials remain small (n=9–48 completers), short-duration (acute to 8 weeks), surrogate- or function-focused, and heterogeneous in mineral formulation (desalinated Mg-enriched extracts vs commercial seawater vs DOM). Without large, prospectively registered multi-center RCTs, a dedicated meta-analysis, or hard clinical aging/cardiometabolic endpoints, **Tier 3 remains appropriate**.

```json
{
  "new_pmids": [
    "42860741",
    "38673531",
    "31137724"
  ]
}
```