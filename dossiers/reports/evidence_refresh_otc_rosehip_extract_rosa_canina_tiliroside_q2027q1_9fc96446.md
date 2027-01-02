<!-- task_key=evidence_refresh:otc:rosehip_extract_rosa_canina_tiliroside:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

Because the pre-fetched 2024–2026 query returned HTTP 429, a live NCBI PubMed E-utilities refresh (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) was run for 2024–2027 RCTs, systematic reviews, meta-analyses, and safety literature (42 records screened; plus a 2020–2027 safety/case-report query returning 9 records and a 2023–2027 RCT/review query returning 8 records). Note: external web search was unavailable due to an HTTP 429 quota error, so regulatory surveillance relied on PubMed-indexed opinions (e.g., *EFSA J*).

### Newly Identified Evidence (2025–2026, not in `current_pmids`)

- **PMID 41599942 (2026 Jan, *Nutrients*)** — Secondary post-hoc dose-response correlation reanalysis of a multicenter double-blind RCT (N = 120; NCT01459939) evaluating standardized *Rosa canina* powder (Lito) in hip/knee osteoarthritis over 6 and 12 weeks. Both active and placebo arms improved >50%, with **no statistically significant between-group difference** in WOMAC pain or function; an inverse body-weight correlation (higher mg/kg exposure → greater improvement) appeared only in the active group. Hypothesis-generating rather than confirmatory Tier-2 efficacy.
- **PMID 40751509 (2025 Sep, *Phytother Res*)** — Factorial double-blind placebo-controlled RCT (N = 90, ages 5–14, 8 weeks) adding *R. canina* syrup or a polyherbal formulation to methylphenidate in pediatric ADHD. Intergroup differences favored active syrups on CTRS (p = 0.02) and CSI-4 (p = 0.04), but not CPRS (p = 0.15) or quality of life (p = 0.27). Small non-aging adjunct trial.
- **PMID 42276791 (2026 Jul, *J Agric Food Chem*)** — Critical review synthesizing *Rosa* spp. bioactives, pharmacology, and clinical safety; emphasizes fragmented evidence and limited clinical validation.
- **PMID 43241827 (2026 Dec, *Fitoterapia*)** — Updated tiliroside review (Jan 2018–Sep 2026) confirming that activity remains predominantly preclinical, with major gaps in human bioavailability, dose-response, long-term safety, target selectivity, and clinical efficacy.

### Context vs. Existing `current_pmids`

Recent entries already tracked do not cross the Tier-2 threshold:
- **PMID 42997329 (2026, *Front Sports Act Living*; NCT06714851)** — Combination trial (1,200 mg/day hydrolyzed chicken cartilage + 380 mg/day *R. canina* peel extract, N = 138, 8 weeks) **missed its primary endpoint** (step-down knee pain delta −0.2, 95% CI −1.1 to 0.7, p > 0.05); signals appeared only in exploratory/postmenopausal subgroup analyses.
- **PMID 42831964 (2026 Oct, *Daru*)** — Small single-center 4-week RCT (N = 60 randomized, 57 completed; 500 mg twice daily) in T2DM orthostatic hypotension (resolution PR = 2.57, 95% CI 1.18–5.62; OIQ p = 0.001); authors note larger multicenter hemodynamic confirmation is needed.
- Older anchor data remain modest/mixed: manufacturer-funded OA meta-analysis **PMID 18407528** (3 trials, N = 287, ES = 0.37, 95% CI 0.13–0.60), **PMID 22166897** (N = 31 crossover, 40 g/day powder: LDL −6.0%, SBP −3.4%, null on glucose tolerance), **PMID 25834460** (N = 32, 100 mg/day extract: visceral fat drop), and **PMID 38283449** (2023 systematic review: mixed lipid/glucose effects).

### Safety Watch

- **No standalone human safety alerts, recalls, or DILI/nephrolithiasis case reports** were identified in 2024–2026 PubMed records. The sole 2020–2027 DILI case report (**PMID 36286888**, 2021, *Ter Arkh*) involved a multi-herb immunostimulant combining St. John's wort, elecampane, kopeichnik, echinacea, licorice, and rosehip (confounded, pre-2024).
- **PMID 43042170 (2026 Nov, *EFSA J*)** — FEEDAP Panel opinion on animal feed tinctures (not a human supplement restriction): safe at max proposed feed levels (horses 2,000 mg/kg shell tincture; 500 mg/kg horse / 50 mg/kg other species rosehip tincture) with no consumer/environmental concern, noting skin/eye irritation and dermal/respiratory sensitization risk for workers handling concentrated tinctures.
- Preclinical toxicity remains reassuring (**PMID 28920463**, 90-day rat NOAEL >1,000 mg/kg/day; **PMID 40008899**, 2025 *Hepatol Commun*, mouse KEAP1/NRF2 protection against acetaminophen liver injury).

### Rationale

Human efficacy remains modest, heterogeneous, and largely exploratory or combination-confounded, while tiliroside pharmacokinetics and human safety appear benign without new alerts. Keeping **Tier 3** and adding the 4 verified 2025–2026 PMIDs (`41599942`, `40751509`, `42276791`, `43241827`) accurately reflects the current evidence state.

```json
{
  "new_pmids": [
    "41599942",
    "40751509",
    "42276791",
    "43241827"
  ]
}
```