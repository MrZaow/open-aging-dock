<!-- task_key=evidence_refresh:otc:inactivated_limosilactobacillus_reuteri_dsm_1764:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Watch Summary (`q2027q1`)

**Verdict: `CONFIRMED` (Tier 3 retained)**  
No new peer-reviewed human RCT evaluating inactivated *Limosilactobacillus reuteri* DSM 17648 (Pylopass / PyloGuard) as a standalone or adjunctive intervention has been indexed on PubMed since the multicenter RCT `PMID 39023173` (Sep 2024, already in `current_pmids`), and no DSM 17648-specific safety alerts were detected.

#### Newly Screened PubMed Literature (2025–2026)
- **PMID 41479668** (*Front Nutr*, 2025 — LASPGHAN pediatric position paper): Explicitly cites *Limosilactobacillus reuteri* DSM 17648 among postbiotics expanding clinical potential into metabolic and gastrointestinal disorders, while emphasizing strain-level specificity, quality control, and safety frameworks. Not a new primary RCT.
- **PMID 41327607** (*MicrobiologyOpen*, Dec 2025 — Systematic review & meta-analysis, 14 RCTs, n = 2,054; PMC12669075): Directly pools two existing DSM 17648 RCTs (`37614081` and `35255819`) alongside other *Lactobacillus* strains as adjuncts to *H. pylori* eradication. Overall eradication rose modestly (RR = 1.04, 95% CI 1.01–1.07, p = 0.009, I² = 0%; high certainty), with lower diarrhea (RR = 0.45, 95% CI 0.26–0.80, p = 0.007, I² = 55%) and taste disturbance (RR = 0.64, 95% CI 0.44–0.92, p = 0.02, I² = 51%). Authors explicitly note multi-strain pooling prevented firm strain-specific conclusions.
- **PMID 41581709** (*Microb Pathog*, 2026 — Meta-analysis with Trial Sequential Analysis & GRADE, 28 RCTs): Evaluates probiotic *monotherapy* (species-level *L. reuteri* subgroup, not isolated exclusively to DSM 17648) for *H. pylori* infection. Monotherapy reduced colonization (RR = 1.712, 95% CI 1.240–2.364, p = 0.001, I² = 37.8%; ¹³C-UBT SMD = -0.617, p < 0.001) and modestly relieved GI symptoms (SMD = -0.253, p = 0.012), but total standalone eradication was only 16.8% (*L. reuteri* subgroup event rate 0.377, 95% CI 0.123–0.722, I² = 86.0%). Reinforces adjunctive/supportive positioning rather than standalone curative efficacy.

#### Alignment with Baseline Evidence (`current_pmids`)
- Core strain-specific evidence remains anchored by `39023173` (2024; Pylopass 200 mg BID with triple therapy: 96.7% vs 86.0% eradication, p = 0.039; fewer digestive AEs), `37614081` (2023; n = 90: ITT 91.1% vs 68.9%, p = 0.007), `35255819` (2022; n = 156, quadruple therapy: 92.3% vs 86.5%, NS), `34628695` (2021; n = 200, triple therapy: eradication neutral, lower GSRS/distention/diarrhea), and the mixed-strain *L. reuteri* meta-analysis `38846173` (2024; 8 RCTs, n = 1,087).
- No human longevity, healthspan, or mortality RCTs exist for DSM 17648.

#### Pending Trial to Track Next Cycle
- **`NCT07163637`** (ClinicalTrials.gov, sponsor: Novozymes A/S): *L. reuteri* DSM 17648 (Pylopass / PyloGuard) vs placebo for 8 weeks in **n = 324** healthy adults with upper gastrointestinal discomfort (primary outcome: change in FSSG total score at 8 weeks). Status: **COMPLETED 2026-05-27** (last updated 2026-06-15), **`hasResults: false`**. Re-check in the next 90-day refresh for posted results or peer-reviewed publication.

#### Safety Watch & Excluded Records
- PubMed safety queries covering `"DSM 17648"`, `"DSMZ 17648"`, `"Pylopass"`, and `"PyloGuard"` returned only 5 records (4 existing baseline papers plus `41479668`), with no new serious adverse events, bacteremia/sepsis reports, or strain-specific safety warnings.
- **Excluded non-target items**: `40574783` (mouse hypoxia study mislabeling DSM17648 as *L. rhamnosus*), `40993967` (live *L. reuteri* Gastrus / NCT03404440), `40849095` (*L. reuteri* BLRE 269 in vitro), and `38646869` (*L. reuteri* WX-94 preclinical).
- **Search scope note**: Web search was rate-limited (HTTP 429) during this run, so verification relied strictly on live NCBI PubMed, Europe PMC, and ClinicalTrials.gov v2 APIs; off-PubMed regulatory bulletins (e.g., EFSA/FDA web pages) were not directly polled.

```json
{
  "new_pmids": [
    "41479668",
    "41327607",
    "41581709"
  ]
}
```