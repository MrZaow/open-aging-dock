<!-- task_key=evidence_refresh:otc:ecklonia_cava_polyphenol_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## Evidence Refresh Summary — *Ecklonia cava* Polyphenol Extract (OTC)

**Verdict: CONFIRMED (Tier 3 retained)**
Because pre-fetched PubMed results encountered HTTP 429, live verification was performed directly against NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) covering 2024–2027 records plus all 8 currently cited PMIDs. (Note: web search returned HTTP 429 during this run, so off-PubMed regulatory bulletins outside PubMed indexing were not independently crawled.)

### 1. Verification of Current Baseline (`current_pmids`)
All 8 baseline PMIDs resolve cleanly on PubMed:
- **Regulatory safety:** PMID 32625298 (EFSA NDA Panel, 2017) sets NOAEL 750 mg/kg bw/day (rodents; UF 200 → 3.75 mg/kg bw/day) and adult max intake **263 mg/day** (SeaPolynol™; 163 mg/day ages 12–14, 230 mg/day ages >14).
- **Prior metabolic/sleep RCTs:** Overweight adiposity/lipids (PMID 21717516, n=97, 72/144 mg/day, 12 wk), prediabetes AG-dieckol (PMID 25608849, n=80, 1,500 mg/day, 12 wk), acute prediabetes glucose load (PMID 36789057, n=20, 600 mg), and 1-week sleep/polysomnography (PMID 29368365, n=24 enrolled / 20 completers, 500 mg/day).
- **Pharmacokinetics & bioavailability:** Rat IV/oral LC-MS/MS study (PMID 39590780, 2024) confirmed limited oral detectability of dieckol, 8,8'-bieckol, and PFF-A at 100 and 1,000 mg/kg; *Ascophyllum nodosum* human GI/metabolite context (PMID 26879487, 2016).
- **Already-cited 2026 null RCT:** PMID 42943001 (*Nutrients*, Oct 2026) tested acute 263 mg *E. cava* extract vs placebo in 12 trained male cyclists (crossover): modest higher overall submaximal glucose (+0.213 mmol/L, 95% CI 0.046–0.379, p=0.023; treatment×time p=0.939), with **no ergogenic benefit** on peak/mean sprint power, lactate, heart rate, VO2, or RER.

### 2. Newly Identified Verified Publications (2024–2026)
1. **PMID 41523268 (*Food Sci Nutr*, Jan 2026; 14:e71449):** Multicenter double-blind RCT (n=106, 1:1, twice daily for 12 weeks) of an *E. cava* Kjellman **extract complex combined with *Chrysanthemum indicum*** (`EEC`) for respiratory health. Improved BCSS (total, breathlessness, sputum), FEV1, and VAS (cough, sputum) vs placebo; SGRQ and mMRC were non-significant. No severe adverse events or clinically significant safety changes. Confounded by co-ingredient and non-longevity endpoint.
2. **PMID 38749056 (*Nutr Rev*, Feb 2025; 83:e116-e130):** PRISMA systematic review and meta-analysis of **11 dietary seaweed RCTs** (PROSPERO CRD42022378484). Pooled effects (brown seaweed ≥8 weeks) favored intervention for BMI (SMD -0.40, 95% CI -0.65 to -0.16 kg/m², p=0.0013), % fat mass (SMD -1.48, 95% CI -2.66% to -0.30%, p=0.0138), total cholesterol (SMD -7.72, 95% CI -12.49 to -2.95 mg/dL, p=0.0015), and LDL-C (SMD -7.33, 95% CI -11.64 to -3.02 mg/dL, p<0.001), with **no significant effect on glucose metabolism**. Class-level evidence, not *E. cava* monotherapy.
3. **PMID 40141845 (*Life (Basel)*, Mar 2025):** Pilot RCT (n=20 men, Norwood grade 2–3 androgenetic alopecia) evaluating a bi-weekly × 4-session exosome formulation containing *E. cava* + *Thuja orientalis* vs saline placebo. Hair count gain favored ECPE at week 16 (median 9.5 vs 1.5, p=0.006) with no notable adverse effects. Non-oral/combination procedural pilot; indirect for OTC oral supplementation.
4. **PMID 43070814 (*Chem Biodivers*, Nov 2026):** Systematic review (2015–2025 *in vitro*/*in vivo* studies) of antihypertensive seaweed bioactives including dieckol (RAAS, NO, oxidative stress mechanisms); concludes human clinical trials are still required for efficacy, safety, and bioavailability.

### 3. Safety & Tier Decision
No new EFSA novel food opinions, hepatotoxicity reports, or thyroid/iodine adverse-event alerts for *E. cava* appeared on PubMed between 2024 and 2026 (only 2017 EFSA opinion PMID 32625298 matched EFSA queries). Overall, **Tier 3 remains justified**: recent trials add reassuring short-term safety and class-level metabolic context, yet lack large, independent, monotherapy *E. cava* RCTs on hard aging outcomes, while acute 263 mg exercise performance was null (PMID 42943001).

```json
{
  "new_pmids": [
    "41523268",
    "38749056",
    "43070814",
    "40141845"
  ]
}
```