<!-- task_key=evidence_refresh:otc:glycine_propionyl_l_carnitine_gplc:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

Because the pre-fetched recent PubMed query hit HTTP 429, live NCBI E-utilities searches (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) were executed directly across 2022–2027 (plus all-time GPLC indexing) alongside FDA/EFSA safety checks. No newly published human RCTs, meta-analyses, or regulatory safety alerts specifically targeting **glycine propionyl-L-carnitine (GPLC)** justify changing Tier 3.

### 1. Recent GPLC Literature (2022–2027)
- A PubMed search for `glycine propionyl-L-carnitine`, `GlycoCarn`, `glycine propionyl carnitine`, and `GPLC` (2022–2027) returned 5 hits: 4 were unrelated acronym collisions (geopolymer concrete, electrocatalyst, nanocarrier, ultrasonics).
- The sole relevant recent record is **PMID 42232577** (*Front Nutr*, 2026, epub 2026-05-18), a narrative review of GlyNAC and exercise in aging/sarcopenia that briefly notes GPLC may support anaerobic performance and reduce lactate accumulation, while explicitly cautioning that findings are mixed and require confirmation in older cohorts.
- Across all publication years, only 14 PubMed records explicitly mention GPLC/GlycoCarn.

### 2. Missing Earlier GPLC Human Trials (Added / Noted)
- **PMID 20459623** (*J Int Soc Sports Nutr*, 2010; verified in pre-fetch and live): Double-blind crossover RCT (n = 19 resistance-trained men) comparing GlycoCarn with three multi-ingredient pre-workout supplements and placebo. Muscle StO2 at exercise onset was higher with GlycoCarn vs. SUPP2 (p = 0.02), with a non-significant 13.7% MDA drop and 3.3% higher total volume load vs. placebo, but **no statistically significant benefit** on NOx, lactate, HR, RPE, or acute upper-body performance (p > 0.05).
- Additional older baseline GPLC trials verified live (not in `current_pmids`, cited here as historical context): **PMID 18053183** (2007 crossover, n = 15, 4 weeks, higher plasma NOx, p = 0.0008, 11/15 responders) and **PMID 19266389** (2009 RCT, n = 32, 8 weeks, lower resting MDA, p = 0.044, minimal effect on exercise-induced oxidative stress).

### 3. Existing Tier 3 Anchors & Dose Nuance
- Existing GPLC sports-performance trials remain small, short-term, and mixed, including dose-dependent paradoxical effects (**PMID 20979659**, 2010: n = 45, 4 weeks; 1.5 g/d reduced net lactate per unit power by 24%, whereas 3.0–4.5 g/d lowered power output and increased decrement by 15–20%).
- Stronger clinical evidence rests on **propionyl-L-carnitine (PLC)** rather than GPLC itself: the 2021 Cochrane review (**PMID 34954832**, 12 RCTs, n = 1,423) reported moderate-certainty mild-to-moderate walking distance gains vs. placebo in intermittent claudication (ACD +50.86 m; ICD +32.98 m; 1–2 g/d oral or IV), with no RCTs vs. standard therapy.
- Adjacent 2024 update: **PMID 39279185** (*J Sex Med*, 2024, network meta-analysis, 15 RCTs, n = 1,000 men with ED) ranked PLC + acetyl-L-carnitine + sildenafil highest vs. placebo (SUCRA 97%) and improved sildenafil efficacy in organic ED. This evaluates combination PLC+ALC as a PDE5i adjunct, not GPLC monotherapy.

### 4. Safety, TMAO & Regulatory Watch
- No FDA or EFSA safety alerts, recalls, warnings, or bans specifically target GPLC or PLC (2024–2026).
- Class-relevant pharmacokinetic caution: **PMID 41243468** (*Mol Nutr Food Res*, 2025, epub 2025-11-16) gave healthy volunteers oral carnitine or acetylcarnitine (0.5 or 1.5 g) and found low absorption and ~90% conversion to TMAO, reaching ~50 µM plasma concentrations previously linked to adverse cardiovascular outcomes. Likewise, a 2026/2027 metabolomics meta-analysis (**PMID 42435338**, *Biol Res Nurs*, epub 2026-07-11) linked higher circulating TMAO (HR 1.70, 95% CI 1.45–2.00) and TML (HR 2.03, 95% CI 1.19–3.44) to MACE in CHD, though circulating L-carnitine itself was not significantly associated. Neither study tested GPLC directly, so Tier 3 caution remains appropriate without downgrading.

### Newly Added Verified PMIDs
42232577, 39279185, 41243468, 20459623.

```json
{
  "new_pmids": [
    "42232577",
    "39279185",
    "41243468",
    "20459623"
  ]
}
```