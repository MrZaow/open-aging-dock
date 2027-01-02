<!-- task_key=evidence_refresh:otc:kaempferia_parviflora_extract_sirtmax:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Scope & Search Verification
Because the pre-fetched PubMed feed returned HTTP 429, live searches were executed via NCBI E-utilities (`esearch`, `esummary`, `efetch`) for 2024–2027 records matching *Kaempferia parviflora*, *SIRTMAX*, and *black ginger* (53 PubMed hits; all-time *SIRTMAX* search returned 2 hits, with only `40661686` relevant), supplemented by Europe PMC REST queries (safety, DILI/hepatotoxicity, EFSA/novel food, CYP3A, case reports) and ClinicalTrials.gov API v2 (4 completed studies, none with posted results; most recent `NCT06805201` completed 2024-08-08). All 8 `current_pmids` were re-verified via NCBI `esummary.fcgi`. Note: direct web search was rate-limited (HTTP 429), so unindexed regulatory portal notices were not scraped separately from PubMed/Europe PMC records.

### Tier 3 Assessment: CONFIRMED
The existing Tier 3 classification remains accurate. No new standalone human RCTs of *SIRTMAX*® or oral *K. parviflora* extract evaluating visceral fat, metabolic syndrome, or longevity endpoints were published after the 12-week Korean overweight-adult RCT (`40661686`, *Front Nutr* 2025; 108 screened/randomized, 83 analyzed; significant body fat, weight, BMI, TFA, SFA, VFA, and V/S ratio reductions vs placebo). Existing anchor evidence—Japanese RCTs (`30214264`, 2018; `33475663`, 2021), the 57-study animal/human meta-analysis (`38194854`, *Nutr Res* 2024; human fasting glucose SMD -0.51, 95% CI -0.98 to -0.05), the 4-week KPFORCE safety RCT (`31517555`, 2019), and SIRT1 activation data (`33608631`, 2021)—continues to define the clinical ceiling.

### Newly Verified Evidence (2024–2026)
- **PMID `39972597`** (Luo H et al., *J Int Soc Sports Nutr*, 2025 Dec; DOI `10.1080/15502783.2025.2467890`): Systematic review and Bayesian network meta-analysis of 80 RCTs (1,425 soccer players, 31 supplements). *K. parviflora* showed a small statistically significant benefit on muscular strength vs placebo (SMD: 0.46), extending athletic-performance support without altering core longevity/metabolic tiering.
- **PMID `39062490`** (Klinngam W et al., *Biomolecules*, 2024 Jun 29; DOI `10.3390/biom14070776`): Standardized extract BG100 promoted collagen/hyaluronic acid and reduced oxidative stress/DNA damage in photoaged 3D human skin models, passed OECD-guideline in vitro genotoxicity tests, and was non-irritating/non-sensitizing in reconstructed human epidermis and clinical testing (topical/safety scope).
- **PMID `41489746`** (Somintara S et al., *Pharm Biol*, 2026 Dec; DOI `10.1080/13880209.2025.2606956`): 90-day oral sub-chronic toxicity study of solid SMEDDS *K. parviflora* extract in healthy rats (125–500 mg/kg/day; n=10/group) reported no significant hematological, biochemical, organ-weight, or histopathological toxicity. A separate 60-day D-galactose aging rat cohort (n=9/group) reported upregulated SIRT-1/Bcl-2 and downregulated SA-β-gal, p53, and caspase-3.
- **PMID `42382057`** (Kim C et al., *J Tradit Complement Med*, 2026 Jul; DOI `10.1016/j.jtcme.2025.03.007`): Preclinical study in 18-month-old C57BL/6J mice (100 or 200 mg/kg/day, 8 weeks) showing improved grip strength, endurance, muscle mass/myofiber cross-sectional area, PI3K/Akt/mTOR, and PGC-1α/NRF-1/TFAM signaling.

Other indexed 2026 papers (`42485945` HFD muscle atrophy in mice; `42395749` multi-ingredient Testolift rat study; `43047158` oral herbal skin-aging review) remain preclinical, multi-ingredient, or non-specific to *SIRTMAX*.

### Safety & Pharmacokinetic Watch
No human hepatotoxicity/DILI case reports, recalls, or indexed FDA/EFSA safety alerts were identified in Europe PMC (2020–2027) or PubMed titles/abstracts. Pre-existing CYP3A inhibition (`35510070`, *Food Saf (Tokyo)* 2022) remains the primary pharmacokinetic caution when co-administered with CYP3A substrates. Overall evidence stays solidly at Tier 3.

```json
{
  "new_pmids": [
    "39972597",
    "39062490",
    "41489746",
    "42382057"
  ]
}
```