<!-- task_key=evidence_refresh:otc:aloe_sterols_standardized_plant_sterols:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Watch Scope & Live PubMed Verification

Because the pre-fetched 2024–2026 PubMed payload returned HTTP 429, live NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`) queries were executed across 2024–2027 (plus 2022–2027 backstops) for `aloe sterol(s)`, `aloe vera gel powder`, `lophenol`/`cycloartanol`, oral skin-aging RCTs/meta-analyses, general phytosterol cardiometabolic meta-analyses, and *Aloe*/hydroxyanthracene regulatory safety reviews. All 8 existing `current_pmids` were re-verified.

### Key Findings (2024–2026)

1. **No new human RCTs of oral Aloe sterols:** A targeted 2024–2027 PubMed search for `aloe sterol(s)` / `aloe-derived sterols` / `aloe vera gel powder` (and `lophenol`/`cycloartanol` with `aloe`) returned only 1 unrelated formulation hit (PMID `42684082`, mandarin peel bioactives). Broadening to 2022–2027 skin RCTs and meta-analyses identified topical combination/cream trials (e.g., PMID `42751070`, `42340432`) and an analytical validation paper quantifying five *Aloe* sterols in gel powder/extract with 1-year capsule stability (PMID `35273905`, 2022, *MethodsX*), but **no new oral *Aloe* sterol clinical trials or PubMed-indexed skin-aging meta-analyses**. Thus, the existing Japanese 12-week double-blind RCT cluster (`32515040`, `28088806`, `27877061`), dermal fibroblast/human study (`25759593`), and Zucker diabetic fatty rat study (`22352711`) remain the core evidence base.
2. **Standardization & EU hydroxyanthracene (HAD) surveillance (safety context):** No new safety alert specifically implicating purified, HAD-free *Aloe* sterol fractions was found. However, three 2024–2026 publications reinforce the existing toxicological framing (`22260137`, `33221425`):
   - **Comprehensive *Aloe vera* review (`42680334`, 2026 Oct, *Food Res Int*):** Reaffirms that clinical translation remains limited by extract standardization challenges, quality variability, and anthraquinone (aloin/emodin/aloe-emodin) toxicity/genotoxicity risks in aloe latex.
   - **Italian market surveillance (`40238473`, 2025 Mar, *Foods*):** Among 43 botanical samples (LOQ 0.5 mg/kg), 33% had detectable HADs—highest in solid laxative-herb supplements (aloin A+B up to 1352.9 mg/kg; aloe-emodin 213.4 mg/kg; emodin 259.7 mg/kg)—whereas most aloe beverage samples were below LOQ.
   - **Belgian market surveillance (`39728763`, 2024 Nov, *Toxins*):** LC-MS/MS testing of 16 HADs in 24 commercial supplements/infusions found that despite reductions in aloin and danthron, more than half still exceeded suggested maximum tolerated levels for aloe-emodin and emodin.
3. **General phytosterol class context (`42947265`, 2026 Jul, *BMC Nutr*):** Alongside the existing LDL-lowering plant sterol/stanol meta-analysis (`24780090`), a new dose-response meta-analysis of 10 RCTs (14 effect sizes; n = 1,278) found no statistically significant effect of phytosterol supplementation on endothelial function: FMD MD −0.05% (95% CI −0.61 to 0.51; P = 0.857; 6 studies, n = 802) or VCAM-1 SMD −0.16 (95% CI −0.34 to 0.03; P = 0.098; 4 studies, n = 476), with no dose or duration relationship (all P > 0.3). Note this reflects gram-scale general phytosterols rather than microgram-scale *Aloe* sterols.

### Tier Decision

**CONFIRMED — Tier 3.** Existing human evidence remains limited to small, short-duration (12-week) oral trials with modest surrogate skin endpoints and no new independent replication or hard clinical/longevity outcomes in 2024–2026. The four verified 2024–2026 PMIDs (`42680334`, `40238473`, `39728763`, `42947265`) strengthen standardization, HAD-contamination vigilance, and phytosterol-class nuance without justifying a tier change.

```json
{
  "new_pmids": [
    "42680334",
    "40238473",
    "39728763",
    "42947265"
  ]
}
```