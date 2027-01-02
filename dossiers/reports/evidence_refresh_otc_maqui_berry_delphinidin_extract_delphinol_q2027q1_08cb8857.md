<!-- task_key=evidence_refresh:otc:maqui_berry_delphinidin_extract_delphinol:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Summary (2027-01-02)

**Verdict: `CONFIRMED` at Tier 3** for **Maqui Berry Delphinidin Extract (Delphinol®)** (`maqui_berry_delphinidin_extract_delphinol`, OTC). Live NCBI PubMed searches (`esearch.fcgi` / `esummary.fcgi` / `efetch.fcgi`) covering 2024–2027 plus historical RCT/meta-analysis/safety queries identified no adequately powered new randomized controlled trial (RCT), no meta-analysis, and no safety or hepatotoxicity alert warranting a tier or core-claim revision.

### Baseline Evidence Anchor (Already Indexed)

All 8 existing PMIDs were verified live. Notably, **`42351960`** (*Antioxidants (Basel)*, May 2026) is already indexed: a PRISMA 2020, PROSPERO-registered systematic review of 12 human clinical trials (2014–2023) using RoB 2/ROBINS-I and GRADE. It concluded that certainty of evidence ranges from **moderate to very low** due to small samples, heterogeneity, and short duration—most consistent for ocular surface/dry eye (`31193920`, `37026311`) and acute postprandial glycemia (`24861886`, `28025651`), with modest or inconsistent chronic HbA1c/lipid effects (`27820958`). Oxidative stress (`26400431`) and bioavailability (`30423989`) data remain supportive but surrogate-based.

### Newly Verified PubMed Records Added to `new_pmids` (4)

- **PMID `42941909`** (*Int J Mol Sci*, Oct 2026) — Exploratory within-subject acute pilot in 10 adults with overweight/obesity (sensory panel n = 66) comparing white bread alone vs. unencapsulated (UMBG) or microencapsulated (MMBG) maqui berry gummies over 120 min. Glucose concentrations were lower with gummies (p < 0.05) and total glucose AUC was lower with MMBG vs. control (p < 0.0207); 120-min insulin was higher under both gummy arms (p < 0.01), while GLP-1 change from baseline did not differ (p > 0.05). Fixed sequence, small sample, non-Delphinol® matrix, and lack of a matched placebo preclude causal attribution or superiority claims.
- **PMID `43201879`** (*Metabol Open*, Dec 2026) — Delphinol®-specific **in vitro** study (50 μg/mL) in THP-1 M1 macrophages and oleic-acid-induced insulin-resistant SW872 adipocytes. Attenuated pro-inflammatory cytokine mRNA (IL-1β, IL-6, IL-8, TNF-α) and modulated adipokines (leptin, adiponectin, PPARγ, C/EBPα), insulin-stimulated glucose uptake, ATP, Apelin, and qualitative GLUT4/CD36 distribution. Mechanistic only; does not alter clinical tier.
- **PMID `41750585`** (*Antioxidants (Basel)*, Feb 2026) — Functional food narrative review covering Nrf2-HO-1/NF-κB pathways, bioavailability limits, and early cardiometabolic/renal/vascular applications; explicitly calls for robust clinical trials and improved bioavailability formulations.
- **PMID `36420523`** (*J Complement Integr Med*, Jun 2023) — Previously unindexed single-blind 30-day RCT in healthy adults (n = 15/group; Maqui 500® 1,000 mg/day vs. no supplementation). Blood tests, blood pressure, and biometrics did not differ between T0 and T3; HRV autonomic coordination (p = 0.05) and SF-12 mental score (p = 0.02) improved modestly, but authors note abnormal seasonal heat likely confounded outcomes.

### Additional Screened Records (Not Added to `new_pmids`)

- **Reviews/protocols without new clinical efficacy data:** `40292440` (*Nutrients*, Mar 2025, CKD narrative review noting limited human CKD data), `38618933` (*Food Funct*, May 2024, metabolic homeostasis review), `42884731` (*Nutrients*, Oct 2026, berry/IBD systematic review), and `40962336` (*BMJ Open*, Sep 2025, multi-food polyphenol RCT protocol without results).
- **Historical pilot:** `25208615` (*Panminerva Med*, Sep 2014, n = 13 MaquiBright® 30 or 60 mg/day dry eye pilot; 60-day blood chemistry/rheology safety labs unremarkable).

### Safety & Regulatory Watch

Targeted PubMed queries for hepatotoxicity, liver injury, adverse events, recalls, and case reports yielded **zero** human safety alerts (only hit `40141065` is an in vitro indole alkaloid microglia paper). Secondary web checks found no FDA or EFSA safety alerts, recalls, or hepatotoxicity warnings for maqui berry, *Aristotelia chilensis*, or Delphinol® across 2024–2026. Existing Tier 3 framing remains appropriate pending larger, longer-term, placebo-controlled RCTs.

```json
{
  "new_pmids": [
    "42941909",
    "43201879",
    "41750585",
    "36420523"
  ]
}
```