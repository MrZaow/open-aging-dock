<!-- task_key=evidence_refresh:otc:hafnia_alvei_ha4597:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Refresh Scope & Verdict
Live NCBI PubMed (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`), ClinicalTrials.gov API v2, and web regulatory queries were performed on 2027-01-02 for **Hafnia alvei HA4597** (`target_scope: otc`, `current_tier: 3`). Across all PubMed records mentioning `HA4597` (9 total records, all inspected), no newly published human randomized controlled trials (RCTs), systematic reviews, or meta-analyses appeared between 2024 and January 2027. No HA4597-specific FDA, EFSA, or recall safety alerts were identified. **Tier 3 is CONFIRMED.**

### Status of Current Evidence & Registered Trials
- **Pivotal human RCT (unchanged):** The single published efficacy RCT remains the multicenter, double-blind, placebo-controlled proof-of-concept study in overweight adults on a moderate hypocaloric diet (PMID `34205871`, *Nutrients*, 2021 Jun 1).
- **Post-bariatric surgery RCT (pending publication):** The triple-blind, 12-month, placebo-controlled protocol published in *Trials* (PMID `37248499`, 2023 May 29) maps to ClinicalTrials.gov `NCT05170867` (started 2022-01-14). As of 2027-01-02, registry status is `COMPLETED` with primary completion on `2025-05-31`, `hasResults: False`, and no peer-reviewed results article is indexed in PubMed. Results from this trial should be re-checked in the next 90-day cycle.
- **2026 preclinical & case-report PMIDs already tracked:** Mouse mechanistic studies confirm melanocortin receptor (MC4R) signaling dependence (PMID `42589617`, *Int J Mol Sci*, 2026 Aug 3) and selective intestinal brush-border alkaline phosphatase activation with gut-barrier effects (PMID `42795310`, *Life (Basel)*, 2026 Aug 30). Already-tracked species-level opportunistic infection reports cover AmpC-overexpressing, ciprofloxacin-resistant prosthetic joint infection (PMID `43190062`, *Infect Drug Resist*, 2026) and HLH secondary to fulminant *H. alvei* sepsis in X-linked lymphoproliferative syndrome type 2 (PMID `43254720`, *J Investig Med High Impact Case Rep*, 2026).

### Newly Verified PubMed PMIDs (Added to `new_pmids`)
- **PMID `43145510`** (*Psychiatry Clin Neurosci*, 2026 Dec 6; doi: `10.1111/pcn.70177`, Egalini et al.): *"Regression of primary polydipsia during exposure to an alpha-MSH-mimetic probiotic (Hafnia alvei HA4597)."* Very recent HA4597-specific human clinical report; no PubMed abstract is indexed, so it represents hypothesis-generating observational evidence rather than RCT proof.
- **PMID `39203813`** (*Nutrients*, 2024 Aug 13): *"Comparison of Glucose Metabolizing Properties of Enterobacterial Probiotic Strains In Vitro."* Demonstrated that HA4597 maintained growth in 0.5% glucose with higher glucose consumption and stronger glucose-transporter downregulation than *E. coli* K12 (mechanistic preclinical data only).
- **PMID `41653649`** (*Diagn Microbiol Infect Dis*, 2026 May; doi: `10.1016/j.diagmicrobio.2026.117301`, Kim et al.): *"Clinical characteristics and outcomes of adult patients with Hafnia alvei bacteremia in a tertiary care hospital."* Species-level opportunistic bacteremia cohort (not HA4597 supplementation) relevant for ongoing safety monitoring in immunocompromised or critically ill populations.

### Additional Contextual Records Checked (Not Added)
- **PMID `42338933`** (*Front Med (Lausanne)*, 2026): Additional species-level opportunistic infection case report (chorioamnionitis/septicemia); consistent with existing caution flags already represented by `43190062`, `43254720`, and `41653649`.
- **PMID `41715057`** (*BMC Complement Med Ther*, 2026 Feb 20): In vitro testing of botanical extracts (astragalus, pineapple stem, bergamot) across nine gut-associated monocultures including HA4597; tangential to HA4597 efficacy or safety.
- **Regulatory/safety watch:** No FDA or EFSA safety warnings, recalls, or novel-food bans target HA4597 specifically. Broad caution against live probiotics in severely immunocompromised or critically ill patients remains appropriate given species-level opportunistic reports.

### Recommendation
Maintain **Tier 3** (`CONFIRMED`) and keep `NCT05170867` (`37248499`) on the next 90-day PubMed watch for peer-reviewed post-bariatric trial results.

```json
{
  "new_pmids": [
    "43145510",
    "39203813",
    "41653649"
  ]
}
```