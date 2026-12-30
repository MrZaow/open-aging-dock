<!-- task_key=evidence_refresh:otc:alpinia_galanga_extract_e_ag_01:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## Verdict: CONFIRMED (Tier 3 — OTC)

No newly published independent human RCT, systematic review/meta-analysis, longevity-endpoint trial, or regulatory safety alert between 2024 and December 2026 justifies revising **Alpinia galanga Extract (E-AG-01 / EnXtra®)** from **Tier 3**.

### 1. Live PubMed Surveillance (2024–2026)
Because the pre-fetched PubMed batch hit HTTP 429, targeted searches and `esummary.fcgi`/`efetch.fcgi` lookups were executed live with backoff against NCBI E-utilities (plus verification of all 8 existing `current_pmids`: `28910196`, `32412358`, `35114741`, `37143784`, `39770491`, `32069429`, `16414224`, `30069222`).

**Two newly verified PubMed additions (`new_pmids`):**
- **PMID 39488240** (*Complement Ther Med*, Dec 2024; doi:`10.1016/j.ctim.2024.103107`; `TCTR20230131004`): Exploratory double-blind, placebo-controlled RCT (n = 66) of a 5-plant combined extract (4,500 mg/day for 7 days) containing *Citrus aurantifolia*, *Tiliacora triandra*, *Cannabis sativa*, *Alpinia galanga*, and *Piper nigrum* in long COVID. CRP was unchanged (MD -0.05 mg/L, 95% CI -0.49 to 0.39); total symptom score fell (MD -4.00, 95% CI -7.58 to -0.42), alongside lower moderate-to-severe fatigue (RR 0.25, 0.08–0.81) and post-exertional malaise (RR 0.35, 0.16–0.78), with mostly mild, self-limiting adverse events. Multi-herb design prevents attributing efficacy or safety to *A. galanga* alone.
- **PMID 41777984** (*Cureus*, Jan 2026; doi:`10.7759/cureus.102674`): Narrative review of natural compounds for cognitive and physical performance including *Alpinia galanga*; highlights that heterogeneity in extract standardization, dosing, and study design limits definitive conclusions.

**Screened out (non-core / preclinical / wrong matrix):** `39770491` (already tracked, Dec 2024 mouse sleep study), `41599361` (Jan 2026 *Molecules* broad Zingiberaceae dietary-supplement review), `41321790` (2025 *Kidney Dis* rat gentamicin-nephrotoxicity study using essential oil rather than E-AG-01), `43032055` (Nov 2026 genomic authentication), `43093372` (Nov 2026 anticancer pharmacology review), `41176135` (Feb 2026 ethnopharmacology comparison), and `39353308` (Dec 2024 anticancer review).

### 2. Notable Non-PubMed-Indexed 2026 Clinical Trial
- **Pandit KD et al., May 2026** (*Open Access Journal of Clinical Trials*, Vol. 18, Art. 591228; doi:`10.2147/OAJCT.S591228`; **0 hits in PubMed/MEDLINE**).
- Verified via ClinicalTrials.gov v2 API (**NCT06560008**, also `CTRI/2024/09/073338`): completed March 21, 2025; actual enrollment **n = 128**; sponsor **Vedic Lifesciences Pvt. Ltd.** (with OmniActive Health Technologies authors). Quadruple-blind two-stage design (acute single-dose 4-way crossover + 28-day sub-acute parallel stage) comparing EnXtra® 300 mg, caffeine 200 mg, EnXtra® 300 mg + caffeine 200 mg, and placebo (MCC 300 mg) on Jin Fan Attention Network Test alertness (primary outcome) and Samn-Perelli fatigue in healthy adults.
- **Why Tier 3 holds:** Industry-sponsored (same commercial ecosystem as `28910196` and `32412358`), published in a non-PubMed-indexed journal, no independent academic replication or meta-analysis, and acute/short-term alertness endpoints in young adults rather than aging/longevity outcomes. Prior 2023 crossover papers by Eraiah et al. (`10.31031/ACAM.2023.07.000669`, `10.29011/2577-2201.100209`) also remain outside PubMed.

### 3. Safety & Regulatory Watch
- No FDA safety alerts, recalls, or hepatotoxicity signals identified for *A. galanga* extract / E-AG-01 (2024–2026).
- No new EFSA, ANSES, BfR, Health Canada, or TGA warnings or novel-food restrictions (cataloged as a traditional food ingredient in the EU Novel Food Catalogue).
- No new human PK or drug-interaction trials resolved the in vitro CYP3A4/CYP2D6 mechanism-based inhibition flag (`16414224`).

### 4. Remaining Evidence Gaps
1. Independent, non-manufacturer-sponsored RCTs in older adults.
2. Systematic review / meta-analysis specific to standardized E-AG-01.
3. Human CYP3A4/CYP2D6 clinical DDI studies and >12-week chronic safety data.

```json
{
  "new_pmids": [
    "39488240",
    "41777984"
  ]
}
```