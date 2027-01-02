<!-- task_key=evidence_refresh:otc:magnolia_phellodendron_bark_extract_relora:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Watch Summary (Q1 2027, 2024–2026 Window)

Because the pre-fetched PubMed call encountered HTTP 429, live rate-spaced NCBI E-utilities queries (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`) and web surveillance (clinical trials, FDA/EFSA alerts, hepatotoxicity/DILI) were executed for **Magnolia & Phellodendron Bark Extract (Relora)**.

### 1. Anchor Evidence Verification (`current_pmids`)
All eight existing PMIDs were verified live via `esummary.fcgi` and remain the core evidence base:
- **Human trials:** `23924268` (2013, *J Int Soc Sports Nutr* — Relora, cortisol & mood in moderately stressed subjects); `18426577` (2008, *Nutr J* — pilot stress RCT in healthy women); `16454147` (2006, *Altern Ther Health Med* — pilot weight-management RCT); `28932090` (2017, *World J Gastroenterol* — Phase II NAFLD trial of HL tablet).
- **Safety & CYP pharmacology:** `29925102` (2018, *Planta Med* — magnolol/honokiol safety & toxicology); `28271656` (2017, *J Zhejiang Univ Sci B* — *M. officinalis* activity & toxicity); `26133083` (2016, *Drug Dev Ind Pharm* — CYP1A/CYP2C inhibition by magnolol); `32987920` (2020, *Pharmaceutics* — quasi-irreversible CYP2D6 inhibition by berberine).

### 2. New Human RCTs, Meta-Analyses & Regulatory Alerts (2024–2026)
- **Human RCTs / meta-analyses:** None found for oral Relora or combined *Magnolia officinalis* + *Phellodendron amurense* bark extracts in 2024–2026. (Note: `41667401`, *RNA Biol* 2026, was an unrelated acronym collision; `40280771`, *J Cosmet Dermatol* 2025, evaluated a topical cosmetic TriHex antiaging regimen, not oral Relora.)
- **Regulatory / DILI alerts:** No FDA or EFSA safety alerts, recalls, bans, or new human hepatotoxicity/DILI alerts were identified for Relora, *M. officinalis*, or *P. amurense* during 2024–2026.

### 3. Verified 2024–2026 Additions (`new_pmids`)
- **PMID `42392381`** (2026 Aug, *Toxicology Letters*): Whole-cell patch-clamp study showing *in vitro* hERG channel blockade by magnolol (IC50 5.2 ± 0.3 µM) and honokiol (IC50 4.7 ± 0.5 µM), preferential open/inactivated-state binding (reduced by S631A mutation), and an additive interaction between the two neolignans. This is a preclinical mechanistic safety signal with no human QT/arrhythmia alerts identified; it supports monitoring caution alongside QT-prolonging drugs or CYP inhibitors rather than a tier change.
- **PMID `40751788`** (2025 Sep, *Journal of Natural Medicines*): Analytical evaluation of 128 Kampo extracts newly confirming WADA-prohibited higenamine and its precursor coclaurine in *Magnolia* bark, and coclaurine in *Phellodendron* bark (coclaurine metabolized to higenamine in mice and human liver microsomes). Important inadvertent-doping watchpoint for tested athletes, though observed in Kampo crude-drug extracts rather than tested in standardized Relora.
- **PMID `38955265`** (2024 Aug, *Ageing Research Reviews*): Systematic review of preclinical (*in vivo*/*in vitro*) Alzheimer's disease studies on *M. officinalis* neolignans (honokiol, magnolol, 4-O-methylhonokiol, obovatol). Explicitly concludes pharmacokinetics, safety, and human clinical efficacy require future clinical trials.

### 4. Additional Background Context (Not Added to `new_pmids`)
- **PMID `36668872`** (2023 Jan, *Toxins*): Reported greater *in vitro* cytotoxicity, γ-H2AX genotoxicity, and TA98 (+S9) Ames mutagenicity for *Aristolochia baetica* + *Magnolia officinalis* combination extracts (historical Belgian slimming-pill context), not isolated standardized Relora.
- Preclinical 2026 studies (`43114553`, `43011056`) evaluated magnolol in cholestatic and high-fat diet liver-injury models (hepatoprotective direction, animal/preclinical only).

### 5. Tier Decision
**CONFIRMED at Tier 3.** Existing short-term human RCTs remain unchallenged and unexpanded in 2024–2026, and no clinical safety alerts warrant revising the tier or core verdict. The three verified 2024–2026 PMIDs (`42392381`, `40751788`, `38955265`) strengthen cardiovascular, anti-doping, and preclinical scope tracking.

```json
{
  "new_pmids": [
    "42392381",
    "40751788",
    "38955265"
  ]
}
```