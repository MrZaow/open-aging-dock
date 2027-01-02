<!-- task_key=evidence_refresh:otc:bovine_colostrum_protein_fraction_maolactingi:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Summary (Tier 3 Confirmed)

A 90-day NCBI PubMed watch and targeted regulatory scan (through January 2027) confirm that **Tier 3 remains appropriate** for **Bovine Colostrum Protein Fraction (MaolactinGI™)** (OTC). The sole peer-reviewed PubMed-indexed randomized controlled trial directly evaluating MaolactinGI™ is already captured in `current_pmids`, no independent replication RCT or meta-analysis of the proprietary fraction has appeared, and no FDA or EFSA safety alerts or recalls were identified.

### Review of Current Indexed Evidence

- **MaolactinGI™ RCT (`PMID 43030189`, *Nutrients*, Oct 28, 2026; doi:10.3390/nu18213561; PMC13764744):** 12-week (4-week run-in + 8-week intervention), 3-arm double-blind placebo-controlled trial in healthy adults (≥18 yr) with moderate upper GI discomfort (`n = 90` randomized to 500 mg/day, 250 mg/day, or placebo; `n = 83` analysed). The 500 mg/day arm significantly improved total GSRS and DQLQ scores versus placebo and preserved microbial richness (Chao1); exploratory within-group analyses suggested enrichment of SCFA-associated commensals. Well tolerated with an acceptable safety profile; authors declared no conflicts of interest. While encouraging for upper GI symptom relief, this remains a single modest-sized, short-duration trial without aging/longevity endpoints or independent replication.
- **Broader colostrum permeability baseline (`PMID 38361147`, *Dig Dis Sci*, Apr 2024):** Meta-analysis of 10 RCTs reported lower 5-h urinary L/R ratio (MD −0.24, 95% CI −0.43 to −0.04; I² = 99%) and L/M ratio (MD −0.01, 95% CI −0.02 to −0.001; I² = 29.8%), with no difference in plasma I-FABP (MD 2.30, 95% CI −293.9 to 298.5; I² = 92%).
- **Small athletic RCTs with mixed direction:** `PMID 28397754` (`n = 16`, 500 mg/day × 20 d) and `PMID 27357095` (`n = 8` crossover, 14 d; 70% truncation of exercise-induced L/R rise) support reduced permeability, whereas `PMID 22253980` (`n = 30`, 60 g/day × 8 wk running) found increased L/R permeability (251 ± 140% vs 21 ± 35% whey, P < 0.05; −7 ± 13% control, P < 0.02).

### Newly Verified PubMed Literature Added (`new_pmids`)

- **`PMID 38409162` (*Syst Rev*, Feb 26, 2024):** Systematic review of 22 clinical trials (`n = 1,427`; 4 uncontrolled, 1 crossover, 17 parallel) on bovine colostrum in GI diseases. Diarrhea frequency fell in 15/20 arms (duration largely unchanged), stool frequency fell in 7/7 studies, and abdominal pain was mixed (4 improved, 5 unchanged). Overall evidence rated limited and mixed—supporting Tier 3 rather than an upgrade.
- **`PMID 40150801` (*J Pediatr Gastroenterol Nutr*, Jun 2025):** PRISMA systematic review (8 pediatric studies). Methodological, dose, and formulation heterogeneity precluded meta-analysis; clinical benefit in pediatric gut health remains inconclusive.
- **`PMID 41226709` (*Int J Mol Sci*, Nov 2025):** Narrative/mechanistic review summarizing colostrum bioactives (IgG, lactoferrin, IGF-I, TGF-β, EGF, oligosaccharides, peptides) and translational GI research (IBD, IBS, NSAID enteropathy, NEC).

### Pre-Fetched Records Excluded from `new_pmids` & Safety Watch

- `PMID 43030189` is already indexed in `current_pmids`.
- `PMID 42882948` (*Animals*, Sep 2026; Brix vs IgG in 82 dairy-farm colostrum samples) and `PMID 41064958` (*J AOAC Int*, Jan 2026; LC-MS/MS vs AOAC 2010.01 analytical comparison showing ~25% heat-processing IgG loss) are non-clinical quality/assay studies.
- `PMID 41543063` (*Vopr Pitan*, 2025) evaluates in vitro IgE binding to milk protein hydrolysates and bovine colostrum lactoferrin in sera from 52 children (1–6 yr) with cow's milk protein allergy—not a MaolactinGI safety alert, though reinforcing standard caution for individuals with cow's milk allergy.
- Registry check: a separate formulation (*Maolactin™ FMR*, `NCT06444763`, exercise recovery/inflammation) has no PubMed-indexed publication as of this refresh. No FDA or EFSA safety alerts or recalls were identified for MaolactinGI™.

### Rationale for Verdict

Existing Tier 3 framing accurately reflects one promising, well-tolerated proprietary RCT (`n = 83` analysed) set against mixed broader bovine colostrum GI trial results, high heterogeneity in permeability meta-analyses, and absence of independent replication or longevity endpoints.

```json
{
  "new_pmids": [
    "38409162",
    "40150801",
    "41226709"
  ]
}
```