<!-- task_key=evidence_refresh:otc:panduratin_a_fingerroot_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh — Panduratin A (Fingerroot Extract, *Boesenbergia rotunda*)

**Review Date:** 2027-01-02 | **Verdict:** **CONFIRMED (Tier 3)** | **Scope:** OTC

#### 1. Search Scope & Methodology
Because the pre-fetched PubMed bundle returned HTTP 429, NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) were queried live with rate-limiting across 2024–2026 (`"panduratin A"`, `"Boesenbergia rotunda"`, `"Boesenbergia pandurata"`, `"fingerroot"`, `"Kaempferia pandurata"`), yielding 29 filtered clinical/safety/PK/review records (2024–2026), 2 RCT/systematic-review records, and 11 unfiltered late-2026 records (July–Dec 2026). All 8 baseline `current_pmids` were re-verified alongside the new hits. ClinicalTrials.gov and FDA/EFSA safety alerts were checked via web search.

#### 2. Key New Findings (2024–2026)
- **New Local/Topical Human RCT (`PMID 42828556`, *Support Care Cancer*, Oct 2026):** Prospective RCT of a *B. rotunda* extract-based mucoadhesive mouth gargle in head and neck cancer patients receiving concurrent chemoradiotherapy (n = 56, Sept 2024–Nov 2025, 73.98% adherence). Overall oral mucositis incidence at 6 weeks was lower vs control (30.4% vs 41.1%, p = 0.04), and week-3 lip swelling was lower (1.8% vs 14.3%, p = 0.03), with comparable other adverse events. **Relevance:** Demonstrates topical mucosal anti-inflammatory activity and tolerability, but does not test systemic oral longevity, AMPK, metabolic, or skin-aging endpoints.
- **Comprehensive Review (`PMID 40176912`, *Front Pharmacol*, 2025):** Updated synthesis of traditional uses, phytochemistry, pharmacology, toxicology, pharmacokinetics, and clinical applications of *B. rotunda*, confirming preclinical breadth without introducing new systemic aging RCTs.
- **Evidence-Integrity Flag — Retraction (`PMID 42336752`, *Biomed Pharmacother*, Aug 2026):** Retraction notice for preclinical paper `PMID 35217281` (*Biomed Pharmacother* 2022;148:112732, "Nephroprotective potential of Panduratin A against colistin-induced renal injury via attenuating mitochondrial dysfunction and cell apoptosis"). PubMed XML provides no retraction reason (refer to publisher DOI `10.1016/j.biopha.2022.112732`). **Atlas impact:** None — `35217281` is not among the 8 `current_pmids`. Flagged so future updates avoid citing it for renal claims.
- **Preclinical Liver/Antiviral Study (`PMID 41495803`, *Chin Med*, Jan 2026):** In HBV-infected human hepatocytes and 3D liver spheroids, panduratin A suppressed HBV DNA/cccDNA via HNF1α downregulation with minimal cytotoxicity. Other 2024–2026 studies remain preclinical (`PMID 39559852` DSS-colitis mice; `PMID 39990109` nanoemulsions in vitro; `PMID 40362555` UVA melanogenesis/fibroblasts in vitro).

#### 3. Baseline Evidence, Safety & Regulatory Status
- **Existing oral human RCTs remain unchanged:** `PMID 28421656` (2017, n = 92, 12 weeks, skin hydration/gloss/wrinkling, no elasticity difference vs placebo) and `PMID 32998148` (2021, n = 160 randomized / 138 completed, 4 weeks, 350 mg TID, functional dyspepsia, SFLDQ -7.1 ± 2.0 vs -3.7 ± 0.8, NNT 4.3; see also `PMID 37323050`).
- **PK & toxicology remain unchanged:** Low oral bioavailability in rats (~6% extract, ~9% pure, `PMID 39011542`; also `PMID 36994846`, `PMID 35649144`); 90-day Wistar rat NOAEL of 100 mg/kg/day for cyclodextrin-formulated extract (`PMID 38328737`). The core LKB1/AMPK/PPARα/δ metabolic hypothesis (`PMID 21320266`) still lacks human RCT validation.
- **Safety / registries:** No FDA or EFSA safety alerts or human DILI/hepatotoxicity signals identified for 2024–2026; no registered trials found on ClinicalTrials.gov.

#### 4. Conclusion
Current **Tier 3** classification remains accurate. No tier change or copy rewrite is warranted; append `42828556`, `40176912`, `42336752`, and `41495803` to the watch/reference log.

```json
{
  "new_pmids": [
    "42828556",
    "40176912",
    "42336752",
    "41495803"
  ]
}
```