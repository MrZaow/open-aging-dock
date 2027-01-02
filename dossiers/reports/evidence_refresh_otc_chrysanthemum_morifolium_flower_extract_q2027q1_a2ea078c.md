<!-- task_key=evidence_refresh:otc:chrysanthemum_morifolium_flower_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict Rationale: CONFIRMED (Tier 3, OTC)
The pre-fetched PubMed query returned HTTP 429, so live NCBI E-utilities searches (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) were executed covering 2024–early 2027, alongside targeted web checks for regulatory and safety notices. No standalone monotherapy human RCT, meta-analysis, or acute clinical toxicity/hepatotoxicity alert warrants changing Tier 3.

### Baseline Evidence (Current PMIDs Verified via `esummary`)
The existing record rests on one acute crossover/parallel postprandial RCT (`36677639`, *Molecules* 2023 Jan; n = 37 healthy adults, Imperial Chrysanthemum extract with a high-fat meal showing maximal-change differences in glucose, triglycerides, T-AOC, and MDA, with no significant iAUC difference), PK/urinary assay studies (`23556338`, `16318906`, `22999990`, `22671526`), rat toxicity (`20722958`), an ethnopharmacological review (`32593689`), and pyrrolizidine alkaloid removal (`36496634`).

### New Human Clinical Evidence (2024–early 2027)
- **Multi-ingredient synbiotic RCT (`41512635`, Li N et al., *Clin Nutr* 2026 Feb;57:106560; epub 2025 Dec 30; ChiCTR2400088457):** 12-week double-blind, placebo-controlled trial (n = 112, BMI 24.0–34.9 kg/m²) with 6-week follow-up. Primary outcome (DXA visceral adipose tissue area) decreased vs placebo (p = 0.048; BMI 24–<28 subgroup p = 0.003, though subcutaneous adipose tissue increased, p = 0.027; men p = 0.051), with no significant changes in blood biochemistry, BMI, or waist circumference. Because the capsule combined four probiotic strains (*B. animalis* subsp. *lactis* CECT 8145 plus three *L. rhamnosus* strains), prebiotics (inulin, FOS), and *Chrysanthemum morifolium* extract, efficacy cannot be attributed to *C. morifolium* alone.
- **Standalone trials:** Zero newly published monotherapy human RCTs or systematic reviews/meta-analyses were found.

### New Reviews & Notable Preclinical Findings
- **Comprehensive & ocular reviews:** `38621465` (*J Ethnopharmacol* 2024 Aug 10;330:118198) synthesizes taxonomy, phytochemistry, pharmacology, and applications. `43072456` (*J Ethnopharmacol* 2027 Feb 28;375:122674; epub 2026 Nov 23) evaluates *Chrysanthemi flos* for ocular health and safety, concluding modern data remain predominantly cell-based and animal studies and emphasizing the need for standardized raw materials and human trials.
- **Preclinical updates (non-tier-moving):** Metabolic/alcohol-associated liver disease in rats (`38820659`, *Phytomedicine* 2024 Jul), hyperuricemia via XO/ADA inhibition in mice with a three-herb blend (`39526475`, *J Agric Food Chem* 2024 Nov), cosmetic antioxidant/anti-glycation/anti-collagenase and in vitro skin safety assays noting human trials are still needed (`39900617`, *Sci Rep* 2025 Feb), neovascular AMD models (`41016543`, *J Ethnopharmacol* 2026 Jan), and hypouricemic/anti-inflammatory flavonoid data in macrophages and rats (`43098520`, *Planta Med* 2026 Nov epub).

### Safety, Contaminants & Regulatory Watch
- **Clinical toxicity:** No FDA or EFSA acute toxicity or hepatotoxicity alerts for *C. morifolium* were identified for 2024–2026.
- **Contaminant surveillance:** `40278679` (*Toxins (Basel)* 2025 Apr 5;17) showed *Alternaria alternata* black spot infection in *C. morifolium* 'Fubai' causes mycotoxin accumulation (altenuene, tenuazonic acid) in visibly asymptomatic flowers; `42399258` (*NPJ Sci Food* 2026 Jul) addresses pyrethroid residue monitoring, reinforcing existing quality-control concerns alongside pyrrolizidine alkaloids (`36496634`).
- **EU Novel Food status:** Spring 2025 EU RASFF border-rejection notifications (`2025.2316`, Latvia, 28 March 2025, extract from China; `2025.2581`, April 2025, herb soda) flagged unauthorized novel food status rather than clinical toxicity.

### Conclusion
Tier 3 remains appropriate until standardized, contaminant-tested *C. morifolium* monotherapy extracts are evaluated in adequately powered human RCTs.

```json
{
  "new_pmids": [
    "41512635",
    "43072456",
    "38621465",
    "40278679"
  ]
}
```