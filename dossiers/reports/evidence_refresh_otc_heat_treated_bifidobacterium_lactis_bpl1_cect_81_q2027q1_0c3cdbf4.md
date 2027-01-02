<!-- task_key=evidence_refresh:otc:heat_treated_bifidobacterium_lactis_bpl1_cect_81:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh: Heat-Treated *B. animalis* subsp. *lactis* BPL1 (CECT 8145)

**Verdict: `CONFIRMED` at Tier 3 (OTC)**

Live NCBI PubMed (`esearch`/`esummary`/`efetch`) searches for 2024–2026 and all historical CECT 8145 / BPL1 / BPL1 HT records (57 total hits on `"CECT 8145" OR "CECT8145" OR "BPL1"`) plus regulatory web checks found **no new standalone human RCT or meta-analysis isolating heat-treated BPL1 (BPL1 HT)** and **no FDA/EFSA safety alerts, recalls, or adverse regulatory actions**.

#### Verification of Existing Anchors (`current_pmids`)
All 8 existing PMIDs were verified live via NCBI PubMed `esummary`/`efetch`:
- **Human standalone / core trials:** PMID `30262813` (2019 *Int J Obes*, n=135, 3 months; live and heat-killed CECT 8145 10^10 CFU/day), PMID `35643872` (2022 *Eur J Nutr*, n=120, 12 weeks; heat-inactivated CECT 8145 + inulin + omega-3 seafood sticks), PMID `43095336` (2026 *Front Nutr*, NCT05882149, n=113, 12 weeks; *live* Ba8145 1×10^10 CFU/day chewing gum — null inter-group MRI waist circumference difference, modest MRI VAT/SAT ratio reduction [-0.305, p=0.022] and conicity index [-0.013, p=0.037], lipid and male subgroup improvements), PMID `33066107` (2020 *Nutrients*, NCT03548480, n=39 Prader-Willi crossover), and PMID `36615804` (2022 *Nutrients*, n=210 INNOVA 2020 infant formula containing BPL1 HT; growth/safety/tolerability).
- **Systematic review & preclinical:** PMID `39461594` (2024 *Clin Nutr ESPEN*, 9 human / 40 animal studies on postbiotics), PMID `38136226` (2023 *Antioxidants*, *C. elegans* IGF-1/LTA longevity), and PMID `40002381` (2025 *Antioxidants*, mouse AngII cardiovascular model).

#### Newly Verified PMIDs Added (`new_pmids`)
1. **PMID `41512635`** (Li N, *Clin Nutr*, 2026 Feb; ChiCTR2400088457; DOI `10.1016/j.clnu.2025.106560`): 12-week double-blind placebo-controlled RCT (n=112, BMI 24.0–34.9 kg/m², 6-week follow-up) of a multi-ingredient *live* synbiotic (CECT 8145 + 3 *L. rhamnosus* strains + inulin/FOS + *Chrysanthemum morifolium* extract). DXA VAT area decreased vs placebo at week 12 (p=0.048; BMI 24 to <28 subgroup p=0.003, though SAT increased p=0.027). No significant changes in blood biochemistry, BMI, or waist circumference; *B. animalis* subsp. *lactis* enrichment dissipated by week 18. Confounded multi-ingredient formulation; does not isolate heat-treated BPL1.
2. **PMID `41596333`** (de la Fuente-Muñoz M, *Int J Mol Sci*, 2026 Jan 9; DOI `10.3390/ijms27020680`): 20-week HFHS mouse model testing ComplexTea Extract and postbiotic BPL1® HT. Standalone BPL1 HT attenuated weight gain, organ hypertrophy, insulin resistance, and inflammation, with synergistic cardiometabolic and vascular benefits when combined. Preclinical only.
3. **PMID `37108555`** (Plaza-Diaz J, *Int J Mol Sci*, 2023 Apr 17; DOI `10.3390/ijms24087392`): INNOVA 2020 6–12 month infant fecal microbiota follow-up (n=210) for formula containing BPL1 HT, complementing existing anchor `36615804` (paired with 0–6 month report `36769356`).
4. **PMID `33620143`** (Balaguer F, *Microb Biotechnol*, 2022 Mar; DOI `10.1111/1751-7915.13769`): Foundational mechanistic report identifying BPL1 lipoteichoic acid (LTA) as the fat-reducing postbiotic effector signaling through the IGF-1 pathway in *C. elegans*.

#### Other Context Screened (Excluded from `new_pmids`)
- **Preclinical / veterinary:** PMID `42075050` (2026 Apr, *Nutrients*, rat loperamide constipation, *live* BPL1), PMID `41117771` (2025, *J Anim Sci*, cat RCT), PMID `39320367` (2024, *J Anim Sci*, dog RCT), and PMID `41594449` / `42600415` (2026 canine reports).
- **Unrelated ADM/Biopolis strains screened:** 2026 anxiety/allergy/toxicity trials (PMIDs `42041827`, `42047238`, `41724422`) evaluated *B. longum* CECT 7347, not BPL1.

#### Tier & Safety Rationale
Human evidence for *standalone* heat-treated BPL1 remains anchored mainly to a single 2019 RCT (`30262813`) plus multi-ingredient/food-matrix studies and preclinical mechanistic models. No human aging or hard clinical endpoint data exist. **Tier 3** accurately reflects this evidence strength, and no safety alerts were detected.

```json
{
  "new_pmids": [
    "41512635",
    "41596333",
    "37108555",
    "33620143"
  ]
}
```