<!-- task_key=evidence_refresh:otc:s_adenosylmethionine_same:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

Live NCBI PubMed screening (2024–2027) and openFDA enforcement checks confirm that **S-Adenosylmethionine (SAMe)** remains accurately positioned at **Tier 3** (mixed/context-specific symptomatic evidence; no proven human longevity, healthspan, or disease-modifying efficacy).

#### 1. Assessment of Pre-Fetched Hits (Excluded as Noise)
All 8 pre-fetched PubMed records (`43243848`, `43228786`, `43210314`, `43200883`, `43166179`, `43049411`, `43032522`, `43007230`) are off-topic preclinical, plant, enzymology, biosensor, or environmental toxicology papers with no bearing on human OTC SAMe supplementation.

#### 2. Existing Evidence Baseline (`current_pmids`)
The 7 cited references anchor symptomatic efficacy in adults with heterogeneity across trials: depression meta-analyses (`38423354`, 2024, 23 RCTs, N = 2,183: monotherapy vs placebo SMD = -0.58, 95% CI -0.93 to -0.23, I² = 68%; NS as adjunct or vs antidepressants; `38199136`, 2024, 14 RCTs, N = 1,522: NS overall, 200–3,200 mg/day), older Cochrane reviews (`27727432`, 2016 depression; `19821403`, 2009 knee/hip osteoarthritis), RCTs (`31712971`, 2020 monotherapy; `30115553`, 2018 adjunctive MDD), and enteric-coated tablet PK (`34981547`, 2022).

#### 3. Newly Verified Human Evidence (Added to `new_pmids`)
- **PMID `41980907` (2026 Apr, *Alzheimers Dement*, ACTRN12620000506998):** Phase 2 multicenter double-blind RCT (`n = 63`) in MCI or Alzheimer's dementia; oral SAMe **400 mg/day** vs placebo for 180 days. Primary endpoint (plasma p-tau217 % change): +53.22 (SD 159.19) vs +25.34 (SD 94.83), SMD 37.58 (95% CI -32.61 to 107.76), `p = 0.288`. No significant differences in safety or secondary cognitive outcomes. Safe and well tolerated, no disease-modifying efficacy at this dose/duration.
- **PMID `42027147` (2026 Apr, *Epigenomics*, EudraCT 2017-002097-38):** First-in-human epigenetic RCT (`n = 31` enrolled, 28 completers); **1,200 mg/day** SAMe vs placebo for 12 weeks alongside trauma-focused therapy (6-month follow-up). No additive clinical HAM-D benefit, no plasma SAMe increase, and no consistent epigenetic clock changes despite differential methylation across 66 regions.
- **PMID `42243831` (2026 Jun, *World J Surg Oncol*):** Single-center retrospective cohort (`n = 1,013` primary breast cancer patients on adjuvant chemotherapy; 1:2 propensity score matching; exploratory neoadjuvant cohort `n = 62`). SAMe exposure (used as a hepatoprotectant) was linked to shorter OS and DFS (both `P < 0.05`); prolonged exposure (**≥ 14 days**) remained associated with worse OS and DFS after matching and multivariable adjustment (`P < 0.05`). Exploratory poor-response tumors showed higher intratumoral SAMe, m6A signals, and METTL3/METTL14 expression. Because retrospective confounding by indication cannot be ruled out, this warrants a **future safety-note precaution** for active cancer/chemotherapy rather than a Tier downgrade for healthy OTC adults.
- **PMID `39519500` (2024 Oct, *Nutrients*):** PRISMA systematic review for liver health (15 studies, all scored 4–5/5). Improved liver parameters with mostly mild, transient GI adverse events; typical doses **1,000–1,200 mg/day**; long-term efficacy/safety remains lacking. (A companion 2024 CNS systematic review, verified PMID `39339750`, *Nutrients*, similarly found benefit in 24/36 studies with mild transient GI effects.)

#### 4. Safety & Regulatory Check
- **openFDA enforcement (2024-01-01 to 2027-01-02):** HTTP 404 (no matching recalls) for food/supplement `adenosylmethionine` and drug `ademetionine`.
- **Search limitation:** General web search returned HTTP 429 quota error, so non-PubMed/non-openFDA regulatory advisories (e.g., EFSA/TGA) could not be checked live in this run.

#### 5. Recommendation
Retain **Tier 3**, attach the 4 new PMIDs, and flag **PMID `42243831`** for the next editorial copy pass to consider noting caution around prolonged SAMe use during active malignancy or chemotherapy.

```json
{
  "new_pmids": [
    "41980907",
    "42027147",
    "42243831",
    "39519500"
  ]
}
```