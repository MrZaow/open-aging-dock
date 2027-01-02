<!-- task_key=evidence_refresh:otc:bacteriophage_prebiotic_cocktail_preforpro:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Q1 2027 Living-Evidence Refresh — Bacteriophage Prebiotic Cocktail (PreforPro)

**Verdict: `CONFIRMED` (Tier 3 retained)**

#### 1. Search Scope & Verification
A targeted NCBI PubMed watch (2024–2027) covering `PreforPro`, constituent phage identifiers (`LH01-Myoviridae`, `LL5-Siphoviridae`, `LL12-Myoviridae`), bacteriophage–prebiotic/synbiotic combinations, and oral gut phage RCTs/meta-analyses was cross-checked live via `esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`, alongside a regulatory/safety web check (FDA, EFSA, ClinicalTrials.gov).

#### 2. Assessment of Pre-Fetched & Existing Evidence
- **Pre-fetched 2026 review (`PMID: 43030137`, *Nutrients*, Oct 2026 — already indexed):** Reviews precision microbiota modulation in obesity and notes that while early human phage trials can modulate gut microbes and inflammatory markers, no clinical trials evaluating targeted phage therapy for obesity have been published and clinical efficacy remains unestablished.
- **Core PreforPro human trials (unchanged):**
  - **PHAGE Study (`PMID: 30157383`, *J Am Coll Nutr*, 2019; `PMID: 30897686`, *Nutrients*, 2019):** Double-blind, placebo-controlled crossover RCT (43 consented, 32 completed; 15 mg/day for 28 days, 2-week washout). Safe and well-tolerated; reduced fecal *E. coli* without disrupting overall alpha/beta diversity, slightly lowered circulating IL-4, shifted *Eubacterium* upward and *Clostridium perfringens*-like taxa downward, while GI symptom improvements occurred in both treatment and placebo arms.
  - **PHAGE-2 Study (`PMID: 32824480`, *Nutrients*, 2020):** 4-week parallel-arm RCT (n = 68) testing *Bifidobacterium animalis* subsp. *lactis* BL04 ± PreforPro vs placebo. Reported within-group GI inflammation improvement (p = 0.01) and trending colon pain reduction (p = 0.08) with the combination, plus greater increases in *Lactobacillus* and SCFA-producing taxa.
- **Adjacent phage evidence already indexed:** `PMID: 41785880` (*Lancet Microbe*, Apr 2026; SNIPR001 Phase 1 RCT, NCT05277350, n = 36) showed an engineered 4-phage *E. coli*-targeting cocktail was well-tolerated, gut-restricted, cleared by 6 months, and did not disrupt global microbiota diversity, though the day-14 fecal *E. coli* reduction (−0.65 log10 / 78% vs placebo) was not statistically significant (p = 0.811). `PMID: 42419273` (*Cell Host Microbe*, Jul 2026) highlights ongoing delivery barriers, and `PMID: 23102968` (*Virology*, 2012) remains an early oral T4-like coliphage safety benchmark.
- **Unpublished registry watch:** `NCT05590195` (PreforPro for urinary/vaginal health, Lawson Health Research Institute) has no published results posted.

#### 3. Newly Verified PMIDs Added (`new_pmids`)
No new 2024–2026 human RCTs or meta-analyses of PreforPro were found. Four directly relevant PubMed-verified records not yet in `current_pmids` are flagged for enrichment:
- **`42991545`** (*Front Microbiol*, 2026; published erratum `43081046`): Translational review concluding that durable phage–successor–prebiotic ecosystem reprogramming in humans remains unestablished and requires clinical validation.
- **`40505618`** (*Cell Host Microbe*, Jun 2025): Perspective evaluating bacteriophages as candidates for the broader biotics framework, stressing that microbiome shifts alone do not establish causal clinical benefit.
- **`31270204`** (*Microbiol Resour Announc*, Jul 2019): Complete genome sequence of PreforPro component siphophage LL5 (T1-like, ETEC-derived).
- **`31346027`** (*Microbiol Resour Announc*, Jul 2019): Complete genome sequence of PreforPro component myophage LL12 (136-kb, V5-like, ETEC-derived).

*(Context noted but omitted from `new_pmids`: `42165805`, a May 2026 in vitro human colon model study using the non-PreforPro Intesti cocktail showing lower E. coli abundance and productive phage replication.)*

#### 4. Safety & Reference Hygiene
- **Safety alerts:** No FDA or EFSA safety alerts, warning letters, or recalls targeting PreforPro or its component coliphages were identified in 2024–2026. Broad FDA probiotic notices target live bacterial/yeast products in vulnerable hospitalized preterm infants rather than lytic coliphages.
- **Citation hygiene note:** Existing entry `PMID: 33161737` (*Benef Microbes*, 2020) evaluates *Bacillus subtilis* DE111 on blood lipids/endothelial function rather than PreforPro itself; consider verifying relevance during the next editorial pass.

#### 5. Conclusion
Existing **Tier 3** classification accurately reflects the evidence base: acceptable short-term human tolerability and selective target-taxon modulation in small RCTs, without confirmatory Phase 2/3 trials, meta-analyses, or durable host longevity/metabolic endpoints.

```json
{
  "new_pmids": [
    "42991545",
    "40505618",
    "31270204",
    "31346027"
  ]
}
```