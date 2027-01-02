<!-- task_key=evidence_refresh:otc:gymnema_sylvestre_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 1. Verdict Rationale (Tier 3 Confirmed)
Live NCBI PubMed surveillance (2023–2026) and regulatory checks corroborate maintaining **Gymnema sylvestre Extract** at **Tier 3**. The pre-fetched 2024–2026 PubMed list was empty, but targeted live `esearch.fcgi` / `esummary.fcgi` / `efetch.fcgi` queries returned relevant new human trials, a 2026 systematic review, and isolated safety reports. None provide large, multicenter, long-duration monotherapy RCT evidence on hard cardiometabolic or aging endpoints to justify upgrading above Tier 3, and no standalone FDA or EFSA safety alert warrants downgrading.

### 2. Existing Evidence Baseline (`current_pmids`)
- **PMID 36580574** (*Phytother Res*, Mar 2023; meta-analysis of 6 RCTs): Reduced triglycerides, total cholesterol, LDL, fasting blood sugar (all p < 0.001), and DBP (p = 0.003), limited by notable heterogeneity, low study quality, and small/homogeneous samples.
- **PMID 34467577** (*Phytother Res*, Dec 2021; meta-analysis of 10 studies, n = 419, T2DM): Reduced FBG, PPBG, HbA1c, triglycerides, and total cholesterol vs baseline, with very high heterogeneity (I² = 80%–99%).
- Existing safety/PK baseline already includes **32626054** (*EFSA J*, 2018 risk assessment), **26916641** / **27761064** (2016 PK and CYP modulation), and **35318201** (*BMJ Case Rep*, Mar 2022; toxic hepatitis-associated aplastic anaemia after dual homeopathic remedies and *G. sylvestre*).

### 3. New Human Efficacy Evidence (2023–2026)
- **PMID 43067361** (*Appetite*, Nov 2026; systematic review across 4 botanicals, 55 articles through Aug 2026): Found acute *G. sylvestre*/gymnemic acid consistently alters sweet taste perception and preference, while chronic intake (e.g., dissolving mints/lozenges) reduces sugar cravings. Authors explicitly flag moderate-to-high risk of bias, methodological heterogeneity, and limited applicability to clinically compromised populations.
- **PMID 39855349** (*Appetite*, Mar 2025; randomized crossover trial, n = 32 healthy adults, 14-day GS mints): *Ad libitum* dosing reduced daily sugar-sweetened beverage intake by 42% (p = 0.015) and overall sugar cravings by 28% (p = 0.045) relative to day-0 baseline placebo testing; both *ad libitum* and systematic regimens lowered chocolate pleasantness (p < 0.005) and desire (p = 0.005). Qualitative sub-study **PMID 40944109** (*Nutrients*, Aug 2025; n = 7) echoed reduced appeal of sweet foods.
- **PMID 39064727** (*Nutrients*, Jul 2024; randomized comparative study, n = 50 adults with obesity, 3 months): *G. sylvestre* lowered fasting glucose and resistin gene expression (p < 0.05), whereas berberine outperformed it on body weight, blood pressure, and visfatin/apelin gene expression. Mild GI adverse effects attenuated during month 1.
- **Multi-ingredient RCTs (confounded for GS attribution)**: **PMID 39125340** (*Nutrients*, Jul 2024; n = 81, FBG 98–125 mg/dL, *Zea mays* + *G. sylvestre* + zinc + chromium, 3 months) reported lower FBG and HbA1c in the 1-tablet/day arm only (p < 0.001) without a dose-response in the 2-tablet/day arm, and no hepatic/renal toxicity. **PMID 38137721** (*J Clin Med*, Dec 2023; n = 75, T2DM, inositols + α-lactalbumin + *G. sylvestre* + zinc) showed no ITT glycemic difference vs placebo, though total cholesterol (p = 0.01) and LDL (p = 0.03) improved at 3 months.

### 4. Safety & Regulatory Surveillance
- **PMID 42027855** (*JAAD Case Rep*, May 2026; case report): Verified PubMed entry documenting drug-induced hypersensitivity syndrome (DIHS) associated with an OTC *G. sylvestre* supplement marketed as a natural GLP-1 mimetic (PubMed abstract blank; PMC case summary reports a 59-year-old woman). Single case report warrants monitoring but does not establish population incidence.
- **PMID 38803590** (*Yonago Acta Med*, May 2024; mechanistic/in vitro): *G. sylvestre* extracts inhibited HepG2 cell viability in vitro; however, the authors attributed CYP3A4-mediated hepatotoxicity primarily to *Coleus forskohlii*.
- **FDA / EFSA / LiverTox**: No standalone 2024–2026 FDA or EFSA alerts, recalls, or confirmed direct-hepatotoxicity reclassification specifically targeting pure *G. sylvestre*. Additive hypoglycemia with antidiabetic drugs remains the primary clinical caution.

### 5. Recommended `new_pmids`
`43067361`, `39855349`, `39064727`, `42027855` (up to 4 highest-signal verified additions spanning systematic review, monotherapy trials, and safety vigilance).

```json
{
  "new_pmids": [
    "43067361",
    "39855349",
    "39064727",
    "42027855"
  ]
}
```