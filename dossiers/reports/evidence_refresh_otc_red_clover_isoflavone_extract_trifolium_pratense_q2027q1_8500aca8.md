<!-- task_key=evidence_refresh:otc:red_clover_isoflavone_extract_trifolium_pratense:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day PubMed Watch — Red Clover Isoflavone Extract (*Trifolium pratense*)

**Verdict:** `CONFIRMED` at **Tier 3** (no change to tier or core verdict warranted).

#### 1. Baseline Coverage Check (`current_pmids`)
Live NCBI PubMed verification confirms that the existing Atlas citation list already captures the two strongest recent standalone red clover efficacy papers:
- **PMID 42269521** (*Eur J Obstet Gynecol Reprod Biol*, Aug 2026) — GRADE-assessed systematic review and meta-analysis of 9 RCTs (women aged 40–65; 37.1–160 mg/day isoflavones; 12 weeks to 12 months). Found a small-to-moderate, statistically significant reduction in hot-flush frequency vs placebo (**SMD = -0.446; 95% CI: -0.807 to -0.084; p = 0.016**), low risk of bias in most trials, and no detected publication bias.
- **PMID 39254422** (*Climacteric*, Dec 2024) — Prospective randomized placebo-controlled trial in postmenopausal women with dyslipidemia (red clover 40 mg isoflavones twice daily, n = 39 vs starch placebo, n = 36, 6 months). Showed significant improvements in Menopause Rating Scale (MRS), total cholesterol, LDL-C, triglycerides, and HDL-C at 3 and 6 months (except LDL-C and MRS urogenital score at 3 months).
- Earlier anchors already retained include the 2021 meta-analysis (**PMID 33920485**: 8 trials / 10 comparisons, WMD -1.73 hot flushes/day, p = 0.0292), LDL-lowering RCT (**PMID 25369831**), vascular inflammation trial (**PMID 35224058**), bioavailability note (**PMID 26073948**), and breast/thyroid safety reviews (**PMID 18380954**, **PMID 30132047**).

#### 2. Newly Verified 2024–2026 PubMed Evidence (`new_pmids`)
Live `esearch`/`esummary`/`efetch` screening across 2024–2027 (including broad human and safety/case-report queries) returned **no new standalone red clover human RCTs** beyond PMID 39254422, and no systemic regulatory withdrawal or hepatotoxicity cluster. Four verified records merit logging:
- **PMID 38722059** (*A A Pract*, May 2024 — Case Report): Cervical **epidural hematoma** after a cervical epidural block, assessed as most likely associated with daily red clover consumption. Single case report, so it does not shift Tier 3, but it reinforces pausing red clover before surgery or neuraxial/interventional procedures due to potential antiplatelet/bleeding effects.
- **PMID 38189863** (*Phytother Res*, Mar 2024 — Systematic Review & Meta-Analysis): Updated review of plant-derived menopause supplements (67 qualitative / 61 quantitative RCTs, including 6 red clover-derived supplements; ~76% fair/good quality, 24% low quality). Pooled supplements improved questionnaire scores and hot-flash frequency vs placebo, while flagging heterogeneous and suboptimal evidence quality.
- **PMID 41305622** (*Nutrients*, Nov 2025 — Crossover RCT): 8-week multi-ingredient polyphenol mixture (resveratrol, pomegranate ellagitannins, and red clover isoflavones; 78 postmenopausal completers). Showed a median 2.8-fold equol increase and clinically meaningful QoL gains (≥6.7-point Cervantes Scale reduction) primarily in equol producers (Psychic: 28%, p = 0.039; Menopause & Health: 24.1%, p = 0.004), driven by hot-flash reduction (p = 0.001). Multi-ingredient design precludes isolating red clover alone.
- **PMID 41642121** (*Food Funct*, Feb 2026 — Crossover RCT): Companion trial in non-medicated postmenopausal women (n = 90) using the same multi-extract blend. Lowered **urinary** TMAO and DMA vs baseline and placebo (strongest in urolithin A metabotype A + equol-producer clusters MC3/MC7, 39% of participants), with **no change in serum TMAO**. Exploratory and non-isolated.

#### 3. Additional Context & Scope Note
- **PMID 42722014** (*Climacteric*, Sep 2026) audited 201 UK menopause supplements and found red clover in 38.8% (most common phytoestrogen), highlighting wide commercial dose/formulation variability.
- **PMID 41735208** (*Curr Med Chem*, Aug 2026) reiterated conditional phytoestrogen benefits in estrogen-deficient states alongside caution where excess estrogen is undesirable.
- Search note: Initial web search confirmed EFSA baseline conclusions (no adverse effects on breast/uterus/thyroid at typical supplement doses, limited >1-year data) and routine contaminant checks; a follow-up web search hit a transient HTTP 429 rate limit, while all NCBI PubMed queries completed live.

#### 4. Conclusion
Evidence remains solidly aligned with **Tier 3**: modest, statistically significant symptom relief for menopausal hot flushes and supportive short-term lipid signals, zero human lifespan/hard longevity endpoints, substantial interindividual (equol-producer) and product-standardization variability, and a newly logged procedural bleeding case report (PMID 38722059) worth noting in future copy updates.

```json
{
  "new_pmids": [
    "38722059",
    "38189863",
    "41305622",
    "41642121"
  ]
}
```