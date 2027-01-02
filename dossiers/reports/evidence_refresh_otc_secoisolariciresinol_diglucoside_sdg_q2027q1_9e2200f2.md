<!-- task_key=evidence_refresh:otc:secoisolariciresinol_diglucoside_sdg:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict Rationale: Tier 3 CONFIRMED

Pre-fetched PubMed results returned HTTP 429, so a live, rate-limited NCBI E-utilities (`esearch`, `esummary`, `efetch`) audit covering 2024–2026 and a ClinicalTrials.gov v2 query were executed directly. All 8 baseline PMIDs (`38799144`, `32312713`, `32097450`, `28922068`, `18053310`, `20797475`, `18358071`, `16365068`) were verified, including the most recent standalone SDG RCT (`38799144`, May 2024, *J Clin Biochem Nutr*, UMIN000046202: 60 mg/day SDG for 12 weeks, n = 36/group; men-only reductions in LDL-C, p = 0.049, and total cholesterol, p = 0.020, in borderline LDL-C 120–139 mg/dL, with no other marker or liver-risk differences).

No newly published standalone SDG human RCT or regulatory safety alert between 2024 and 2026 justifies upgrading or downgrading Tier 3. ClinicalTrials.gov shows no active standalone SDG trials beyond completed legacy studies last updated in 2011–2018 (apart from multi-ingredient trial NCT06328348 below). Note: web search returned HTTP 429 in this run, so non-PubMed FDA/EFSA announcements could not be independently queried outside indexed literature.

### Newly Verified PubMed Records (`new_pmids`)

- **PMID 40131516** (*Eur J Nutr*, Mar 2025; NCT06328348): Double-blind, placebo-controlled, parallel-group RCT in 96 postmenopausal women aged 45–60 (90 completed, 90 days) comparing Black Cohosh, Soy Isoflavones, and SDG Lignans vs placebo. Total Menopause Rating Scale score improved (−48.0% difference, p < 0.01), alongside somatic (−54.3%), psychological (−54.3%), and urogenital (−37.3%) domains (all p < 0.01); modest shifts occurred in FSH (−6.7%) and estradiol (12.6%, both p < 0.01). Adverse events were minimal and transient. Cannot isolate SDG's independent contribution.
- **PMID 39572875** (*Endocr Regul*, Jan 2024): Small double-blind, placebo-controlled crossover RCT (n = 16 older adults with well-controlled T2DM) evaluating *APOE* genotypes with flaxseed lignan complex (FLC). Only *APOE* 3/4 showed a significant diastolic blood pressure reduction vs 2/4 and 3/3; exploratory unfavorable trends included lower HDL-C in 3/4 and higher LDL apoB oxidation in 3/3, while 2/4 showed no benefit. Hypothesis-generating heterogeneity only.
- **PMID 38070485** (*JNCI Cancer Spectr*, Jan 2024): Systematic review and meta-analysis of 32 observational studies after breast cancer. Serum/plasma enterolactone (major microbial metabolite of dietary lignans, prediagnosis/early postdiagnosis) was inversely associated with breast cancer-specific mortality (HR = 0.72, 95% CI 0.58–0.90) and all-cause mortality (HR = 0.69, 95% CI 0.57–0.83). Observational only; postdiagnosis supplementation remains untested.
- **PMID 41524705** (*Food Funct*, Feb 2026): PRISMA/GRADE meta-analysis of 13 RCTs (n = 849) on polyphenols in neurodegenerative diseases. While overall polyphenols improved MMSE (MD = 2.06, 95% CI 0.62–3.49), lignans did not significantly affect MMSE or ADCS-Cog, and no subclass showed consistent effects on NPI, Aβ40, or BDNF.

### Additional Context & Safety Check

- **PMID 38992480** (*Complement Ther Med*, Sep 2024): Meta-analysis of 64 flaxseed RCTs (72 arms pooling whole flaxseed, oil, and lignans) reported modest reductions in weight (−0.63 kg), BMI (−0.24 kg/m²), and waist circumference (−1.43 cm) with moderate GRADE certainty, but only 3 studies tested purity and heavy metal contamination was unreported.
- **PMID 40142110** (*Molecules*, Mar 2025) and **PMID 42653167** (*Int J Mol Sci*, Aug 2026): Reviews emphasize cyanogenic glycoside control/contamination risks in whole or poorly processed flaxseed rather than purified SDG, alongside insufficient clinical evidence and lack of unified quality standards.

```json
{
  "new_pmids": [
    "40131516",
    "39572875",
    "38070485",
    "41524705"
  ]
}
```