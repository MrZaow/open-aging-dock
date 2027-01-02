<!-- task_key=evidence_refresh:otc:microencapsulated_sodium_butyrate_colonic_releas:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh — Microencapsulated sodium butyrate (colonic-release)

**Verdict: CONFIRMED (Tier 3 retained)**

A targeted NCBI PubMed watch (2024–2027; compensating for the pre-fetch HTTP 429 rate limit on `pubmed_recent`) plus a regulatory/safety check identified new synthesis, adjunctive-trial, and erratum records, none of which justify changing Tier 3 or altering the core evidence claim.

#### 1. Key New Records Added to `new_pmids`
- **PMID 42646603** (*Med Sci (Basel)*, Aug 2026 — PRISMA 2020 systematic review, PROSPERO CRD420261437741): Synthesizes 22 studies in ulcerative colitis (10 clinical trials, 1 prospective observational study, 11 preclinical). Oral sodium butyrate—especially microencapsulated forms—showed encouraging adjunctive effects on remission, disease activity, and inflammatory biomarkers in adult UC, while pediatric IBD evidence remained inconsistent and rectal enema outcomes were variable. Authors explicitly conclude that larger, standardized RCTs are needed before routine clinical implementation, directly reinforcing Tier 3.
- **PMID 43063611** (*Clin Nutr*, Dec 2026 — DB-RCT 2×2 crossover, NCT06432569): In 44 completers with IBS-D/IBS-M, combined sodium butyrate plus palmitoylethanolamide (BP 3:1) for two 6-week periods improved bloating (p = 0.020), stomach gurgling (p = 0.014), and nausea (p = 0.030) vs placebo, with a non-significant IBS-SSS reduction (p = 0.070), no change in intestinal permeability, and placebo-comparable tolerability. Co-formulation prevents attributing effects solely to microencapsulated butyrate.
- **PMID 40649157** (*J Clin Med*, Jul 2025 — single-center prospective cohort, N = 122): Prostate cancer patients receiving microencapsulated sodium butyrate (3 tablets/day from 1 week pre-RT to 4 weeks post-RT) showed reduced abdominal pain vs pre-RT at 1 month post-RT (94.2% vs 81.6%, McNemar p < 0.002). Single-arm design limits causal strength.
- **PMID 42386868** (*Sci Rep*, Jul 2026 — Published Erratum, PMC13324513): Correction to existing anchor **PMID 41974937** (`10.1038/s41598-026-47309-9`). Full erratum text confirms it solely fixed inverted author given/family name typesetting; clinical data, endpoints, and conclusions are unchanged.

#### 2. Additional Context Checked (Not Needed in `new_pmids`)
- **PMID 41238998** (*Dig Dis Sci*, May 2026 — review): Emphasizes that clinical outcomes depend on the specific microencapsulation matrix, release profile, and dose.
- **PMID 40078388** (*Front Med (Lausanne)*, 2025 — retrospective, N = 59 SUDD): Delayed colonic-release butyrate (400 mg/day × 3 months) lowered pain scores; mild adverse events occurred in 3/59 (5.08%).
- **PMID 40566555** (*Life (Basel)*, May 2025 — single-center RCT, N = 88 pediatric IBD): MSB 150 mg/day × 12 weeks achieved higher remission (81.82% vs 47.73%, p < 0.001) and lower CRP (18.14 ± 11.19 vs 57.00 ± 33.28 mg/L, p < 0.001) with no adverse effects; broader review (PMID 42646603) still classifies pediatric IBD evidence as inconsistent.
- **PMID 40123849** (*J Nutr Metab*, 2025 — small DB-RCT, N = 36 active UC): Lowered partial Mayo score, ESR, NLR, and HADS/GHQ scores over 12 weeks (note: abstract prints "600 mg/kg", likely a unit typo for mg/day).
- **PMID 42674291** (*Brain Behav Immun*, Jan 2027 — SR/meta-analysis, 7 RCTs, N = 385): SCFA-modulating interventions reduced depressive symptoms (overall SMD −0.74, 95% CI −1.10 to −0.37, I² = 64%), with direct sodium butyrate subgroup SMD −0.84, though subgroup differences were non-significant (p = 0.44) and heterogeneity across FMT/taVNS/probiotic modalities limits specificity.

#### 3. Safety, Regulatory & Aging-Relevance Check
- Existing anchor trials (**41422374**, **41974937**, **41880673**, **40565024**, **40167641**, **39797089**, **27510655**) remain intact with no retractions or substantive corrections.
- No 2025–2026 FDA or EFSA safety alerts, bans, or withdrawals specific to sodium butyrate dietary supplements were identified. Adverse events across newly reviewed human studies were absent or mild and comparable to placebo.
- No new human lifespan, mortality, or standardized healthspan-aging RCTs emerged; **Tier 3** remains accurate.

```json
{
  "new_pmids": [
    "42646603",
    "43063611",
    "42386868",
    "40649157"
  ]
}
```