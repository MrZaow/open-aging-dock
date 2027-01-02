<!-- task_key=evidence_refresh:otc:purple_sweet_potato_anthocyanin_extract_beverage:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

Because the pre-fetched NCBI fallback hit HTTP 429, live verification was performed via NCBI PubMed (`esearch.fcgi` and `esummary.fcgi`), Europe PMC title/abstract searches (2017–2027), and targeted regulatory safety web searches for FDA/EFSA notices.

#### 1. Baseline Evidence (Verified via NCBI `esummary.fcgi`)
All five existing PMIDs remain valid and continue to define the ceiling of human evidence for purple sweet potato anthocyanin extract/beverage:
- **PMID 17299464** (*Eur J Clin Nutr*, 2008): Human intake study on serum hepatic biomarkers in healthy adult men with borderline hepatitis.
- **PMID 27508114** (*Biosci Microbiota Food Health*, 2016): 4-week open-label, non-comparative trial in Caucasian subjects with elevated blood pressure and liver function biomarkers.
- **PMID 27530473** (*Eur J Clin Nutr*, 2017): Double-blind, placebo-controlled pilot trial of an anthocyanin-rich purple sweet potato beverage on serum hepatic biomarkers in healthy Caucasians with borderline hepatitis.
- **PMID 17031052** (*Biosci Biotechnol Biochem*, 2006) & **PMID 26772410** (*Annu Rev Food Sci Technol*, 2016): Urinary acylated anthocyanin pharmacokinetics and broader anthocyanin bioavailability review.

#### 2. 2024–2026 Clinical & Safety Surveillance
- **Human RCTs / Meta-Analyses**: None identified in PubMed or Europe PMC (2024–2026, or between 2017 and 2023 following PMID 27530473). No new human efficacy trials justify promoting this candidate above Tier 3.
- **Safety / Regulatory Alerts**: No FDA or EFSA safety alerts, recalls, or toxicity warnings specifically targeting purple sweet potato anthocyanin extracts were found. In the EU, plant-derived anthocyanins remain categorized under food additive E 163 (no numerical ADI established historically by EFSA due to botanical variability, with no new toxicity flag).
- **Retraction Screened Out**: **PMID 40552287** (*Front Immunol*, 2025; rheumatoid arthritis rat/exosome study) carries a `Retracted Publication` tag on NCBI PubMed and is explicitly excluded from `new_pmids`.

#### 3. Newly Verified Preclinical & Mechanistic Literature (2024–2026)
Four non-human / mechanistic publications verified via NCBI `esummary.fcgi` were added to `new_pmids` to keep the watch log current (none justify a tier upgrade):
- **PMID 42316995** (*Food Funct*, 2026): Naturally aged mice and intestinal organoids; dietary purple sweet potato anthocyanin extracts attenuated intestinal barrier decline, hepatic lipid dysregulation, insulin resistance, and cellular senescence via a microbiota-autophagy-stem cell axis, with fecal microbiota transplantation supporting causal microbiota involvement.
- **PMID 42184515** (*Food Chem*, 2026): In vitro and molecular simulation study identifying peonidin-3-caffeoyl-feruloylsophoroside-5-glucoside as a competitive sucrase inhibitor (24.11 ± 3.05%) that increased glucose uptake in insulin-resistant HepG2 cells.
- **PMID 39895065** (*J Agric Food Chem*, 2025): High-fat diet Sprague-Dawley rats (n = 5/group, 19 weeks 5% PSP); reduced visceral fat mass, adipocyte size, TNF-alpha/IL-6/MCP-1, and NLRP3 inflammasome markers while increasing FNDC5, PGC-1alpha, and UCP-1.
- **PMID 39626114** (*J Agric Food Chem*, 2024): CCl4-induced mouse liver fibrosis model; reduced oxidative stress, inflammatory cytokines, collagens I/III, and alpha-SMA, disrupting TGFbetaR2/Smad and PDGF-B/PDGFRbeta signaling.

#### 4. Conclusion
Existing human evidence remains pilot-scale and heterogeneous, while 2024–2026 additions are exclusively preclinical/mechanistic and no safety alerts have emerged. Tier 3 is confirmed without rewriting the atlas entry.

```json
{
  "new_pmids": [
    "42316995",
    "42184515",
    "39895065",
    "39626114"
  ]
}
```