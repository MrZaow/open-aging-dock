<!-- task_key=evidence_refresh:otc:se_methylselenocysteine:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3) — Q1 2027 Living-Evidence Watch

The pre-fetched PubMed payload returned HTTP 429, so live NCBI PubMed E-utilities queries were run for 2024–2027 (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`): **86** records matched Se-methylselenocysteine/MSC terms (**37** human/clinical/safety-filtered; **32** broad trial/human-filtered), cross-checked against Europe PMC (**269** hits). **0** new EFSA selenium tolerable upper intake level (UL) opinions appeared in PubMed for 2024–2027. A separate all-time MSC trial-tag query hit HTTP 429, so findings reflect the 2024–2027 watch window plus live verification of all 8 `current_pmids`.

### Status of Current Anchor Evidence
All 8 `current_pmids` (`28412747`, `21846796`, `30187284`, `31838377`, `38286852`, `42589275`, `36698500`, `29376219`) were verified live.
- **Highest human MSC trial (already indexed):** PMID `42589275` (24 Jul 2026, *Int J Mol Sci*, DOI `10.3390/ijms27156618`) — randomized, double-blinded Phase Ib trial in 9 metastatic cancer patients receiving 1,600 μg/day × 4 wk then 6,400 μg/day × 4 wk of MSC, L-selenomethionine (SLM), or sodium selenite (SS). No dose-limiting toxicities occurred (grade 1–2 adverse events, mainly GI). Mean 8-week plasma Se reached 4.14 μM with MSC vs 27.2 μM with SLM and 3.90 μM with SS. No significant changes occurred in PBMC DNA damage or intracellular glutathione; mean plasma selenoprotein P shifted from 3.74 to 4.66 and 5.13 mg/L (p = 0.136 and 0.104).
- **Speciation & regulatory anchors (already indexed):** PMID `38286852` (May 2024, *Anal Bioanal Chem*, DOI `10.1007/s00216-024-05141-y`) showed that at 400 μg/day × 28 days in cancer patients, MSC mainly contributed to the regulated selenoprotein pool (SELENOP p = 5.8 × 10⁻⁴) and selenosugar-1, whereas ~45% of SeMet's SELENOP-fraction increase reflected non-specific incorporation. EFSA's adult UL remains **255 μg/day** (including pregnant and lactating adults), derived from a 330 μg/day SELECT alopecia LOAEL with UF 1.3 (PMID `36698500`, Jan 2023).

### Newly Verified 2025–2026 PMIDs Added (4)
1. **PMID `41781346`** (18 Mar 2026, *J Agric Food Chem*, DOI `10.1021/acs.jafc.5c17970`, review 2004–2025): Synthesizes L-Se-MSC bioactivities, safety, and applications; explicitly concludes that well-designed confirmatory human trials are still required.
2. **PMID `40600186`** (Jun 2025, *Med Rev (2021)*, DOI `10.1515/mr-2024-0065`, review): Notes that nearly a dozen human trials of SeMet/Se-yeast refuted preventive efficacy in Se-adequate populations; distinguishes MSC as a proximal methylselenol precursor while emphasizing unmet clinical validation.
3. **PMID `42581651`** (2 Dec 2026, *Am J Epidemiol*, DOI `10.1093/aje/kwag189`, Phase III post-intervention analysis of SELECT, NCT00006392): In 34,887 men aged ≥55 (341,697 person-years; Medicare through 2019, NDI through 2024), 200 μg/day **L-selenomethionine** showed small-case-count higher risks for Hodgkin lymphoma, multiple myeloma, and amyotrophic lateral sclerosis, near-null associations for leukemia, NHL, and Parkinson's disease, and lower risks for melanoma and colorectal cancer. *Critical distinction:* this signal pertains to L-selenomethionine, not MSC, so it does not re-tier MSC directly—but it reinforces caution against unnecessary chronic high-dose organic selenium supplementation in replete adults.
4. **PMID `41939187`** (2026, *Front Nutr*, DOI `10.3389/fnut.2026.1803630`, 90-day Sprague-Dawley rat study): Doses of 0.25–0.75 mg/kg bw/day improved gut microbiota and serum indices, whereas 2.25 mg/kg bw/day caused irreversible hepatosplenic injury in female (not male) rats via the gut microbiota–metabolite axis. Preclinical and supraphysiologic, supporting dose-bounded caution.

Other 2025–2026 MSC hits were preclinical/in vitro only (e.g., mouse acute PK/metabolomics PMID `42904980`, senescent human fibroblasts PMID `40418552`, LPS sepsis mice PMID `42134291`, PDAC cells PMID `42551763`).

### Rationale for CONFIRMED
No new human longevity/aging RCT, MSC-specific meta-analysis, or EFSA UL revision changes MSC's evidence class. **Tier 3 remains accurate**; monitor whether future trials test MSC specifically for aging endpoints or evaluate sex-specific toxicity.

```json
{
  "new_pmids": [
    "41781346",
    "40600186",
    "42581651",
    "41939187"
  ]
}
```