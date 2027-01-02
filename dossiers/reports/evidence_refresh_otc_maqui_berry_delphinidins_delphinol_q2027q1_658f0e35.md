<!-- task_key=evidence_refresh:otc:maqui_berry_delphinidins_delphinol:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict Rationale: Tier 3 Confirmed

Because the pre-fetched 2024–2026 PubMed query returned HTTP 429, live follow-up searches were executed directly against NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`), cross-checked via Europe PMC (2024–2027), and paired with a ClinicalTrials.gov v2 registry query. No newly published, adequately powered, long-term human RCTs or regulatory/safety alerts warrant changing the current **Tier 3** classification for **Maqui Berry Delphinidins (Delphinol®)**.

### Appraisal of Current Evidence Anchor
- **Already-indexed systematic review (`42351960`, *Antioxidants*, 2026 May 22):** Synthesizes 12 human oral maqui trials published 2014–2023 (covering the existing Delphinol® and MaquiBright® trial base: `24861886`, `26400431`, `27820958`, `28025651`, `30423989`, `31193920`, `37026311`). Using RoB 2/ROBINS-I and GRADE, certainty ranged from **moderate to very low** due to small sample sizes, short duration, and formulation heterogeneity. Acute postprandial glucose attenuation and dry-eye surface/symptom improvements were the most consistent signals; chronic HbA1c, lipid, and cardiometabolic changes were modest and inconsistent, and antioxidant/autonomic effects remained surrogate-based.

### New PubMed Findings Not in `current_pmids` (Verified via `esummary.fcgi`)
1. **`42941909` (*Int J Mol Sci*, 2026 Oct 15):** Small within-subject pilot in 10 adults with overweight/obesity comparing white bread alone vs. co-consumption with unencapsulated (UMBG) or microencapsulated (MMBG) maqui berry gummies in a fixed sequence. Lower glucose concentrations (`p < 0.05`) and total glucose AUC under MMBG vs. control (`p < 0.0207`), higher 120-min insulin in both gummy arms (`p < 0.01`), and higher GLP-1 under MMBG (`p < 0.05`, though baseline-adjusted GLP-1 change was non-significant, `p > 0.05`). Authors explicitly caution that small sample size, fixed non-randomized sequence, and lack of a matched placebo gummy preclude causal attribution or superiority claims.
2. **`43201879` (*Metabol Open*, 2026 Dec):** In vitro Delphinol® mechanistic study (50 μg/mL, non-cytotoxic) in human THP-1 M1 macrophages and oleic-acid insulin-resistant SW872 adipocytes showing reduced IL-1β, IL-6, IL-8, and TNF-α mRNA and increased insulin-stimulated glucose uptake and cellular ATP. Supports biological plausibility only; not human efficacy data.
3. **`40962336` (*BMJ Open*, 2025 Sep 16):** PREDIET-ARAC single-blind RCT protocol (`NCT06911346`, n=99, 12 weeks) testing a multi-ingredient polyphenol blend (maqui, green tea, olive oil leaf, cranberry, and grape extracts; ~800 mg/day polyphenols) during caloric restriction. Relevant pipeline item, though confounded by co-ingredients and lacking published results.
4. **`41750585` (*Antioxidants*, 2026 Feb 3):** Functional-food review summarizing maqui delphinidins, Nrf2-HO-1/NF-κB pathways, and emerging cardiometabolic/renal/vascular applications.

Additional verified background context (not queued in `new_pmids`): `38618933` (*Food Funct*, 2024 May 7, metabolic homeostasis review) and `36420523` (*J Complement Integr Med*, 2023 Jun 1, Maqui 500® n=30 single-blind 30-day HRV/metabolic study).

### Safety, Regulatory & Registry Check
- **Safety / alerts:** No PubMed- or Europe PMC-indexed hepatotoxicity, liver injury, serious adverse event reports, recalls, or withdrawal signals were found for *Aristotelia chilensis*, maqui berry, Delphinol®, or MaquiBright® (2020–2026). External web search was rate-limited (HTTP 429), so direct FDA/EFSA press-page checks outside PubMed/Europe PMC could not be run in this cycle.
- **ClinicalTrials.gov watchlist:** `NCT06911346` (COMPLETED 2026-07-03, no results), `NCT07196059` (Delphinol® dose on vascular function, n=10, completed 2020-03-24, updated 2025-09-19, no results), `NCT07504081` (Maqui Mind, n=30, ACTIVE_NOT_RECRUITING), `NCT07263802` (impaired glucose metabolism, n=90, NOT_YET_RECRUITING), and `NCT07776925` (CKD, n=30, NOT_YET_RECRUITING).

### Conclusion
Maintain **Tier 3**. The core claim profile remains accurate: plausible acute postprandial glycemic and ocular-surface benefits, with insufficient long-term, standardized, adequately powered human RCT evidence for broader cardiometabolic or aging endpoints.

```json
{
  "new_pmids": [
    "42941909",
    "43201879",
    "40962336",
    "41750585"
  ]
}
```