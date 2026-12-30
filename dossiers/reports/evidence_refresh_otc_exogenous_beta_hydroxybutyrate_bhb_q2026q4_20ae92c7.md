<!-- task_key=evidence_refresh:otc:exogenous_beta_hydroxybutyrate_bhb:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## Living-Evidence Refresh — Exogenous Beta-Hydroxybutyrate (BHB) (OTC)

**Verdict: `CONFIRMED` at Tier 3** (review window through December 2026).

### Retrieval Note
The pre-fetched PubMed payload returned `HTTP Error 429: Too Many Requests`. Live NCBI PubMed `esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` queries succeeded and verified all 8 existing `current_pmids` plus 78 recent human trial/meta-analysis records (`2024/06/01`–`2026/12/31`), a targeted aging/cardiometabolic/safety PubMed query (33 records), and a safety/EFSA query (15 records).

### Baseline Context (Already Indexed)
Existing citations already capture the core Tier 3 profile: the cognition meta-analysis (`PMID: 42063954`, 2026, *Front Nutr*; 38 studies / 1,602 participants, 29 protocols / 1,117 in MA, SMD = 0.29, 95% CI 0.16–0.41, p < 0.001), acute older-adult skeletal muscle power (`PMID: 41644499`, 2026, *Acta Physiol*), 2-week KE crossover in T2D/HFpEF (`PMID: 39162035`, 2024, *Circulation*), T2D glycemic control (`PMID: 37991451`, 2024), glucose meta-analysis (`PMID: 35380602`, 2022), 28-day tolerability (`PMID: 31655093`, 2019), metabolism (`PMID: 29163194`, 2017), and EFSA's 2022 novel food opinion on BHB salts (`PMID: 36254193`).

### Key New Verified Findings (Add to Atlas)
- **`PMID: 42263845` (2026 Sep, *Metabolism*)**: DBPC crossover in 18 older men with overweight (70.2 ± 3.5 y, BMI 27.2 ± 1.5 kg/m²). Acute KME (395 mg/kg; peak β-OHB 2.9 ± 0.4 mmol/L) altered brain insulin-induced CBF responses across 10 clusters and modestly improved attention/psychomotor speed (reaction time −9 ms, 95% CI −18 to −1 ms, p = 0.029) without memory/executive gains, while lowering resting whole-brain CBF (−4.7 mL/100 g/min, p < 0.001).
- **`PMID: 41315088` (2026 Mar, *Diabetologia*)**: Two randomized crossover trials in T2D (NCT05263401, NCT05581043; n = 14 and n = 10). Pre-meal KE (30 g) and KS (30 g) lowered postprandial glucose iAUC by 36% (95% CI 14–57%) and 22% (95% CI 1–44%), respectively; both lowered NEFA and ghrelin, and KE reduced triglycerides, with dose-dependent effects. Mild transient GI symptoms (nausea, diarrhea) occurred; no SAEs.
- **`PMID: 40243975` (2025 Dec, *JACC Heart Fail*, KETO-HFpEF, NCT04633460)**: Randomized crossover acute KE trial in 20 symptomatic HFpEF patients (71 ± 8 y). Resting cardiac output rose (+0.6 L/min, 95% CI 0.3–1.0) and estimated LV filling pressure (E/e') fell, **but both coprimary functional endpoints were null**: peak VO₂ (10.4 ± 3.6 vs 10.5 ± 4.0 mL/kg/min, p = 0.75) and constant-intensity time to exhaustion (9.7 ± 7.3 vs 8.7 ± 4.4 min, p = 0.51).
- **`PMID: 41839727` (2026 Mar, *Physiol Rep*)**: DBPC crossover of 5-day thrice-daily KME (15 enrolled, 13 completers). Acutely raised Tc-99-DTPA GFR (+6.0 mL/min, p = 0.002) and urinary Na⁺ (+69 μmol/min, p < 0.0001) while lowering urinary K⁺ (−31 μmol/min, p < 0.0001); 24-h urine electrolytes were unchanged.

### Corroborating Context & Safety Watch
- **Physiology & null recovery**: `PMID: 40349325` (2026 Mar, *J Physiol*; n = 20 young adults) confirmed dose-dependent acute resting gCBF reductions (−10.6% Low-KME, −14.6% High-KME at 45 min; −19.1% High-KME at 120 min) tracking lower end-tidal CO₂. `PMID: 42958814` (2026 Dec, *J Sports Sci*) meta-analysis (16 studies, 7 pooled) showed null soreness, glycogen, and CK recovery effects. A small 31-day single-blind runner RCT (`PMID: 41773904`, 2026 Aug; n = 18, 90 g/day KME) showed faster Stroop/Switching and −15% glycemia with null 5-km performance.
- **Regulatory/safety**: No newer EFSA opinion superseding `PMID: 36254193` (2022) and no new FDA safety alert or ban were identified.

### Tier Rationale
Tier 3 remains accurate. Upgrade to Tier 2 is **not** justified because large, multi-month RCTs with hard aging, frailty, cognitive-decline, or cardiovascular outcomes remain unpublished (trials such as KETO-AHF `PMID: 40789530` and SCD `PMID: 41673697` are still protocol/design stage), and acute HFpEF exercise endpoints were null. Downgrade to Tier 4 is also unwarranted given consistent acute/short-term metabolic and modest cognitive signals with acceptable short-term tolerability.

```json
{
  "new_pmids": [
    "42263845",
    "41315088",
    "40243975",
    "41839727"
  ]
}
```