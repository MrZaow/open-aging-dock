<!-- task_key=evidence_refresh:otc:angelica_keiskei_koidzumi_extract_ashitaba:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

**Scope:** 90-day living-evidence watch (`evidence_refresh`) for *Angelica keiskei* Koidzumi extract (Ashitaba), OTC (`current_tier: 3`).

### Search Coverage & Baseline
- Pre-fetched 2024–2026 PubMed list returned empty. Live NCBI PubMed queries (`esearch`/`esummary`/`efetch`, 2024-01-01 to 2027-12-31) returned **29 records** mentioning *Angelica keiskei* or ashitaba, **0 human trials** specifically evaluating 4,4'-dimethoxychalcone (DMC), and **4 total** EFSA/novel-food/genotoxicity/hepatotoxicity records (newest already indexed as PMID 38469361).
- ClinicalTrials.gov API v2 lists only **2 completed studies** (`NCT00721643`, completed 2009-03; `NCT00963118`, completed 2010-07; both last updated 2017-04-24). Web search returned HTTP 429 during this run, so verification relied on primary NCBI/ClinicalTrials.gov endpoints; non-indexed agency announcements outside PubMed should be checked at the next cycle.
- **Core baseline PMIDs already in Atlas (`current_pmids`):** Watanabe et al. 2024 (`38557440`, 12-week double-blind RCT, n=42 overweight adults [17 men, 25 women, BMI 25 to <30], 16 mg/day chalcone [10.1 mg 4-hydroxyderricin + 5.9 mg xanthoangelol]; significant reduction in CT visceral fat area at week 12, p<0.05, and waist circumference at weeks 8 and 12), Noh et al. 2015 (`25531033`, 12-week RCT, n=82 habitual drinkers; GGT lowered in heavy-drinker subgroup only [n=43, p=0.046 vs placebo], AST/ALT null), Oh et al. 2019 (`31283957`, n=20 plasma metabolomics/lipidomics), Correa et al. 2014 (`25324936`), Nakamura et al. 2012 (`22452965`), Maronpot et al. 2015 (`25576957`), Carmona-Gutierrez et al. 2019 (`30783116`), and EFSA NDA Panel 2024 (`38469361`).

### Newly Verified Evidence (2024–Jan 2027)
**Human & Review Records (exploratory, no tier shift):**
- **PMID 39900584** (*NPJ Sci Food*, Feb 2025): Two randomized, double-blind, placebo-controlled crossover trials evaluating a PhenFlex dynamic metabolic/inflammatory challenge and machine-learning "health space" toolkit. *A. keiskei* intervention yielded higher composite health scores, though the abstract omits sample size, extract standardization, dose, and standalone clinical endpoints.
- **PMID 38357325** (*Heliyon*, Jan 2024): Narrative review of 55 articles summarizing preclinical pharmacology and prior human studies (metabolic, hepatoprotective, and antioxidant domains; mild or no adverse events reported). No meta-analysis or pooled effect estimate.

**Preclinical Geroscience & Mechanistic Context:**
- **PMID 43193043** (*Food Res Int*, Jan 2027): DMC (IP or oral gavage) in naturally aged mice improved motor coordination, reduced myofiber atrophy and interstitial fibrosis in both cohorts, and increased grip strength in the IP cohort; co-housing/antibiotics suggested possible gut-microbiota involvement.
- **PMID 42892144** (*Int Immunopharmacol*, Dec 2026): Oral xanthoangelol-enriched *A. keiskei* extract (9 weeks) ameliorated fast-food-diet MASLD in male C57BL/6N mice, reducing liver injury, steatosis, collagen deposition, and foamy Kupffer cell activation via TFEB-mediated CLEAR lysosomal/autophagy signaling.
- Supporting preclinical studies (not added to the 4-PMID cap): water extract in 48-week-old mice (`38390941`, *Redox Rep* 2024), 4-hydroxyderricin GLP-1/LKB1-AMPK glycemic mechanisms (`39924833`, 2025; `38267744`, 2024), and DMC neuroprotection in 5xFAD mice (`41620006`, 2026).

### Safety & Regulatory Watch
- **PMID 38469361** (EFSA, Mar 2024) remains the latest indexed regulatory assessment: no genotoxicity concern; safe dose **0.5 mg/kg bw/day** for the intended marketed preparation (30% ashitaba sap powder / 70% cyclodextrins), equating to **35 mg/day product** and **137 mg/day novel food** (below the 780 mg/day proposed maximum), excluding pregnant/lactating adults. Furanocoumarins were <0.01% in the evaluated sap; notably, human plasma profiling (`31283957`) detected 5- and 8-methoxypsoralen after intake.
- No new hepatotoxicity, phototoxicity, or withdrawal alerts were indexed in PubMed. Prior erythema multiforme report (`30623481`, 2019) involved a multi-ingredient supplement and showed constitutive false-positive lymphocyte transformation testing across healthy controls.

### Tier-Change Criteria
- **Why Tier 3 holds:** Human evidence remains limited to small single-region RCTs and exploratory profiling, with zero meta-analyses, zero registered active trials, and no human aging/longevity or DMC clinical outcomes.
- **Upgrade trigger:** Independent adequately powered RCTs (with standardized chalcone/furanocoumarin specs and hard clinical or validated aging endpoints) or a formal systematic review/meta-analysis.
- **Downgrade trigger:** Confirmed human hepatotoxicity, furanocoumarin-driven toxicity, or tighter regulatory restriction.

```json
{
  "new_pmids": [
    "39900584",
    "38357325",
    "43193043",
    "42892144"
  ]
}
```