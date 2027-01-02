<!-- task_key=evidence_refresh:otc:stabilized_oral_nadh:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Watch: Stabilized Oral NADH (OTC)

**Verdict:** `CONFIRMED` — **Tier 3** remains appropriate as of January 2027.

*(Note: The pre-fetched 2024–2026 PubMed query returned HTTP 429, so NCBI PubMed `esearch`, `esummary`, and `efetch` were queried directly with backoff to verify recent human RCTs, systematic reviews, and network meta-analyses.)*

### Newly Verified PubMed Evidence (2024–2026)

Four newly published, PubMed-indexed evidence syntheses (none present in `current_pmids`) refine context without justifying a tier change:

- **PMID 42774067** (*Front Nutr*, 2026; PROSPERO `CRD420251237193`) — PRISMA systematic review and network meta-analysis of 27 studies (n = 1,599; 25 RCTs, 2 quasi-experimental) comparing NR, NMN, NADH, and NAM across fatigue domains. **No NAD+ precursor significantly improved perceived fatigue or sleep quality**, and neuromuscular strength was unchanged. Endurance gains were driven by NMN (high dose SMD 1.02, 95% CI 0.43–1.60). **NADH showed the largest cognitive performance signal (SMD 1.50, 95% CI 0.82–2.19)**, mainly in cognitive-impairment cohorts, but authors explicitly cautioned that this estimate was **sensitive to influential studies**.
- **PMID 39940333** (*Nutrients*, Jan 2025) — PRISMA systematic review of dietary supplements for ME/CFS fatigue (14 studies, N = 809; 1994–2024 search window; RoB-2/ROBINS-I). NADH and NADH+CoQ10 showed fatigue reductions in individual trials, but **high risk of bias (missing data, selection bias), small sample sizes, and heterogeneous designs prevent firm conclusions**. Across six included supplement studies, adverse events such as nausea and insomnia were reported.
- **PMID 37971292** (*Am J Physiol Endocrinol Metab*, Apr 2024) — Systematic review of 10 RCTs (n = 489; Cochrane RoB-2) evaluating oral NAD+ and NADH across CFS, older adults, Parkinson's disease, overweight, prediabetes, and Alzheimer's disease. Oral supplementation was **generally safe and well tolerated with no serious adverse events**; mild, common side effects across NAD studies included muscle pain, nervous disorders, fatigue, sleep disturbance, and headaches. Larger disease- and dose-specific trials remain necessary.
- **PMID 41655607** (*Ageing Res Rev*, Apr 2026) — PRISMA systematic review of 113 NAD+ intervention studies (33 human: 28 RCTs, 5 nonrandomized; 80 rodent; Jan 2010–Oct 2025). Highlights that modern human longevity RCTs focus overwhelmingly on oral NR and NMN (consistent metabolite elevation, heterogeneous/often null functional outcomes), with sparse contemporary RCT activity on oral NADH itself and no eligible outcomes trials of IV/IM NAD+ for anti-aging or wellness.

### Non-PubMed Contextual Lead (Not Added to `new_pmids`)

An August 2025 pilot RCT in *European Journal of Medical and Health Sciences* (n = 16 healthy young male medical students; 40 mg/day sublingual NADH vs. placebo for 3 weeks) reported higher PWC170 (+25.6%) and estimated VO2max (+23.9%) without changes in leukocyte NADH, NAD+, ATP, or phospho-AMPKalpha1. Given its very small sample, unindexed journal status, and lack of biochemical target engagement, it does not warrant upgrading Tier 3.

### Safety & Regulatory Watch

- **No oral NADH ban or recall.** On **October 30, 2024**, the U.S. FDA issued a compounding safety reminder warning against using **food-grade bulk NAD+** to prepare **sterile IV/injectable** products after adverse event reports consistent with microbial/endotoxin contamination (severe chills, shaking, vomiting, dizziness, extreme fatigue). This alert concerns parenteral compounding rather than oral OTC stabilized NADH supplements.
- In the EU, unapproved novel NAD/NADH variants without authorization under Regulation (EU) 2015/2283 remain subject to member-state compliance enforcement.

### Tier Rationale

- **Why not Tier 2:** No large, independent, adequately powered 2024–2026 human RCT of stabilized oral NADH alone was identified; subjective fatigue/sleep outcomes were null in NMA, ME/CFS synthesis shows high risk of bias, and the cognitive NMA signal is sensitivity-prone.
- **Why not Tier 4:** Oral tolerability remains favorable with no serious safety signal or definitive large null trial refuting niche utility.

**Next watch triggers:** Adequately powered, biomarker-stratified RCTs of oral stabilized NADH in ME/CFS, post-viral fatigue, or mild cognitive impairment, or head-to-head trials versus NR/NMN.

```json
{
  "new_pmids": [
    "42774067",
    "39940333",
    "37971292",
    "41655607"
  ]
}
```