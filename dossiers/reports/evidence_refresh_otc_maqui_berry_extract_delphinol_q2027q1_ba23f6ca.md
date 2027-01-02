<!-- task_key=evidence_refresh:otc:maqui_berry_extract_delphinol:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Scope & Verification
Because the pre-fetched 2024–2026 PubMed query encountered HTTP 429, a live NCBI E-utilities watch (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) was run for `2024/01/01`–`2027/01/31` (plus a `2020–2027` RCT/safety/case-report check), supplemented by a web search for FDA/EFSA safety alerts, recalls, and hepatotoxicity reports. No repository files or external systems were modified.

### Alignment With Current Tier 3 Anchor Evidence
The indexed PRISMA 2020 systematic review (`PMID 42351960`, *Antioxidants (Basel)*, May 22, 2026) synthesized 12 human clinical trials published between 2014 and 2023 on oral *Aristotelia chilensis* supplementation (spanning the existing ocular and glycemic trials such as `PMID 24861886`, `PMID 26400431`, `PMID 27820958`, `PMID 28025651`, `PMID 30423989`, `PMID 31193920`, and `PMID 37026311`). It concluded that acute postprandial glycemic lowering and ocular surface outcomes (tear production, dry-eye symptoms) are the most consistent signals, whereas chronic HbA1c and lipid effects are modest and inconsistent, with **moderate-to-very-low** overall GRADE certainty due to small samples, short durations, and heterogeneity. This fully supports keeping Tier 3.

### Newly Verified PubMed Records (Not in `current_pmids`)
- **`PMID 42941909` (*Int J Mol Sci*, Oct 15, 2026 — Pilot human study):** Acute within-subject study in 10 adults with overweight/obesity comparing white bread alone vs. unencapsulated (UMBG) or microencapsulated (MMBG) maqui berry gummies in a fixed sequence. Glucose was lower with gummy co-consumption (`p < 0.05`) and total glucose AUC was lower with MMBG vs. control (`p < 0.0207`); 120-min insulin was higher with both (`p < 0.01`), while baseline-adjusted GLP-1 changes did not differ significantly (`p > 0.05`). Authors explicitly caution that small sample size, fixed sequence, and lack of a matched placebo gummy preclude causal attribution or superiority claims.
- **`PMID 43201879` (*Metabol Open*, Dec 2026 — In vitro mechanistic):** Evaluated Delphinol® (`50 µg/mL`) in human THP-1 M1 macrophages and oleic-acid-treated SW872 adipocytes. Downregulated pro-inflammatory mRNA (`IL-1β`, `IL-6`, `IL-8`, `TNF-α`), modulated adipokine/lipogenesis transcripts, and increased insulin-stimulated glucose uptake and GLUT4 redistribution. Non-clinical; requires primary-cell and in vivo validation.
- **`PMID 41750585` (*Antioxidants (Basel)*, Feb 3, 2026 — Review):** Summarizes maqui phenolic composition, Nrf2-HO-1/NF-κB pathways, limited bioavailability, and early cardiometabolic/renal human data; concludes robust clinical trials are still required.
- **`PMID 40292440` (*Nutrients*, Mar 18, 2025 — Narrative review):** Reviews preclinical nephroprotective evidence in chronic kidney disease while noting limited human CKD data and unestablished long-term safety/dosing.

### Other Screened Publications (Not Added to `new_pmids`)
- **`PMID 40962336` (*BMJ Open*, Sep 16, 2025):** PREDIET-ARAC **study protocol** only (12-week multi-polyphenol blend including maqui alongside green tea, olive leaf, cranberry, and grape; no outcomes reported).
- **`PMID 38618933` (*Food Funct*, May 7, 2024):** Review of metabolic homeostasis and oral bioavailability.
- **`PMID 42039978` (*Int J Ophthalmol*, 2026):** Animal-only systematic review of flavonoids for dry eye disease.
- **`PMID 36420523` (*J Complement Integr Med*, Jun 1, 2023):** Prior short-term RCT on HRV/resilience within the 2014–2023 window covered by `PMID 42351960`.

### Safety & Regulatory Watch (2024–2026)
No PubMed hepatotoxicity case reports, drug-induced liver injury signals, or clinical adverse-event alerts were found for Delphinol®, MaquiBright®, or maqui berry fruit extract (`PMID 41645484` examined leaf-extract antibiotic synergy *in vitro* only). Web regulatory checks identified no FDA recalls, warning letters, LiverTox entries, or EFSA safety alerts targeting Delphinol®, MaquiBright®, or maqui berry extracts. Short-term tolerability remains favorable, while long-term continuous safety (>3–6 months) and human drug-interaction data remain limited.

### Verdict Rationale
Verdict **CONFIRMED** at **Tier 3**. No landmark chronic RCT, quantitative meta-analysis, or safety alert warrants changing the tier or core clinical claims. Re-evaluate when adequately powered, placebo-controlled multi-month RCTs of standardized extracts report.

```json
{
  "new_pmids": [
    "42941909",
    "43201879",
    "41750585",
    "40292440"
  ]
}
```