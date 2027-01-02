<!-- task_key=evidence_refresh:otc:fermented_rice_bran_arabinoxylan_mgn_3:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Watch Summary (2024–2026)

Because the pre-fetched PubMed batch hit an HTTP 429 rate limit, live throttled queries were executed against NCBI PubMed (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`), Europe PMC (70 records, 2023–2027), and ClinicalTrials.gov API v2 on 2027-01-02. (Note: web search returned HTTP 429 quota exhaustion during this run, so FDA/EFSA press notices outside PubMed/Europe PMC were not scraped; check again on the next cycle.)

**Verdict: `CONFIRMED` at Tier 3.** No large, independent Phase III human RCT or new safety alert alters the current Tier 3 evidence classification for fermented rice bran arabinoxylan (MGN-3 / BioBran / RBAC).

---

### Existing Anchor Evidence Checked
- **PMID `41771978` (2026 Mar, *Sci Rep*, RCT — already tracked):** Completed RBAC-QoL double-blind pilot RCT (`n=29`: 12 RBAC vs 17 placebo; 3 g/day for 24 weeks during systemic cancer therapy). Significant global QoL benefit (`p=0.031`, η²[g]=0.147; week 6 `d=1.119`, week 24 `d=0.970`), role/social functioning improvements, and zero intervention-related adverse events. Funded by Daiwa Pharmaceutical Co., Ltd. and BioMedica Nutraceuticals; sample size remains small (`n=29`).
- **PMID `37739721` (2023 Oct, *Clin Nutr ESPEN*, Meta-analysis — already tracked):** Across 5 RCTs (`n=239`), no hepatic adverse signal; subgroup AST reductions appeared in powder form (`WMD -3.52 U/L`, 95% CI −5.62 to −1.42) and ≥3-month use (`WMD -3.71 U/L`, 95% CI −5.95 to −1.48).
- Other tracked RCTs/reviews (`37687141`, `34836388`, `31489525`, `24755139`, `16809351`, `29456638`) remain consistent with modest immunomodulatory and QoL pilot signals in older or clinical cohorts.

---

### Newly Verified Human / Meta-Analytic PMIDs Added (`new_pmids`)
1. **PMID `42111330` (2026 Apr, *Int J Tryptophan Res*, Ooi et al.):** Secondary biomarker analysis of RBAC-QoL (`n=29`). Supplementation had **no statistically significant effect** on serum tryptophan/kynurenine metabolism vs placebo, suggesting observed QoL gains are independent of the kynurenine pathway.
2. **PMID `41470158` (2025 Dec, *Medicina (Kaunas)*, Puri et al., RCT):** Three-month double-blind placebo-controlled trial in persistent symptoms attributed to Lyme borreliosis (1 g thrice daily; active/placebo sachets supplied by Daiwa Pharmaceuticals). Showed higher basophil percentage (`p=0.038`) and a positive active-arm correlation between basophil change and Chalder Fatigue Questionnaire change (`r_s=0.633`, `p=0.020`; GLM `r²=0.63`, `p=0.0066`). Exploratory immunologic endpoint; does not shift aging/longevity tier.
3. **PMID `38745507` (2024 Dec, *Pharm Biol*, Ooi et al., Review / Meta-Analysis):** Evidence synthesis of 38 articles in cancer. Pooled RCT meta-analysis reported higher survival odds at year 1 (`OR 4.02`, 95% CI 1.67–9.69) and year 2 (`OR 2.89`, 95% CI 1.56–5.35). Authors explicitly note that active ingredients require characterization/standardization and larger, well-designed RCTs are still required.
4. **PMID `38542792` (2024 Mar, *Nutrients*, Agrawal et al.):** Small ex vivo human PBMC study (`n=8` MGN-3/BioBran vs `n=8` age-matched controls, ages 55–65). PBMCs from supplemented subjects showed higher pDC activation, IFN-α secretion, baseline DC HLA-DR expression, and cytotoxic T-cell generation after irradiated SARS-CoV-2 stimulation.

---

### Excluded / Contextual Recent Records
- **PMID `38928040` (2024 Jun, *Int J Mol Sci*, Kawakami et al., Case Report/Pilot):** Excluded from `new_pmids` because the intervention was **co-formulated BioBran containing rice kefiran** (confounding attribution to pure MGN-3) and was conducted jointly with Daiwa Pharmaceutical R&D; reported Horvath clock and telomere (`p<0.05`) shifts, while DunedinPACE was non-significant.
- **PMID `38425632` (2024 Jan, *Cureus*):** Interim RBAC-QoL analysis superseded by final trial `41771978`.
- **Preclinical studies excluded:** `42737850`, `41914400` (mice), `40573105` (in vitro/in silico hepatocytes), `39834665` (iPSC neurons), `38682734` (mouse innate priming).

---

### Safety & Clinical Pipeline
- **Safety:** No new hepatotoxicity, serious adverse events, or retractions appeared in 2023–2026 PubMed/Europe PMC records; `41771978` reported zero intervention-related adverse events.
- **Active Trials (ClinicalTrials.gov v2):** Only 1 recruiting study (`NCT07503496`, `n=96`, breast cancer chemotherapy support, updated 2026-03-31). No ongoing large independent longevity/hard-endpoint trials justify upgrading above Tier 3.

```json
{
  "new_pmids": [
    "42111330",
    "41470158",
    "38745507",
    "38542792"
  ]
}
```