<!-- task_key=evidence_refresh:otc:lipisperse_dispersed_pea_levagen:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 1. Pre-Fetched Batch Audit (Query Disambiguation)
All 8 pre-fetched PMIDs (`43244302`, `43240331`, `43237017`, `43235081`, `43226217`, `43218085`, `43200520`, `43185866`) are off-target due to the acronym **PEA** matching *Pisum sativum* (garden pea), botanical species (*Cajanus cajan*, *Clitoria ternatea*), tunnel-boring particulate matter, and a local anaesthetic case report. None were retained. Live NCBI PubMed `esearch`/`esummary`/`efetch` checks (2024–2026) were executed specifically for **Levagen+**, **LipiSperse**, and **palmitoylethanolamide**, alongside regulatory/safety web checks.

### 2. Baseline Evidence Check (`current_pmids`)
The existing **Tier 2** anchor remains valid, led by the 2025 *Nutr Rev* meta-analysis (PMID `39798151`; 18 RCTs, n = 1,196), reporting pain reductions at 6 weeks (SMD −0.9, 95% CI −1.60 to −0.31), 8 weeks (SMD −0.98, 95% CI −1.61 to −0.36), and 24–26 weeks (SMD −1.16, 95% CI −2.15 to −0.17), supported by existing Levagen+ trials in migraine (`38399360`), URTI (`37892528`), sleep (`34522787`), and negative muscle-damage recovery (`39086058`).

### 3. Newly Verified Key PubMed Additions (`new_pmids`)
- **PMID `39910730`** (*Women Health*, 2025 Mar; direct **Levagen+**): Double-blind, placebo-controlled crossover RCT for acute menstrual pain (300 mg at onset; optional 2nd dose at 2 h). Significant NRS pain reductions vs. placebo at 1 h (p = 0.045), 1.5 h (p = 0.009), 2 h (p = 0.015), and 2.5 h (p = 0.039); no differences in rescue medication, treatment satisfaction, or adverse events.
- **PMID `41049366`** (*Front Nutr*, 2025; direct **Levagen+®**): 6-week double-blind crossover RCT (600 mg/day, n = 16 female students; no COI declared). SDNN HRV increased (+9.70 ± 6.02 vs. −5.72 ± 3.14 ms, p = 0.024); RMSSD (p = 0.087), positive/negative affect (p = 0.78 / 0.95), and salivary cortisol (p = 0.70) were non-significant. Exploratory due to small sample size.
- **PMID `41664677`** (*J Diabetes Metab Disord*, 2026 Jun): Systematic review and meta-analysis of PEA in diabetic neuropathic pain (3 studies, n = 188). Reported pooled pain reduction SMD −5.44 (95% CI −8.47 to −0.41, p = 0.0004) with mild, self-limited adverse events, though extreme heterogeneity (I² = 96%) and combination formulations limit certainty.
- **PMID `43062473`** (*J Anesth*, 2026 Nov): Active-comparator double-blind RCT (n = 120) comparing oral micronized PEA (600 mg q12h) vs. ibuprofen (600 mg q12h) after ESWL. Early 2 h VAS scores were comparable (p = 0.091), but PEA was inferior at 12–48 h (p < 0.001) with more rescue analgesia (76.7% vs. 58.3%, p = 0.032) and higher cumulative opioid use (10.7 ± 2.2 vs. 9.4 ± 1.8 mg, p = 0.003); GI discomfort was markedly lower with PEA (1.7% vs. 21.7%, p < 0.001).

### 4. Additional 2024–2026 Context (Live-Verified)
- **PMID `42661049`** (*Pflugers Arch*, 2026 Aug; Levagen+ 2×350 mg/day, n = 10, NCT05753111): Mechanistic crossover muscle-biopsy study showing partial attenuation of post-eccentric-exercise lipid-mediator declines.
- **PMID `42635976`** (*J Back Musculoskelet Rehabil*, 2026 Aug): 12-week knee osteoarthritis RCT; primary WOMAC endpoint at Week 12 was non-significant vs. placebo (p > 0.05), with a post-hoc PEA-HD responder rate of p = 0.034.
- **PMID `38398813`** (*Nutrients*, 2024 Feb; Levagen+ 700 mg/day, n = 39, Gencor-funded) and **PMID `38844675`** (*Sports Med Open*, 2024 Jun; Levagen+ 350 mg/day, n = 48 ITT, Gencor-funded): Higher BDNF (p = 0.0057) and fewer PAL errors (p = 0.0287); neutral lean-mass gains with resistance training.

### 5. Safety, Regulatory Status & Tier Verdict
No 2025–2026 hepatotoxicity signals, serious adverse events, recalls, or FDA/EFSA/TGA safety alerts were found. Australia's TGA Poisons Standard maintains Schedule 6 therapeutic-use exemptions for oral PEA. Overall, new evidence reinforces symptom-level pain/autonomic signals and favorable GI tolerability without hard longevity endpoints, while mixed 2026 trial data (null primary knee OA endpoint; inferior to ibuprofen at 12–48 h post-ESWL; I² = 96% in DNP) argue against upgrading. **Verdict: Tier 2 CONFIRMED.**

```json
{
  "new_pmids": [
    "39910730",
    "41049366",
    "41664677",
    "43062473"
  ]
}
```