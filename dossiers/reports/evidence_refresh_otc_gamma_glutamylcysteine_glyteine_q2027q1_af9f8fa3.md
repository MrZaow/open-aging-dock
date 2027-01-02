<!-- task_key=evidence_refresh:otc:gamma_glutamylcysteine_glyteine:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Watch Summary (`evidence_refresh`, Jan 2027)

**Verdict: `CONFIRMED` (Tier 3 retained)**

Because the pre-fetched PubMed call returned `HTTP Error 429`, rate-limited live queries were run against NCBI PubMed E-utilities (`esearch`, `esummary`, `efetch`) covering 2024-01-01 onward (71 broad hits; 28 Greek-gamma/supplementation-filtered hits; 5 RCT/review/meta-analysis-filtered hits), alongside ClinicalTrials.gov API v2 verification and web screening for FDA/EFSA safety actions.

#### 1. Human Clinical Evidence Check
- **No new standalone γ-glutamylcysteine (Glyteine) human RCTs, systematic reviews, or meta-analyses** were published between 2024 and January 2027.
- Already-indexed human records remain the core clinical basis:
  - **PMID 28131081** (*Redox Biol*, Apr 2017): Randomized human pilot study testing single oral doses (2 g and 4 g) of γ-GC on lymphocyte GSH in healthy non-fasting adults.
  - **PMID 39333704** (*Sci Rep*, Sep 2024): Randomized, placebo-controlled, double-blind trial (n=90, ages 30–59) evaluating HITHION YH-15 Torula yeast extract containing *mixed* cysteine peptides (GSH, GSSG, γ-Glu-Cys, Cys-Gly), not isolated Glyteine.
  - **PMID 42593278** (*J Alzheimers Dis*, Oct 2026): Editorial (no new trial data) advocating investigation of GGC for brain GSH enrichment in MCI/AD.

#### 2. Newly Verified PubMed Records (`new_pmids`)
Four peer-reviewed PubMed records not in `current_pmids` are flagged for tracking:
- **PMID 42197099** (*Nutrients*, May 2026, Review): Concludes that targeted GSH precursors (citing glycine and γ-glutamylcysteine) and Nrf2 activators yield more robust increases in human GSH than direct GSH supplementation, supporting aging/longevity context without new RCT effect sizes.
- **PMID 39810384** (*ACS Chem Neurosci*, Feb 2025, Review): Proposes oral GGC alongside lecanemab in early AD/MCI based on MRS evidence of hippocampal GSH depletion; hypothesis/review only.
- **PMID 40312198** (*Neurochem Int*, Jul 2025, Published Erratum): Corrigendum linked to existing atlas **PMID 33276023** (*Neurochem Int* 2021;144:104931, murine AD model). Flagged for record hygiene; no retraction notice found.
- **PMID 40298904** (*Adv Sci (Weinh)*, Aug 2025, Preclinical): Demonstrates exogenous γGC (free and microparticle-encapsulated) restores GSH and reduces macrophage ferroptosis in DSS-induced colitis in mice—reinforcing preclinical breadth rather than clinical efficacy.

#### 3. Safety & Regulatory Watch (2024–2026)
- No direct FDA safety alerts, bans, recalls, or EFSA novel food opinions specifically targeting oral γ-glutamylcysteine or Glyteine were identified.
- Distinct adjacent notices: FDA/CDC Aug–Oct 2026 endotoxin safety alerts and recalls concerned *compounded injectable glutathione*, not oral γ-GC supplements; EFSA's 2025–2026 Novel Food assessment concerned *S-acetyl glutathione*, a different derivative.

#### 4. Ongoing Human Trials to Monitor (No Posted Results Yet)
- **NCT07064005** (Phase 1, `RECRUITING`, started 2026-03-23, est. primary completion 2027-09, est. n=12): Oral GGC supplementation for brain GSH enrichment in Parkinson's disease.
- **NCT07583251** (Phase 1, `ACTIVE_NOT_RECRUITING`, started 2026-08-04, est. primary completion 2027-01, est. n=9): Safety and tolerability of oral GGC in mild cognitive impairment (MCI).

#### Conclusion
Tier 3 remains appropriately calibrated pending clinical readouts from the 2026–2027 Phase 1 trials and adequately powered standalone human RCTs on hard or validated aging/clinical endpoints.

```json
{
  "new_pmids": [
    "42197099",
    "39810384",
    "40312198",
    "40298904"
  ]
}
```