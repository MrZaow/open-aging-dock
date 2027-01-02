<!-- task_key=evidence_refresh:otc:black_ginger_polymethoxyflavones:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

#### 1. Search Scope & Pre-fetch Gap
The pre-fetched automated queue returned empty results (`[]`), likely because querying the literal phrase "Black Ginger Polymethoxyflavones" misses PubMed records indexed under *Kaempferia parviflora*, "black ginger", "SIRTMAX", or "Krachai Dum". Live NCBI PubMed queries (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) covering 2024–2027 retrieved 53 total records (17 matching clinical/trial/review/safety terms), plus targeted cross-date checks for meta-analyses, RCTs, case reports, and herb-drug interactions. Note: non-PubMed web search was unavailable (HTTP 429 quota limit), so external FDA/EFSA website notices outside PubMed indexing were not independently checked.

#### 2. Current Anchor Evidence (Verified)
All 8 `current_pmids` remain live and accurately anchor Tier 3 (promising modest human metabolic/body-composition data, limited sample sizes, no hard aging endpoints):
- **PMID 38194854** (*Nutr Res*, Feb 2024): Systematic review and meta-analysis (57 animal/human studies through Dec 2022); human fasting blood glucose SMD −0.51 (95% CI, −0.98 to −0.05) and improvements in sexual function and physical performance.
- **PMID 40661686** (*Front Nutr*, 2025): 12-week double-blind RCT of SIRTMAX® in overweight Korean adults (108 screened/randomized; 83 analyzed); reduced body fat, weight, BMI, and total/subcutaneous/visceral fat area vs placebo, with no significant waist/hip circumference difference and acceptable safety.
- **PMID 33475663** (*Food Funct*, Mar 2021) & **30214264** (*Diabetes Metab Syndr Obes*, 2018): Prior 12-week RCTs supporting visceral/abdominal fat reduction (e.g., 12 mg/day purified PMF, n=80).
- **PMID 31517555** (*J Med Food*, Nov 2019): 4-week safety RCT of KPFORCE™ (5×150 mg/day, n=52 healthy Japanese adults) with no related adverse events.
- **PMID 31130666** (*Nutrients*, May 2019), **22961680** (*Drug Metab Dispos*, Dec 2012), & **35510070** (*Food Saf (Tokyo)*, Mar 2022): Human glucose tolerance/PK, rat ADME, and CYP3A inhibition of midazolam metabolism.

#### 3. Newly Identified PubMed Evidence (`new_pmids`)
- **PMID 39972597** (*J Int Soc Sports Nutr*, Dec 2025): Systematic review and Bayesian network meta-analysis (80 RCTs, 1,425 soccer players, 31 supplements). *K. parviflora* showed a small statistically significant benefit for muscular strength (SMD 0.46) vs placebo. Supportive functional signal in athletes, not an aging/longevity upgrade trigger.
- **PMID 39062490** (*Biomolecules*, Jun 2024): Standardized PMF-enriched extract BG100 evaluated in photoaged human 3D skin models, reconstructed epidermis, OECD in vitro genotoxicity tests (passed), and clinical irritation/sensitization testing (non-irritating/non-sensitizing). Relevant to topical/cosmeceutical safety rather than oral longevity outcomes.
- **PMID 41489746** (*Pharm Biol*, Dec 2026): 90-day sub-chronic oral toxicity study of a solid SMEDDS formulation (KPS-SMEDDS; 125, 250, 500 mg/kg/day, n=10/group) in rats found no clinical, hematological, biochemical, or histopathological abnormalities; separate 60-day D-galactose rat model showed SIRT-1 upregulation and reduced oxidative/inflammatory markers. Preclinical and formulation-specific.
- **PMID 36948091** (*Drug Metab Pharmacokinet*, Jun 2023): Pre-2024 mechanistic safety gap not in `current_pmids`. Black ginger extract (10 µg/mL) and 5,7-dimethoxyflavone (5 µM) inhibited human intestinal P-gp and BCRP efflux transporters in Caco-2 and MDCKII models, reducing digoxin/estrone sulfate efflux ratios and increasing paclitaxel absorption. Reinforces narrow-therapeutic-index drug-interaction caution alongside CYP3A (`35510070`).

#### 4. Safety Alerts & Other Context
No PubMed-indexed hepatotoxicity, DILI, acute hepatitis, or EFSA/FDA safety alerts were found. Historical PubMed items not added to `new_pmids` include one anaphylaxis case report (**PMID 30152038**, *J Dermatol*, Feb 2019) and a 12-week RCT in 194 adolescent male student-athletes (**PMID 33272042**, *J Diet Suppl*, 2022; 360 mg/day, normal blood biochemistry). Other 2025–2026 studies (**PMID 42485945**, **40871670**, **42395749**) are strictly preclinical/animal or multi-ingredient formulations and do not alter the Tier 3 clinical classification.

```json
{
  "new_pmids": [
    "39972597",
    "39062490",
    "41489746",
    "36948091"
  ]
}
```