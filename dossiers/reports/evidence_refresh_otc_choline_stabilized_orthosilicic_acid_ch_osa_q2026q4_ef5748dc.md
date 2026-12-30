<!-- task_key=evidence_refresh:otc:choline_stabilized_orthosilicic_acid_ch_osa:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Search Scope & Baseline Verification
Because the pre-fetched NCBI request hit HTTP 429, live NCBI PubMed queries (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`) covering 2024-01-01 to 2026-12-31 were executed directly alongside targeted web searches for FDA and EFSA safety notices. All 7 baseline PMIDs (`28056936`, `18547426`, `17960402`, `16205932`, `34587941`, `19356271`, `27438201`) were confirmed live via `esummary.fcgi`. The primary 2024–2026 PubMed search (`"choline-stabilized orthosilicic acid"`, `"ch-OSA"`, or `"orthosilicic acid"`) returned 26 records, predominantly agricultural, chemical, materials, or preclinical papers.

### Clinical Evidence Review (2024–2026)
- **No new standalone ch-OSA RCTs or meta-analyses:** A secondary UK/US-spelling clinical-trial query returned 5 records; the only human RCT (`40712106`, *Neurogastroenterol Motil*, 2025 Dec) evaluated the luminal enterosorbent Silicolgel for IBS-D/IBS-M and is unrelated to systemic oral ch-OSA.
- **New comparative cohort study (combination formula):** `42452665` (*J Clin Med*, 2026 Jul 3, Gazzeri et al.) reported a retrospective multicenter 1:1 propensity-score-matched cohort (n = 38; 19/group; mean age 71.2 ± 6.5 y; 89.5% female; mean T-score −2.61 ± 0.32) testing bio-activated orthosilicic acid plus vitamins D3 and K2 (BioSi-DK) as an adjunct to conservative care for acute osteoporotic vertebral compression fractures (AO Spine OF1–OF2). At 6 months, post-treatment NRS pain was lower vs. controls (2.05 ± 2.17 vs. 3.84 ± 2.83; p = 0.015; d = −0.71), with a greater NRS reduction (−6.21 ± 1.90 vs. −4.42 ± 2.12; p = 0.005; d = −0.89). Analgesic discontinuation (68.4% vs. 36.8%; p = 0.068) and kyphoplasty requirement (5.3% vs. 21.1%; p = 0.340) showed non-significant favorable trends; vertebral compression grade remained stable in 100% vs. 84%. Key limitations: retrospective non-randomized design, small sample size, and confounded multi-ingredient exposure (D3/K2 co-supplementation, not isolated ch-OSA). Authors call for prospective placebo-controlled RCTs.
- **Recent clinical & functional-food reviews:** `42247212` (*Crit Rev Food Sci Nutr*, 2026, Pan et al.) reviews OSA dietary sources, bioavailability, stabilized forms (including ch-OSA and monomethylsilanetriol), and connective-tissue/bone pathways, highlighting bioavailability and stability gaps. `40176998` (*Skin Appendage Disord*, 2025 Apr, Zaraa & Richert) notes ch-OSA among nail supplements reported to improve appearance, strength, and brittleness while flagging limited pre-market regulatory oversight.

### Mechanistic & Translational Context
- **Human osteoclast data:** `39405281` (*PLoS One*, 2024, Magnusson & Ransjö) showed that silicon (50 μg/mL; 75% OSA) inhibited RANKL-stimulated differentiation of human CD14+ monocyte-derived osteoclasts (`TRAP+` cells; `CtsK`, `CalcR`, `TRAP`, `DC-STAMP`), upregulated late `AQP9`, and reduced resorption pits and type I collagen fragment release on bone slices.
- **Translational dosing caution:** Preclinical bone/wound papers (`38177717`, `40517214`) and an atherosclerosis review (`38495942`) add mechanistic context, while an animal umbrella review (`38337624`, *Nutrients*, 2024) notes consistent animal bone effects around ~139 mg Si/kg BW/d, far above human reference intakes (~25 mg/d).

### Safety & Regulatory Watch
No FDA or EFSA safety alerts, recalls, or bans were identified for ch-OSA or oral orthosilicic acid supplements in 2024–2026. Prior EFSA Article 13 non-authorizations reflect insufficient substantiation for specific hair claims rather than safety hazards. In `42452665`, investigators reported an excellent safety profile for the combined BioSi-DK supplement over 6 months.

### Verdict Rationale
Retain **Tier 3 (`CONFIRMED`)**. New 2024–2026 human data are limited to a small, confounded retrospective fracture cohort and narrative reviews; no standalone ch-OSA RCT, meta-analysis, or safety signal warrants revising the tier or core verdict. Four newly verified PMIDs (`42452665`, `42247212`, `40176998`, `39405281`) are appended for citation tracking.

```json
{
  "new_pmids": [
    "42452665",
    "42247212",
    "40176998",
    "39405281"
  ]
}
```