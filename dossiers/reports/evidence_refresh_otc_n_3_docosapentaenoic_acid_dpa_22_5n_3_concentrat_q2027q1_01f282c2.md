<!-- task_key=evidence_refresh:otc:n_3_docosapentaenoic_acid_dpa_22_5n_3_concentrat:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 4 Unchanged)

A 90-day living-evidence watch for OTC **n-3 docosapentaenoic acid (DPA, 22:5n-3) concentrate** confirms that **Tier 4** remains accurate. No newly published human randomized controlled trials (RCTs) evaluating isolated OTC n-3 DPA concentrate on clinical or aging endpoints, and no FDA or EFSA safety alerts or recalls specifically targeting DPA supplements, were identified through early January 2027.

### Search Coverage & Pre-Fetch Triage
- The pre-fetched query encountered an NCBI HTTP 429 error (`pubmed_recent_error`), and the fallback general RCT batch (`42280457`, `41856247`, `41788682`, `41473194`, `40083257`, `38404134`) consisted primarily of linoleic acid, ALA, dairy, broiler, and laying-hen studies rather than isolated DPA supplementation.
- Direct live NCBI PubMed (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) queries for 2024–2026 resolved the gap and verified both the existing atlas citations (`31740197`, `41956323`, `32142084`, `33315722`, `30716358`, `28391875`, `39332744`) and recent human/safety literature.

### Newly Verified 2024–2026 PubMed Additions (`new_pmids`)
- **PMID 42906756** (*J Lipid Res*, Nov 2026 — RCT, n = 48 healthy adults): Pure EPA (3 g/day vs corn oil, 4 weeks + 4-week washout) significantly increased erythrocyte EPA, DPA, and the Omega-3 Index at Week 4. Notably, **DPA remained elevated at Week 8** after withdrawal while EPA and the Omega-3 Index showed partial recovery. This adds human membrane-kinetics context alongside already-indexed PMID `41956323`, though it tested EPA rather than isolated DPA.
- **PMID 38892543** (*Nutrients*, May 2024 — Meta-analysis of 36 observational studies published up to July 2022): Pooled circulating n-3 PUFAs showed an inverse association with coronary heart disease (CHD), including **DPA specifically** (RR 0.80, 95% CI 0.67–0.95, p < 0.05). Observational and non-causal.
- **PMID 39797109** (*J Clin Med*, Dec 2024 — Systematic review and meta-analysis of 10 prospective cohorts, n = 310,955, mean follow-up 8.7 years): Higher combined plasma/serum phospholipid EPA + DHA + DPA was associated with lower sudden cardiac death and cardiovascular mortality (HR 0.55, 95% CI 0.37–0.82); sub-analyses reported individual HRs for EPA and DHA only, not DPA alone.
- **PMID 38257071** (*Nutrients*, Jan 2024 — Cross-sectional Swiss-AF cohort, NCT02105844, n = 2,373 patients with atrial fibrillation): Whole-blood DPA was inversely associated with both D-dimer (activated coagulation) and beta-thromboglobulin (platelet activation), whereas EPA correlated positively with beta-thromboglobulin. Mechanistically relevant to antithrombotic hypotheses and AF safety context, but cross-sectional.

### Other Contextual Findings & Safety Watch
- **Preclinical & narrative updates:** Recent 2024–2026 DPA-specific titles remain dominated by biosynthesis/manufacturing, SPM total synthesis (`38930898`), animal/cellular inflammation models of n-3 DPA-derived resolvins (`41864168`, `42074000`), and observational analyses (`39119460`, `42548557`). International intake guideline review (`41277237`, *Nutr Res Rev*, Nov 2025) highlights that quantitative dietary targets remain centered on EPA + DHA rather than standalone DPA.
- **Prescription comparator & trials:** No 2024–2026 pivotal RCTs on the EPA+DPA free fatty acid drug MAT9001 appeared in PubMed beyond ENHANCE-IT (`35232215`, 2022). An isolated DPA clinical trial (`NCT04088240`) remains discontinued/terminated, leaving a persistent gap in standalone human intervention data.
- **Regulatory/Safety:** No urgent FDA or EFSA safety alerts or recalls specifically targeting n-3 DPA supplements were found; omega-3-rich microbial oils continue under routine EU Novel Food and U.S. GRAS regulatory oversight.

### Rationale for Maintaining Tier 4
Existing evidence already captures the core rationale for Tier 4: biologically plausible SPM precursor activity, human kinetics (`31740197`, `41956323`), favorable observational cardiometabolic biomarkers, and an absence of isolated-DPA OTC RCTs establishing causal healthspan or clinical benefits. Neither upgrading nor downgrading is warranted.

```json
{
  "new_pmids": [
    "42906756",
    "38892543",
    "39797109",
    "38257071"
  ]
}
```