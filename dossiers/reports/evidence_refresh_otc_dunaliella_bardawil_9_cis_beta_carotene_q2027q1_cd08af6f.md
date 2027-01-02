<!-- task_key=evidence_refresh:otc:dunaliella_bardawil_9_cis_beta_carotene:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Scope & Search Methodology
Because the pre-fetched PubMed fallback hit HTTP 429, live queries were executed directly against NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`), Europe PMC, and ClinicalTrials.gov v2 on 2027-01-02 (covering publication dates 2024-01-01 to 2027-12-31). Note that `search_web` was rate-limited (HTTP 429) during this run.

### Baseline Evidence Verification (`current_tier`: 3)
All 8 baseline PMIDs were verified via `esummary.fcgi`: small human RCTs/studies in fibrate-treated low-HDL patients (`16413556`), plaque psoriasis (`23529989`), retinitis pigmentosa (`23700011`), *RDH5*-related fundus albipunctatus (`37343743`), human PK/isomerization (`8694017`, `7891203`), USPSTF 2022 (`35727271`), and EFSA's June 2024 UL opinion (`38846679`).

### Key 2024–2026 Findings
- **No new human RCTs or *D. bardawil*-specific meta-analyses:** PubMed returned 25 records for `"Dunaliella bardawil" / "9-cis beta-carotene" / "9cBC"` (2024–2027). None are human interventional trials; the literature consists of microalgae biotechnology, food-processing studies, dietary modeling, and preclinical models.
- **No new human regulatory safety alert beyond baseline:** EFSA 2024 (`38846679`, already tracked) remains the latest authoritative opinion: it identified lung cancer risk as the critical effect of excess supplemental β-carotene, could not establish a UL due to insufficient dose-response data, advised smokers to avoid β-carotene supplements, and recommended limiting supplemental β-carotene in the general population to meeting vitamin A requirements. (EFSA `40747350`, July 2025, concerns an animal feed additive renewal, not human supplementation.)
- **Safety mechanistic review (`39522798`, *Food Chem Toxicol*, Dec 2024):** Reviews smoking–β-carotene lung cancer trials (20–30 mg/day) and JECFA's withdrawal of the 0–5 mg/kg bw ADI, attributing harm to excessive oxidative β-carotene metabolites promoting cellular proliferation with smoke. While its authors suggest ≤50 mg/day raises no concern in non-smokers and <15 mg/day in heavy smokers, this industry-style narrative review does not override EFSA's stricter precaution (`38846679`).
- **Preclinical aging & neurodegeneration (`38381472`, *Neurobiol Aging*, Jan 2024):** Across three AD-like mouse models (Tg2576, 5xFAD, apoE4), 9-cis β-carotene-rich *D. bardawil* powder improved short- and long-term memory, lowered neuroinflammation, and reduced β-amyloid plaques and tau hyperphosphorylation. Separately, phytoene-rich *D. bardawil* extracts extended lifespan and reduced amyloid-β42 proteotoxicity in *C. elegans* (`39199177`, Jul 2024).
- **Dietary intake framing (`39683398`, *Nutrients*, Nov 2024):** Models Western European intake of "provitamin A5" (9-cis β-carotene) at an average of 0.9 mg/day (range 0.5–1.3 mg/day), with roughly two-thirds below a proposed 1.1 mg/day target. This is an observational/intake modeling paper, not an official dietary reference value or clinical trial.
- **Formulation/bioaccessibility (`41344258`, *Food Chem*, Jan 2026) & observational context (`41978094`, *Nutrients*, Mar 2026):** Ultrasound/ball-milling pretreatments and yogurt addition significantly altered *D. bardawil* carotenoid bioaccessibility (*p* < 0.05), with cis-isomers outperforming all-trans forms in vitro. A cross-sectional meta-analysis (`41978094`; 13 studies, n = 9,131; 8 pooled) found circulating β-carotene only marginally inversely associated with carotid IMT (OR = 0.96, 95% CI: 0.92–0.99; *I*² = 72.6%), weaker than lycopene (OR = 0.70, 95% CI: 0.59–0.84).

### Clinical Trial Pipeline (Watch Items)
ClinicalTrials.gov v2 shows two active-development Phase 1/2 crossover trials at Sheba Medical Center updated 2026-11-20 (no results yet): `NCT07509229` (`ENROLLING_BY_INVITATION`, est. n = 41, adult RP, *Dunaliella* oil ~70% 9-cis / 30% all-trans, 4 soft-gels/day × 90 days with 6-month washout; est. primary completion 2028-11-30) and `NCT02018692` (`NOT_YET_RECRUITING`, est. n = 30, adolescent RP; est. start 2027-03-01, completion 2028-12-31). `NCT01680510` remains `UNKNOWN` (last updated 2024-04-24).

### Verdict Rationale
Tier 3 remains appropriate: human efficacy stays limited to small disease-specific trials with no 2024–2026 RCTs, no longevity human evidence, and unchanged smoker safety caveats (`38846679`, `35727271`). Four directly verified PMIDs are appended to enrich preclinical, intake, bioaccessibility, and safety-review tracking.

```json
{
  "new_pmids": [
    "38381472",
    "39522798",
    "39683398",
    "41344258"
  ]
}
```