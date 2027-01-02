<!-- task_key=evidence_refresh:otc:phellinus_linteus_extract_sanghuang:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Scope & Live Verification
Because the pre-fetched PubMed payload returned HTTP 429, this 90-day refresh (as of 2027-01-02) queried NCBI E-utilities directly (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) and ClinicalTrials.gov API v2 across taxonomic synonyms (`Phellinus linteus`, `Tropicoporus linteus`, `Sanghuangporus`, `Sanghuang`, `Inonotus sanghuang`, `meshima`, `mesima`). All 8 existing `current_pmids` were re-verified, alongside 2024–2027 clinical, review, and safety/toxicology queries (39 targeted clinical/review/safety records; 81 total records from mid-2025 to Jan 2027; 28 lifetime PK/toxicity/safety records).

### Key Clinical & Safety Findings (2024–2026)
- **No new published human RCTs, meta-analyses, or safety alerts**: No newly published randomized controlled trials, quantitative meta-analyses, DILI/hepatotoxicity case reports, or FDA/EFSA safety alerts appeared on PubMed in 2024–2026 beyond the indexed entries (`40590265`, `42379430`, `43061434`).
- **Existing human RCT base remains unchanged**: Evidence rests on two small 2022 Korean 8-week immune-marker trials — `36042633` (n = 98; 1,000 mg/day; increased NK cell activity vs placebo, P < 0.05; secondary cytokines/IgG non-significant; no liver/renal adverse outcomes) and pilot `36221338` (n = 30; 1,000 or 2,000 mg/day; non-significant trends, no safety hazards).
- **Observational oncology signal (already indexed)**: `40590265` (2025 retrospective cohort, n = 407 resected pancreatic cancer patients) reported unadjusted mean OS 47.0 vs 35.0 mo (P < 0.001) and non-FOLFIRINOX subgroup OS 43.9 vs 35.0 mo (P = 0.021), but multivariate OS was borderline (HR 0.614, 95% CI 0.376–1.002, P = 0.051); retrospective confounding precludes upgrading Tier 3.
- **Persistent translational gaps**: `43061434` (2026 review) confirms taxonomic reassignment from *Phellinus linteus* sensu lato to *Sanghuangporus*, structural heterogeneity, mostly correlative receptor findings, and unestablished human oral bioavailability/PK. Preclinical CYP inhibition caution (`12882294`) also remains relevant.

### New Verified PubMed Additions (2024–2026)
- **PMID `37844741`** (2024 Jan, *J Ethnopharmacol*): Acute (14-day, rats) and subacute (28-day, mice) oral toxicity of *S. vaninii* crude polysaccharide (2,500–10,000 mg/kg reported in results). Acute NOAEL was 10,000 mg/kg with no deaths or ALT/AST/TP/Cr shifts; subacute mice showed reduced body weight (all doses), lower food intake (5,000–10,000 mg/kg), altered organ coefficients and hematology (lower LYM%), and mild liver histopathology in female mice at 10,000 mg/kg — nuanced high-dose preclinical toxicology, not a human safety alert.
- **PMID `38542832`** (2024 Mar, *Molecules*): Narrative review of *Sanghuangporus* spp. taxonomy, bioactives, extraction, and functional-food safety.
- **PMID `38987829`** (2024 Jul, *Fungal Biol Biotechnol*): Review covering cultivation, bioactives, and clinical trials of *Taiwanofungus camphoratus*, *Inonotus obliquus*, and *Tropicoporus linteus*.
- **PMID `42824029`** (2026, *Front Immunol*): Preclinical mouse study of *S. sanghuang* polysaccharide SSP1 in cyclophosphamide-induced immunosuppression linking oral dosing to gut microbiota, SCFAs, and immune remodeling.

### Pipeline Watch (Not Yet Published)
- **NCT06902662** (National Taiwan Sport University): Completed double-blind, placebo-controlled parallel RCT (actual n = 58 healthy adults; *S. sanghuang* mycelia extract `SS-MN4`, 500 mg/day × 42 days for anti-fatigue/performance; started 2025-04-07, primary completion 2025-07-15, last updated 2026-11-24). No results posted (`hasResults: false`) and no PubMed indexation yet; re-check next cycle.

### Conclusion
**Tier 3 CONFIRMED.** Existing claims and caution framing remain accurate with no grounds to upgrade or downgrade.

```json
{
  "new_pmids": [
    "37844741",
    "38542832",
    "38987829",
    "42824029"
  ]
}
```