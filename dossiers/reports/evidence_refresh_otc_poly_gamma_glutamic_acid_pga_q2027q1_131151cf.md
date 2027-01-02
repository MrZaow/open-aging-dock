<!-- task_key=evidence_refresh:otc:poly_gamma_glutamic_acid_pga:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

Because the pre-fetched 2024–2026 PubMed query returned HTTP 429, live NCBI PubMed (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) queries were executed across 2024–2026 (plus an all-time human/RCT/safety screen). Across 83 recent γ-PGA records, 14 broad RCT/safety/regulatory/postprandial records, 18 natto/allergy records, and 20 all-time human/placebo/anaphylaxis hits, **no new standalone human RCTs, meta-analyses, or regulatory safety alerts** were identified beyond `PMID 39398883` (already indexed).

#### 1. Human Clinical Evidence
- **No new 2024–2026 RCTs beyond indexed evidence:** The sole 2024–2026 human RCT found is already-indexed `PMID 39398883` (Oct 2024, *Nutr Res Pract*), a small 4-week parallel study in healthy Korean adults (39 enrolled, 30 completed; 600 mg/day γ-PGA + 100 mg/day vitamin B6 vs placebo) examining urinary extracellular vesicle microbiota profiles. Thus, confounding by vitamin B6 (also present in `PMID 34093972`) and small sample sizes remain major limitations.
- **Unindexed 2013 human RCT added (`PMID 24454502`):** *Evid Based Complement Alternat Med* (2013) reported a single-center, randomized, double-blind, placebo-controlled trial in 99 healthy volunteers receiving oral solutions of 0, 250, or 500 mg γ-PGA every 12 h for 8 weeks (0, 500, or 1,000 mg/day). High-dose γ-PGA (500 mg twice daily) significantly increased ex-vivo peripheral NK cell cytotoxicity against K562 cells versus low-dose and placebo at weeks 4 and 8 (*P* < 0.05). This usefully fills a bibliographic gap alongside `PMID 31220105` (CIN 1 phase II), but relies on a surrogate immune endpoint in healthy volunteers and does not justify upgrading Tier 3.
- **Human glycemic context (`PMID 41599407`):** A Jan 2026 *Molecules* narrative review on fermented plant-based foods and postbiotics concludes human glycemic effects are modest and context-dependent; the clearest signal is early postprandial attenuation with γ-PGA-rich natto (whole-food matrix rather than isolated γ-PGA supplementation).

#### 2. Preclinical & Mechanistic Updates (2024–2026)
- **Slow transit constipation (`PMID 40065004`, Mar 2025, *Sci Rep*):** One-week oral γ-PGA in loperamide-induced constipated mice (high dose 10 g/kg/d) restored fecal water content to 34.23% (1.35× the PEG positive control), reduced colon inflammatory markers (IL-1β, IL-6, caspase-1, TLR2) and AQP3/AQP4/ENaC-β, improved tight junctions (Claudin-1, Occludin, ZO-1), and shifted gut microbiota. Mechanistically supportive of human defecation data (`PMID 36660591`), though supraphysiologic murine dosing prevents tier movement.
- **Other preclinical signals (not added to `new_pmids` cap):** `PMID 41892263` (Mar 2026, *Biology*, n=40 SAMP8 mice, 13 wk) showed γ-PGA (20.5 mg/kg/d) alone and especially combined with Chlorella Growth Factor improved aging scores, cognition, locomotion, and brain 8-OHdG; `PMID 41828594` (Mar 2026, *Int J Mol Sci*, n=24 lambs, 60 d, 1.2 g/d) showed upregulated duodenal calcium transporters and bone microarchitecture changes; `PMID 38290633` (Mar 2024, *Int J Biol Macromol*) showed antidiabetic/insulin-signaling effects in STZ-induced diabetic mice. Molecular-weight engineering was reviewed in `PMID 42246275` (Aug 2026, *Crit Rev Biotechnol*). Most remaining 2024–2026 hits concern hydrogels, wound dressings, drug delivery, fermentation, or agriculture.

#### 3. Safety & Regulatory Check
- **Hypersensitivity reaffirmed (`PMID 42437383`):** A Jun 2026 *Asian Pac J Allergy Immunol* narrative review on nutraceutical/supplement hypersensitivity explicitly notes immediate hypersensitivity reactions, including anaphylaxis, linked to natto (poly[γ-glutamic acid]), reinforcing indexed `PMID 38500076` (surfer/jellyfish-sting sensitization case).
- **Non-oral formulation note:** `PMID 41754900` (Jan 2026, *Pharmaceutics*) noted reduced antibacterial efficacy of cefiderocol and silver nanoparticles with γ-PGA in an in vitro multilayer wound-dressing model (topical context only; not an oral supplement safety alert).
- **No regulatory alert found:** PubMed surveillance showed no new EFSA or FDA safety withdrawal/alert for oral γ-PGA; existing `PMID 32625571` covers monomeric glutamate additives (E 620–E 625). External web search was quota-limited during this run, so verification relied strictly on live NCBI PubMed API records.

#### Conclusion
Evidence for oral γ-PGA remains preliminary, small-scale, frequently co-supplemented, and mostly preclinical for longevity endpoints, with a documented (though rare) IgE-mediated natto/γ-PGA anaphylaxis caveat. **Tier 3 remains appropriate.**

```json
{
  "new_pmids": [
    "24454502",
    "42437383",
    "41599407",
    "40065004"
  ]
}
```