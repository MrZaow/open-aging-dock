<!-- task_key=evidence_refresh:otc:alkylglycerol_rich_shark_liver_oil_alkyrol:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Watch Scope & Methodology
Because the pre-fetched PubMed call returned HTTP 429, a live watch (2024-01-01 to 2027-01-02) was executed directly against NCBI PubMed E-utilities (`esearch`, `esummary`, `efetch`), ClinicalTrials.gov API v2, and web search for regulatory alerts (FDA/EFSA). The core query returned 37 PubMed records and a supplemental plasmalogen/safety query returned 30 records; all 8 baseline `current_pmids` (`34146594`, `27188987`, `26622368`, `34684329`, `38861870`, `1994557`, `29059558`, `17118876`) were verified via `esummary.fcgi`. ClinicalTrials.gov v2 returned 4 completed records, none representing a newly posted standalone Alkyrol or shark liver oil aging/longevity RCT.

### Newly Verified PubMed Evidence (added to `new_pmids`)
- **PMID 41621932** — Suhaimi DN, Zulfakar MH et al. (*J Oleo Sci* 2026;75(2):87-103; doi:10.5650/jos.ess25208). Scoping review of 16 human and in vivo animal studies on shark liver oil (SLO). Identifies alkylglycerols (AKGs) as key context-dependent immunomodulatory bioactives, but concludes evidence is promising yet preliminary and calls for rigorous, standardized clinical trials.
- **PMID 43263449** — Beyene HB, Paul S et al. (*Prog Lipid Res* 2026 Dec 31;101412; doi:10.1016/j.plipres.2026.101412). Review from the same research group as baseline PMIDs `34146594` and `38861870`. Evaluates alkylglycerol and precursor strategies to elevate endogenous plasmalogens, explicitly stressing that human evidence remains predominantly observational and distinguishing biochemical target engagement from clinical benefit.
- **PMID 42451184** — Bogusz A, Szewczyk K et al. (*Nutrients* 2026 Jul 5;18(13); doi:10.3390/nu18132184). 12-week RCT in 46 women with endometriosis comparing Healthy Eating Plate alone vs plus multi-component fish-derived lipids (FDLs; formula including omega-3 fatty acids, alkylglycerols, squalene, vitamins A/D3). Reported higher serum IL-10 (32.5 ± 51.5 to 265 ± 508 pg/mL; p = 0.024; ANCOVA 5.07 [95% CI: 1.32–19.48], p = 0.019) and higher ≥1-point VAS pain responder rate (73.9% vs 34.8%; adjusted RR = 2.11 [95% CI: 1.16–3.89], p = 0.014), but no significant between-group differences on continuous VAS, EHP-30 pain, fecal calprotectin, or other cytokines (IL-1β, IL-6, IL-8, TNF-α). Effects cannot be attributed to alkylglycerols alone.
- **PMID 40034703** — Gómez de Cedrón M, Moreno-Rubio J et al. (*Front Immunol* 2025;16:1519978; doi:10.3389/fimmu.2025.1519978; NCT05080920). Double-blind, parallel RCT in lung, colorectal, and breast cancer patients evaluating rosemary phenolic diterpenes formulated with bioactive alkylglycerols (`Lipchronic`). Well tolerated; reduced systemic inflammation markers including neutrophil-to-lymphocyte ratio in the lung cancer subgroup. Confounded by phenolic diterpenes.

### Related Context & Safety / Regulatory Check
- **Stability & pharmacology context:** An in vitro study (**PMID 43054857**, George AD et al., *Food Sci Nutr* 2026;14(11):e72555) showed monoalkylglycerol stayed chemically stable over 28 days at room temperature and across simulated digestion (pH 1–8), whereas alkenylphosphatidylethanolamine hydrolyzed completely at pH 1–2 and degraded rapidly at 37 °C. A Phase I RCT of the synthetic plasmalogen precursor PPI-1011 (**PMID 40083139**, Smith T et al., *Clin Transl Sci* 2025;18(3):e70195) showed sustained PlsEtn 16:0/22:6 elevation with mild GI-predominant adverse events in both active and placebo oil arms (pharmaceutical analog, not OTC Alkyrol).
- **Adjacent literature retraction:** A 2026 *Front Cell Dev Biol* retraction notice (**PMID 42662445**, following Expression of Concern **PMID 41695395**) retracted a separate 2022 targeted plasmalogen study (doi:10.3389/fcell.2022.864842). It does not involve shark liver oil/Alkyrol, but warrants caution against generalizing plasmalogen cognitive claims.
- **Safety / regulatory alerts:** No targeted FDA or EFSA recalls or safety alerts specific to shark liver oil or alkylglycerol supplements were identified for 2024–2026. EFSA's updated broad assessment of dioxins and dioxin-like PCBs following revised WHO TEFs reinforces the existing environmental-contaminant vigilance documented in baseline PMIDs `29059558` and `17118876`.

### Tier Verdict
**CONFIRMED at Tier 3.** No standalone human RCT of Alkyrol or purified shark liver oil alkylglycerols demonstrated definitive hard clinical endpoints, and no new compound-specific safety alert emerged. Existing Tier 3 framing and contaminant caveats remain accurate.

```json
{
  "new_pmids": [
    "41621932",
    "43263449",
    "42451184",
    "40034703"
  ]
}
```