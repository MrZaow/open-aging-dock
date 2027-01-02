<!-- task_key=evidence_refresh:otc:alpinia_galanga_rhizome_extract_e_ag_01:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

Live NCBI PubMed E-utilities searches (`esearch`, `esummary`, `efetch`) were performed to replace the rate-limited pre-fetched payload, alongside a ClinicalTrials.gov v2 check and web search for regulatory or hepatotoxicity alerts covering 2024–2026. Existing Tier 3 status for *Alpinia galanga* rhizome extract (E-AG-01 / EnXtra®) remains accurate.

### Existing Evidence Base Verified
All 8 existing `current_pmids` resolved accurately on PubMed: alertness/attention RCTs with and without caffeine (`28910196`, `32412358`), rat subchronic toxicology (`35114741`), acute toxicity (`1529022`), mechanism-based CYP3A4/CYP2D6 inhibition (`16414224`), pomegranate/galangal sperm motility RCT (`25275520`), SSRI-induced erectile dysfunction RCT (`37143784`), and a mouse sleep/GABA/serotonin study (`39770491`, `PMC11728628`).

### New PubMed-Indexed Evidence (2024–2026)
- **PMID `41777984` (*Cureus*, Jan 2026; Panda & Mayrovitz; `doi:10.7759/cureus.102674`, `PMC12950988`)**: Narrative review evaluating natural compounds for cognitive and physical performance, including *Alpinia galanga*. Authors note that heterogeneity in extract standardization, dosing, and study design limits definitive conclusions.
- **PMID `39488240` (*Complement Ther Med*, Dec 2024; Lukkunaprasit et al.; `TCTR20230131004`; `doi:10.1016/j.ctim.2024.103107`)**: Exploratory RCT (n = 66, 33/arm, 7 days) of a 5-herb extract (4,500 mg/day: *Citrus aurantifolia*, *Tiliacora triandra*, *Cannabis sativa*, *Alpinia galanga*, and *Piper nigrum*) in long COVID. CRP was unchanged (MD -0.05 mg/L, 95% CI -0.49 to 0.39); total symptom score (MD -4.00, 95% CI -7.58 to -0.42), moderate-to-severe fatigue (RR 0.25, 0.08–0.81), and post-exertional malaise (RR 0.35, 0.16–0.78) decreased, with mostly mild adverse events. Because it is a polyherbal mixture, effects cannot be attributed specifically to *A. galanga* or E-AG-01.
- **Other 2024–2026 PubMed hits excluded as non-clinical/off-topic**: Preclinical or narrative reviews on anticancer pharmacology (`43093372`, `39353308`), genomic authentication (`43032055`), Zingiberaceae metabolic/anti-inflammatory reviews (`41599361`, `41176135`), renal injury with essential oil (`41321790`), and alopecia (`40430418`). No dedicated systematic review or meta-analysis on *A. galanga* / EnXtra® was found.

### Notable Non-PubMed Clinical Trial to Monitor
- **NCT06560008** (verified via ClinicalTrials.gov v2 API): Completed March 21, 2025; actual enrollment n = 128; quadruple-blind acute 4-way single-dose crossover plus sub-acute 4-arm 28-day parallel design on fatigue and mental alertness. Sponsored by Vedic Lifesciences Pvt. Ltd. with collaborator Enovate Biolife Pvt Ltd; registry shows `hasResults: false`. A corresponding open-access report (Pandit et al., *Open Access Journal of Clinical Trials*, May 2026, `doi:10.2147/OAJCT.S591228`) surfaced in web search but returned **0 hits in PubMed/PMC** as of Jan 2, 2027 (no PMID assigned). Given industry sponsorship, non-PubMed indexing, lack of registry-posted results, and absence of independent replication, it does not justify upgrading beyond Tier 3.

### Safety & Regulatory Watch
- No new FDA or EFSA safety alerts, recalls, or PubMed-indexed clinical hepatotoxicity/adverse-event case reports involving *A. galanga* or EnXtra® were identified for 2024–2026. Existing theoretical CYP3A4/CYP2D6 interaction caution (`16414224`) remains unchanged.

### Rationale for CONFIRMED
Adding `41777984` and `39488240` keeps the bibliography current while preserving Tier 3. Reassess at future watches if `NCT06560008` gains PubMed indexing/posted results or if an independent multicenter RCT or meta-analysis is published.

```json
{
  "new_pmids": [
    "41777984",
    "39488240"
  ]
}
```