<!-- task_key=evidence_refresh:otc:green_lipped_mussel_lipid_fraction_pcso_524:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Scope & PubMed Watch (2024–2026)
- **Live verification:** Pre-fetched PubMed data returned HTTP 429, so targeted NCBI E-utilities queries (`esearch`/`esummary`/`efetch`) and regulatory web checks were executed live on 2027-01-02. All 8 baseline `current_pmids` were verified intact via `esummary.fcgi`.
- **Search yield:** 21 records matched PCSO-524 / Lyprinol / EAB-277 / *Perna canaliculus* lipid, oil, osteoarthritis, RCT, or systematic-review queries (2024–2027), plus 6 hits in a broader human/safety query. Most records were veterinary studies, preclinical/in vitro work, or aquaculture papers.

### Key Human Findings
- **2026 EIB systematic review — PMID 42947701 (*Front Physiol*, 2026; already indexed):** Covered 20 studies (22 reports) through 1 August 2026. PCSO-524 showed potentially favorable signals for exercise-induced bronchoconstriction, but evidence remained insufficient for routine recommendation due to small samples, proxy outcomes, heterogeneity, risk of bias, missing paired data, lack of independent replication, and poor adverse-event reporting.
- **New lipid-complex athlete RCT — PMID 40775252 (*Sci Rep*, Aug 2025; added to `new_pmids`):** Randomized preliminary trial in 23 ultramarathoners taking *Perna canaliculus* lipid complex (n = 12; 1,200 mg/day × 30 days) vs olive oil placebo (n = 11; 1,200 mg/day × 30 days) before 30 min downhill running (70% VO2peak). Both arms shifted RBC AA/EPA ratio (SUPL p = 0.002; PL p = 0.003). Post-exercise MDA was lower (5.2 ± 0.6 vs 7.1 ± 1.7 µmol/L) and SOD higher (1371.6 ± 107.9 vs 1720.8 ± 312.0 U/gHb) with supplementation, while resting catalase and reduced glutathione decreased. Small biomarker-only design; does not change Tier 3.
- **Adjacent whole-powder OA RCT — PMID 42464085 (*BMC Complement Med Ther*, Jul 2026; excluded from `new_pmids`):** Double-blind, placebo-controlled trial of **whole green-lipped mussel powder** (1,000 mg/day × 12 weeks; not PCSO-524 lipid fraction) in 100 adults (ITT; 93 PP) aged 40–75 with knee OA. PP week-12 WOMAC total improved (-3.66, 95% CI -6.87 to -0.45, p = 0.032), alongside PP pain (p = 0.026), function (p = 0.027), and VAS pain (-19.93 mm, p < 0.001). ITT VAS pain (p < 0.001) and function (p = 0.042) stayed significant, but primary ITT WOMAC total missed significance (p = 0.061); CRP/ESR were unchanged, with no safety concerns. Excluded from `new_pmids` to keep formulation attribution strict.
- **Other notes:** A 2026 *Nutrients* review (PMID 42588181) and a 2025 *PLoS One* erratum on a preclinical OA study (PMID 40131919) do not affect human PCSO-524 claims.

### Safety & Regulatory Watch
- No FDA, EFSA, or TGA safety alerts, recalls, or hepatotoxicity advisories were identified for PCSO-524, Lyprinol, or *Perna canaliculus* lipid extracts (2024–2026).
- No new human DILI/acute hepatitis case reports appeared since the indexed 2012 case (PMID 25954550) and 2014 reply (PMID 25548689).

### Verdict Rationale
**CONFIRMED (Tier 3).** Evidence remains modest and heterogeneous across OA (PMID 23739042, PMID 33738701), asthma/EIB (PMID 23660397, PMID 42947701), exercise biomarkers (PMID 25722660, new PMID 40775252), and pediatric ADHD (PMID 27921139), with no landmark PCSO-524 RCT or safety shift warranting revision.

```json
{
  "new_pmids": [
    "40775252"
  ]
}
```