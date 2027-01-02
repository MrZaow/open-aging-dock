<!-- task_key=evidence_refresh:otc:lactiplantibacillus_plantarum_p8:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh: Lactiplantibacillus plantarum P8 (OTC, Tier 3)

**Search Scope & Method**
Pre-fetched PubMed queries returned HTTP 429, so live NCBI E-utilities queries (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`) were executed with rate-limiting covering 2024-01-01 to 2027-01-02 (plus an all-year clinical-trial/meta-analysis query and a dedicated safety query), alongside web checks for EFSA/FDA alerts. Both `[Title/Abstract]` and broad `[All Fields]` queries for `Lactiplantibacillus plantarum P-8` / `Lactobacillus plantarum P-8` / `P8` returned the exact same **10 PubMed records** for 2024–2026, and the all-year clinical-trial/meta-analysis query returned **5 records** (zero dedicated meta-analyses).

**Human Evidence Already Indexed in `current_pmids` (No Revision Needed)**
All 3 human-relevant 2024–2026 records are already present in `current_pmids`:
- **PMID 43103349** (*Ecotoxicol Environ Saf*, Dec 2026; epub Nov 2026): 10-week randomized, double-blind, placebo-controlled crossover trial in 30 young adults with frequent takeaway food consumption (baseline cohort n=40 including 10 non-takeaway controls). P-8 reduced circulating polystyrene (PS), TMAO, LPS, IL-6, IL-18, and TNF-α with increased fecal P-8 abundance. Authors explicitly frame this as preliminary clinical evidence requiring larger trials with longer follow-up.
- **PMID 38788020** (*Medicine (Baltimore)*, May 2024): 3-month RCT in 33 hyperlipidemia patients (18 probiotic, 15 control) pairing a **multi-strain** blend (*L. casei* Zhang, *B. animalis* subsp. *lactis* V9, *L. plantarum* P-8) with atorvastatin 20 mg/day; cannot isolate P-8 efficacy.
- **PMID 41837594** (*Curr Pharm Des*, Mar 2026): Narrative review of probiotics and cognition citing *L. plantarum* P8 alongside *B. breve* A1 and multispecies blends; highlights strain-specificity, interindividual variability, and the need for long-term trials.

Foundational pre-2024 human records in `current_pmids` remain unchanged: **PMID 30266270** (*Clin Nutr*, 2019; 12-week RCT, n=103 moderately stressed adults, 10 log CFU/day monotherapy; modest DASS-42 stress/anxiety/total improvements vs placebo after 4 weeks, IFN-γ and TNF-α reductions over 12 weeks, marginal cortisol P=0.090), **PMID 33511258** (*Neurobiol Stress*, 2021; metagenomic follow-up, n=43 vs n=36), **PMID 33225399** (*Eur J Nutr*, 2021; 28-day IBS adjunct RCT, n=45, same 3-strain blend), **PMID 24984992** (*Nutrition*, 2014; open-label n=33 age-stratified 4-week study, 6x10^10 CFU/day, transient effects), and **PMID 29867805** (*Front Microbiol*, 2018; human/rat gut genomic stability).

**Unindexed 2024–2026 PubMed Records (Excluded from `new_pmids`)**
The other 7 records returned for 2024–2026 are non-human or food-science studies and therefore are not added to the human atlas `new_pmids`:
- **PMID 43018921** (*Probiotics Antimicrob Proteins*, Nov 2026): guinea pig melanosis coli model (P-8 and LA85).
- **PMID 41570899** (*J Dairy Sci*, Mar 2026): cofermented milk metabolomics (*L. plantarum* P-8 + *L. paracasei* ProSci-92).
- **PMID 40445295** (*Probiotics Antimicrob Proteins*, Jan 2026): Yellow River carp aquaculture study.
- **PMID 39595387** (*Animals (Basel)*, Nov 2024): oxidatively stressed piglets.
- **PMID 38982403** (*BMC Microbiol*, Jul 2024): neonatal piglet spraying trial.
- **PMID 38613088** (*Nutrients*, Apr 2024): mouse DSS-induced colitis microcapsule model.
- **PMID 38169289** (*Microbiol Spectr*, Feb 2024): veterinary RCT in 90 weaned piglets.

**Safety Alerts & Strain Disambiguation**
- A targeted PubMed safety query (bacteremia, sepsis, endocarditis, adverse event, case report, safety) for P-8/P8 returned **0 records**. Web review found no FDA warnings or EFSA safety alerts specific to *L. plantarum* P8; species *Lactiplantibacillus plantarum* holds EFSA QPS status (standard probiotic precautions still apply in severely immunocompromised or critically ill individuals).
- *Disambiguation*: LISCure Biosciences' investigational **LB-P8** (Phase 2 PSC trial NCT06699121) is *Leuconostoc citreum* isolated from kimchi, not *L. plantarum* P8. Likewise, **PMID 40371169** (*Data Brief*, Jun 2025) describes an isolate labeled `LP8` without verified equivalence to strain P-8.

**Conclusion**: No new human RCT, meta-analysis, or safety signal warrants changing **Tier 3** or updating the current atlas entry. Verdict: **CONFIRMED** (`new_pmids: []`).

```json
{
  "new_pmids": []
}
```