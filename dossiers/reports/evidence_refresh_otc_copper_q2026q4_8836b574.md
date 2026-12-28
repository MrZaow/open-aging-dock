<!-- task_key=evidence_refresh:otc:copper:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Review — Copper (OTC, Tier 2)

*Retrieval note:* The pre-fetched PubMed payload failed with HTTP 429. All cited PMIDs below (both current and new) were verified live via NCBI PubMed `esummary.fcgi`/`efetch.fcgi` alongside targeted regulatory searches.

#### Why Tier 2 Is Confirmed
No 2024–2026 randomized controlled trial (RCT) demonstrated standalone anti-aging, cognitive, cardiovascular, or bone-marker benefits from isolated oral copper supplementation in replete adults. Newly published syntheses reinforce a narrow therapeutic window: prevent deficiency (especially during high-dose zinc use or after upper GI surgery) while avoiding unnecessary excess exposure.

#### New Verified Evidence (2024–2026)
- **Cardiovascular & all-cause mortality (PMID 37852312, *Environ Pollut*, Jan 2024):** Meta-analysis of 17 longitudinal cohort studies (*n* = 47,813). Elevated circulating copper was linked (moderate GRADE certainty) to higher risk of stroke (OR 1.52; 95% CI 1.30–1.78), CAD mortality (RR 2.77; 1.82–4.19), cardiovascular mortality (RR 1.79; 1.52–2.11), and all-cause mortality (RR 1.56; 1.35–1.79), though not acute MI (RR 2.01; 0.63–6.47). Continuous per-20 μg/dL increases were concordant (stroke OR 1.23, CV mortality HR 1.28, all-cause mortality HR 1.22). Observational data cannot separate causal excess from inflammation/ceruloplasmin confounding, so this argues against indiscriminate high-dose supplementation rather than physiologic replacement.
- **Bone mineral density (PMID 41361655, *Calcif Tissue Int*, Dec 2025):** PRISMA meta-analysis of observational studies showed higher habitual dietary copper modestly associated with lumbar spine BMD (3 studies, *n* = 9,059; MD 0.02 g/cm²; 95% CI 0.00–0.04; *p* = 0.04; I² = 36%), while hip BMD remained inconclusive (4 studies, *n* = 14,345; MD 0.02 g/cm²; 95% CI −0.00 to 0.04; *p* = 0.07; I² = 74%). Observational only; does not overturn the null bone-marker RCT (PMID 10655977).
- **Copper deficiency myelopathy (PMID 38909910, *Spine J*, Nov 2024):** Systematic review of 116 studies (198 cases; mean age 53.57±14.14 yr, 63.8% female). Leading causes were prior gastric surgery (36.2%, *n* = 55) and zinc-containing denture cream (19.9%, *n* = 39). Mean serum copper was 15.67±17.84 mcg/dL. Despite copper supplementation, only 24% (*n* = 47) improved neurologically and 5.1% (*n* = 10) returned to baseline—underscoring early detection before irreversible injury.
- **Zinc-induced hematologic toxicity (PMID 42087025, *Biol Trace Elem Res*, Sep 2026):** Systematic review of 34 publications (37 cases, 1972–2025) with daily elemental zinc ~50 mg to >1,500 mg (oral supplements, denture creams, coins). All cases showed reduced serum copper with anemia/cytopenias (often initially misdiagnosed as MDS). Stopping zinc plus copper supplementation achieved hematologic recovery in the majority, while neurologic recovery was slower and sometimes incomplete.

*Additional context (not added to the 4 `new_pmids`):* Two further meta-analyses reinforce copper dyshomeostasis in disease states rather than justification for empirical supplementation: higher free/total blood copper in Alzheimer's disease vs controls but lower in Parkinson's, with reduced postmortem brain copper in both (PMID 37594582, *Biometals*, Feb 2024; 38 AD / 24 PD studies); and higher serum copper in heart failure vs controls (SMD 0.66; 95% CI 0.09–1.23; I² = 93.8%, PMID 38690587, *ESC Heart Fail*, Oct 2024).

#### Anchor Evidence & Regulatory Limits
All 8 current PMIDs were confirmed live via `esummary.fcgi`, including EFSA's January 2023 re-evaluation (PMID 36694841: ADI 0.07 mg/kg bw/day; no hepatic copper retention expected up to 5 mg/day in adults), negative cognition/bone RCTs (18587525, 10655977), lipid/CV trials (33030656, 22444781), homeostasis/health reviews (15817858, 27049134), and denture-cream hypocupremia (18525032). No new FDA or EFSA safety alert alters the EU 5 mg/day no-retention benchmark or US NIH/IOM adult RDA (0.9 mg/day) and UL (10 mg/day).

#### Bottom Line
Maintain **Tier 2** (`CONFIRMED`): position OTC copper strictly for correcting documented deficiency, malabsorption/post-bariatric states, or balancing chronic supplemental zinc (≥50 mg/day), staying below regulatory limits.

```json
{
  "new_pmids": [
    "37852312",
    "41361655",
    "38909910",
    "42087025"
  ]
}
```