<!-- task_key=evidence_refresh:otc:black_raspberry_extract_rubus_occidentalis:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

Because the pre-fetched PubMed feed returned HTTP 429, a live rate-limited NCBI E-utilities refresh (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) was executed covering `2024/01/01`–`2027/01/31` (51 records for `"Rubus occidentalis"` / `"black raspberry"` / `"black raspberries"`). All 8 baseline PMIDs (`24706588`, `26891216`, `26740254`, `27279471`, `37571251`, `32112501`, `16478275`, `16415112`) were also verified live via `esummary.fcgi` and confirm the existing Tier 3 framing (small cardiometabolic/prehypertension/prediabetes/pilot RCTs, biomarker PK, and in vitro CYP3A inhibition).

### Key New Human Evidence (2024–2026)

- **Pilot RCT — Mild dementia with overweight & *H. pylori* (PMID `39939643`, 2025, *NPJ Sci Food*, `NCT05680532`):** Randomized placebo-controlled trial using 50 g/day black raspberry powder (25 g twice daily) for 8 weeks plus 2-week follow-up. Reported statistically significant improvements vs placebo in CDR (`p < 0.00001`), urea breath test (`p < 0.00001`), BMI (`p < 0.05`), inflammatory markers, oxidative index, adiponectin (`p < 0.05`), and fecal *Akkermansia muciniphila* abundance; AMPK and leptin were unchanged. **Limitations:** small, narrow-cohort pilot using high-dose whole-food powder rather than a standardized OTC extract; the PubMed abstract does not specify the Latin binomial (*R. occidentalis* vs *R. coreanus*); authors explicitly conclude that longer, larger RCTs are required to confirm findings.
- **Phase 0 smoker DNA-adduct trial — NNN/HPB (PMID `42063384`, 2026, *Carcinogenesis*):** Single-arm trial in 40 active smokers (16 men, 24 women) taking 5 g/day black raspberry (BRB) lozenges for 8 weeks. Overall buccal HPB-releasing DNA adduct reduction was **not significant** (`0.97 ± 0.51` to `0.61 ± 0.23` HPB/10^6 guanine). An exploratory sex-stratified signal showed no effect in men and significant HPB reduction in 16/24 women, with urinary NNN-N-glucuronide/free NNN rising (`1.29 ± 0.40` to `2.77 ± 0.76`, `P = 0.028`; note a minor wording inconsistency in the abstract referring to "all 40 women").
- **Phase 0 smoker DNA-adduct trial — B[a]P (PMID `39367810`, 2025, *Carcinogenesis*):** Single-arm trial in 27 smokers taking BRB lozenges (5 × 1 g/day) for 8 weeks plus 4-week washout. Buccal BPDE-N2-dG adducts declined 26.3% at midpoint (`P = 0.01506`), 36.1% at end of intervention (`P = 0.00355`), and 16.6% post-washout (`P = 0.007586`).
- **Smoker oxidative-stress trial (PMID `38286439`, 2024, *Cancer Prev Res (Phila)*):** Single-arm trial in 21 smokers taking BRB lozenges (5 × 1 g/day) for 8 weeks plus washout. Buccal 8-oxodG fell 17.08% at midpoint (`P = 0.00079`) and 16.46% at end (`P = 0.026`); urinary 8-oxodG fell 12.44% at midpoint (`P = 0.034`) and 25.72% at end (`P = 0.202`, NS). Urinary 8-isoprostane did not change significantly.

### Supporting Reviews, Metabolomics & Species Hygiene

- **Systematic review (PMID `38417241`, 2024, *Phytomedicine*):** Synthesized 73 papers (63 mechanistic, 10 clinical trials) on *R. occidentalis* anticancer pathways; highlights low systemic bioavailability limiting systemic efficacy, stronger rationale for topical formulations, and minimal reported side effects.
- **Secondary metabolomics (PMID `38779578`, 2024, *Food Front*):** Non-targeted metabolomics of 11/14 responders from a prior 9-month familial adenomatous polyposis study (60 g/day oral BRB powder + suppositories vs suppositories alone), noting shifts in 23 urinary and 6 plasma metabolites.
- **Translational review (PMID `42280217`, 2026, *Molecules*):** Summarizes favorable safety and biomarker modulation for berry-derived preparations (including BRB gels/troches) in early oral-lesion/HNSCC contexts.
- Excluded from efficacy weighting: *Rubus coreanus* Miquel studies (e.g., `42923412`) and preclinical multi-botanical mixtures (e.g., `41574595` / corrigendum `42500942`).

### Safety & Regulatory Watch

No FDA or EFSA safety alerts, recalls, or hepatotoxicity (HILI) warnings specific to *Rubus occidentalis* were identified for 2024–2026. Human trials continue to report favorable short-term tolerability; the existing in vitro CYP3A inhibition citation (`16415112`) remains reasonable precautionary context.

### Rationale for Tier Retention

None of the new 2024–2026 records constitute a large, replicated Phase 3 RCT with hard clinical or aging endpoints, nor a meta-analysis establishing higher clinical certainty, nor a new safety alert. Early positive signals remain dominated by small pilots, uncontrolled Phase 0 biomarker studies, and high-dose powder or local-delivery formats. **Tier 3 remains accurate.**

```json
{
  "new_pmids": [
    "39939643",
    "42063384",
    "39367810",
    "38286439"
  ]
}
```