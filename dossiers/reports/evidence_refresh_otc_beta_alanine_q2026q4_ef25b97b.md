<!-- task_key=evidence_refresh:otc:beta_alanine:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## Verdict: CONFIRMED (Tier 2 — with regulatory safety note for future copy review)

Recent 2024–2026 PubMed evidence (including the pre-fetched 2026 meta-analysis `43155808` and additional NCBI-verified trials/reviews) reinforces rather than upgrades or invalidates **Tier 2** positioning for OTC **Beta-Alanine**. Ergogenic benefits remain modest and task-specific, while hard aging, strength/frailty, and cognitive endpoints lack compelling support.

### 1. Pre-Fetched 2026 Feed Triage
- **Relevant (`43155808`, Sun et al., *BMC Sports Sci Med Rehabil*, Sep 2026):** Three-level meta-analysis of 14 RCTs (n = 268 team-sport athletes). Small benefit on high-intensity intermittent exercise (HIIE; Hedges' *g* = 0.33, 95% CI 0.09–0.58, *p* = 0.011; **low certainty**), uncertain effect on post-exercise blood lactate (*g* = −0.15, 95% CI −0.51 to 0.21, *p* = 0.403; very low certainty). Exploratory meta-regression linked performance to duration (+0.155/week, *p* = 0.042) and cumulative dose (+0.444/100 g, *p* = 0.040), not daily dose.
- **Excluded as off-topic:** `43152973` (vascular dementia glutamate transporters), `43148836` (fish oil + fiber), `43143349` / `43143342` (food flavoromics / pike curing), `43097810` (cadmium in gastropods), `43094220` (multi-ingredient commercial energy drink), `43091685` (ophthalmic glaucoma drops).

### 2. Additional Verified PubMed Evidence (2024–2026)
- **Null Repeated Sprint Meta-Analysis (`41971372`, Liang et al., *Front Nutr*, Mar 2026):** Multilevel meta-analysis of 17 RCTs found no significant effect on mean RSA (SMD = −0.018, *p* = 0.841), peak RSA (SMD = 0.205, *p* = 0.130), or fatigue decrement (SMD = −0.020, *p* = 0.929).
- **Network Meta-Analysis vs. Creatine (`42384726`, Bai et al., *J Int Soc Sports Nutr*, epub Jul 2026):** Across 52 RCTs (PEDro ≥ 6), creatine monotherapy yielded the most consistent anaerobic/sprint/jump/RSA gains; beta-alanine effects were non-significant or context-specific, and co-supplementation offered **no synergistic benefit** over creatine alone.
- **Midlife/Older-Adult Tolerability RCT (`39800667`, Matthews et al., *Obesity*, Feb 2025):** Feasibility RCT in 27 adults with overweight/obesity (mean age 58 ± 10 y, 44% female) taking 4.8 g/day sustained-release beta-alanine for 3 months. Good adherence (0.92 vs. 0.91 placebo) and side effects at/below baseline, with low probability of changing cardiometabolic, cardiovascular, hepatic, or renal markers.
- **Supporting context (not added to `new_pmids`):**
  - `42370349` (*Front Nutr*, Jun 2026; 11 RCTs, n = 312 women): TTE improved (SMD = 0.49, 95% CI 0.20–0.79, *p* = 0.001, I² = 0%), but peak power, anaerobic, VO₂max/peak, and body fat were imprecise; **very low certainty** across all outcomes.
  - `40999397` (*BMC Endocr Disord*, Sep 2025; 8 RCTs, n = 377 prediabetes/T2DM): FBG (SMD = −0.53) and HbA1c (SMD = −0.36) declined, but fixed-effects pooling combined **carnosine and beta-alanine**, limiting isolated inference.
  - `39832765` (*Int J Sports Med*, May 2025; n = 13 men): 14 weeks of 6.4 g/day + HIIT failed to improve serum BDNF or Stroop performance.
  - `39032921` (*Int J Sport Nutr Exerc Metab*, Nov 2024; 18 studies, n = 331 young men): ES 0.39 overall (*p* = 0.01), driven by 4–10 min maximal efforts (ES 0.55, *p* = 0.03).
  - Baseline anchor `39724872` (already indexed; *J Aging Phys Act*, Aug 2025; 5 studies, n = 163, mean age 69.1 y) still summarizes the older-adult gap: exercise capacity may improve, muscle strength/functional performance do not appear improved.

### 3. Regulatory / Safety Watch (Flag for Next Copy Pass)
- **German BfR Opinion No. 046/2026 (19 Aug 2026)** ([bfr.bund.de](https://www.bfr.bund.de/stellungnahme/beta-alanin-in-nahrungsergaenzungsmitteln-und-angereicherten-lebensmitteln)) found insufficient human data to set a formal UL for isolated beta-alanine. To minimize paresthesia, BfR notes single doses **< 400 mg** (total **< 1.2 g/day** divided with meals) are low-risk for healthy adults, recommends limiting use to **< 12 weeks** due to scarce long-term data, and advises explicit warning labels against use by children, adolescents, pregnant/breastfeeding women, and **adults aged ≥ 65 years**.
- This is a precautionary labeling/data-gap opinion rather than newly demonstrated organ toxicity, so **Tier 2** remains intact; consider reflecting the BfR 046/2026 precaution in `safety_en`/`safety_fr` during the next editorial refresh. No comparable FDA sweeping ban/alert specifically targeting beta-alanine paresthesia was identified.

```json
{
  "new_pmids": [
    "43155808",
    "41971372",
    "42384726",
    "39800667"
  ]
}
```