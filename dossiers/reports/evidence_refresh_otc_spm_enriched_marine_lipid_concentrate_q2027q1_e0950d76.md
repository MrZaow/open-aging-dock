<!-- task_key=evidence_refresh:otc:spm_enriched_marine_lipid_concentrate:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

Live NCBI PubMed surveillance for `2024–2026` (plus verification of `current_pmids` via `esummary.fcgi`/`efetch.fcgi`) identified four directly relevant new publications not yet in the Atlas citation list—including one major new independent triple-blind RCT—and no new human safety alerts. Because the largest new randomized trial was null versus placebo on its primary intention-to-treat (ITT) comparison, the evidence remains **mixed and preliminary**, supporting retention of **Tier 3** (no upgrade to Tier 2, and not reduced to preclinical Tier 4 given existing human PK/biomarker studies and the small positive GAUDI knee osteoarthritis pilot).

### Newly Verified 2024–2026 Publications (`new_pmids`)

- **PMID `43229165` (Oct 2026, *BMC Complement Med Ther*, DOI: `10.1186/s12906-026-05630-w`, `NCT06063031`) — ARACOV-02 RCT (Key Null Trial):** Triple-blind, 1:1 randomized controlled trial in **144 adults** (mean age 50 ± 9 y; 82% women) with post-COVID-19 condition (>12 weeks) comparing an SPM-enriched marine oil supplement vs placebo, both paired with a 12-week asynchronous telerehabilitation program (HEFORA). **No statistically significant between-group differences were observed at 12 weeks (p > 0.05, ITT)** across EQ-5D-5L (primary endpoint), fatigue (FSS), dyspnea (mMRC), respiratory muscle strength (MIP/MEP), 6-minute walk test (6MWT; +37.82 m within-group in the SPM arm, p < 0.001), or limb strength. Similar within-group gains occurred in the placebo arm except for dyspnea; exploratory adherence-stratified analyses suggested larger gains among highly compliant participants. Authors declare no commercial competing interests for the supplement.
- **PMID `39457534` (Sep 2024, *Biomedicines*, DOI: `10.3390/biomedicines12102221`) — Post-COVID Dose-Comparison Study:** 12-week study in **53 adults** with Post-COVID Syndrome comparing 500, 1500, and 3000 mg/day of SPM-enriched marine oil against a no-product control. Serum 17-HDHA, 18-HEPE, and 14-HDHA increased and the pro-inflammatory:pro-resolutive lipid mediator ratio decreased (p < 0.05), with no differences across the three doses; fatigue (FSS) and dyspnea (mMRC) showed trends toward improvement. *Caveat:* non-placebo-controlled design and three authors are employees of Insud Pharma.
- **PMID `41406625` (Jan 2026, *Clin Nutr*, DOI: `10.1016/j.clnu.2025.11.014`) — Expert Panel Delphi Consensus:** Multidisciplinary consensus supporting the mechanistic rationale for integrating preformed SPMs or stable precursors into enteral nutrition, while explicitly calling for rigorous RCTs to confirm measurable clinical effects and dosing. *Caveat:* authors received honoraria from Nestlé Health Science and report multiple nutrition-industry ties.
- **PMID `40573125` (Jun 2025, *Nutrients*, DOI: `10.3390/nu17122014`) — Exercise Recovery Narrative Review:** Highlights a core translational limitation: commercial SPM-enriched marine oils primarily supply monohydroxylated precursors (14-HDHA, 17-HDHA, 18-HEPE) plus low-dose EPA/DHA rather than active preformed SPMs; human recovery efficacy, dosing, and delivery remain unproven.

### Contextual Fit With Existing Evidence & Safety

- **Already indexed GAUDI OA evidence (`37386594`, `42314382`):** The small knee osteoarthritis pilot (`n = 51` per-protocol, retrospectively registered) reported reduced VAS pain (wk 8 p = 0.039; wk 12 p = 0.031) and intermittent pain (p = 0.019) without WOMAC function change, while its Oct 2026 plasma biomarker analysis (`42314382`) found no statistically significant between-group differences in inflammatory biomarkers (IL-1 p = 0.051; IL-18 p = 0.29). Together with null ARACOV-02 (`43229165`), clinical efficacy remains inconclusive.
- **Adjacent n-3 PUFA context (not added to `new_pmids`):** A Nov 2026 meta-analysis (`42520986`, 11 RCTs, `n = 810`) showed standard n-3 PUFA supplementation raises circulating 18-HEPE (SMD = 1.05) and 17-HDHA (SMD = 0.69), reinforcing that upstream precursors also rise with conventional omega-3 intake.
- **Safety:** No new clinical toxicity signals emerged in 2024–2026 PubMed searches. Existing GAUDI data (`37386594`) reported no adverse events, and the indexed omega-3 bleeding meta-analysis (`38742535`, 11 RCTs, `n = 120,643`) found no overall bleeding risk increase (RR 1.09, 95% CI 0.91–1.31, p = 0.34), with only a modest +0.6% absolute risk increase for high-dose purified EPA.

### Reviewer Recommendation

Retain **Tier 3** and append PMIDs `43229165`, `39457534`, `41406625`, and `40573125` during the next routine curation pass. Re-evaluate only if a well-powered, prospectively registered, independent RCT demonstrates superiority over matched placebo or standard EPA/DHA fish oil on a hard clinical endpoint.

```json
{
  "new_pmids": [
    "43229165",
    "39457534",
    "41406625",
    "40573125"
  ]
}
```