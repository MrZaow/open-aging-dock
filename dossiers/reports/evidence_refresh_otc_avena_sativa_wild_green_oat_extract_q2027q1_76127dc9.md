<!-- task_key=evidence_refresh:otc:avena_sativa_wild_green_oat_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

Live NCBI PubMed watch (`esearch` / `esummary` / `efetch`, checked January 2027) and regulatory/web screening for standardized wild green oat herb extracts (*Avena sativa* L., including Neuravena® / EFLA® 955 and cognitaven®) found **no new 2025–2026 human RCTs, systematic reviews, meta-analyses, or safety alerts** that warrant changing Tier 3 or the core efficacy claims.

### Check of Pre-Fetched & Currently Indexed Evidence
- **PMID 38962436 (2024, *Front Nutr*, NCT04749017)** — *Already in `current_pmids`*: 8-week double-blind RCT (+4-week follow-up) of Neuravena® 900 mg/day (n=72 active vs n=73 placebo) during smoking reduction/cessation. Improved WHOQOL-BREF, SF-36, VAS quality-of-life, perceived stress, and sleep quality parameters, with higher >20% daily cigarette reduction (66.7% vs 49.3%, p=0.034), and was safe and well tolerated.
- **PMID 40926245 (2025, *Nutr J*)** — *Already in `current_pmids`*: Single- and 4-day repeated-dose human PK study (n=21) validating oat avenanthramides and avenacosides as intake biomarkers (not a clinical efficacy trial).
- **Existing cognitive/vascular baseline (`36657906`, `32485993`, `26618715`, `23221935`, `22690320`)**: The 2023 systematic review (`36657906`, 6 RCTs, n=287, average quality) supports acute improvements in speed/accuracy and cautions on small sample sizes and dose heterogeneity. Crucially, the 12-week crossover trial (`22690320`, n=37 older adults, 1500 mg/day) showed **no sustained chronic cognitive benefit** ≥18 h post-dose, even though the same cohort showed vascular responsiveness gains (CVR +42%, FMD +41%, P<0.01; `23221935`).

### Newly Verified PubMed Additions (Not in `current_pmids`)
- **PMID 40580879 (2025, *Biomed Pharmacother*, preclinical)**: *cognitaven®* in LPS-stimulated BV-2 microglia and scopolamine-induced amnesic mice (90, 180, 270 mg/kg/day × 14 days). Prevented spatial memory impairment via CREB/BDNF and Nrf2/HO-1 upregulation and NF-κB/MAPK suppression. Mechanistic only; does not alter human tiering.
- **PMID 42758475 (2026, *Food Funct*, preclinical)**: Standardized wild green oat extract (10 and 40 mg/kg twice daily) attenuated sleep-deprivation-induced dry eye in mice via lacrimal cAMP/AQP5 and meibomian PPAR-γ/FASN pathways. Preclinical, exploratory indication.
- **PMID 34658781 (2021, *Front Neurosci*, human acute RCT — backfill)**: Double-blind RCT (n=20 healthy adults) testing single-dose Neuravena® 800 mg vs placebo during modified Eriksen flanker and oddball EEG/ERP tasks; reduced N2, ERN, and P3a/P3b amplitudes with faster performance and maintained accuracy, attenuating task fatigue.

### Excluded Noise & Safety Surveillance (2024–2026)
- Recent unrelated oat RCTs were excluded as off-scope: `42123928` (2026, multi-ingredient *Allium fistulosum* + *Avena sativa* mixture for children's height) and `41647446` (2026, oat *grain* hydroalcoholic extract for allergic rhinitis).
- Targeted safety screening for hepatotoxicity, case reports, and herb-drug interactions in 2024–2026 yielded **zero relevant events** (PubMed matches for "OAT" referred to renal OAT1/OAT3 transporters). No FDA recalls, ClinicalTrials.gov safety suspensions, or EFSA bans/alerts targeting wild green oat extract were identified.

### Rationale for Keeping Tier 3
Evidence remains characterized by small acute cognitive/neurophysiological trials, one positive 8-week wellness/smoking-reduction RCT (900 mg/day), one vascular-reactivity crossover trial (1500 mg/day), null long-term chronic cognitive persistence in healthy older adults, and emerging preclinical mechanistic work. Larger independent long-term RCTs in aging or MCI populations are still absent.

```json
{
  "new_pmids": [
    "40580879",
    "42758475",
    "34658781"
  ]
}
```