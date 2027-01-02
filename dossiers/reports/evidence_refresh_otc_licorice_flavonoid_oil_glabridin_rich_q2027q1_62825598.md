<!-- task_key=evidence_refresh:otc:licorice_flavonoid_oil_glabridin_rich:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

Live verification against NCBI PubMed (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`), Europe PMC, and ClinicalTrials.gov (through Jan 2027; pre-fetch had returned HTTP 429) identified **no new direct human RCTs, meta-analyses, or human hepatotoxicity/DILI case reports** for standardized licorice flavonoid oil (LFO / Glavonoid) in 2024–2026. PubMed still indexes 22 total LFO/Glavonoid records, with the latest direct human trial remaining PMID `32162239` (2021, *Aging Clin Exp Res*; 300 mg/d × 16 wk in 73 women aged 59–85), and ClinicalTrials.gov returned 0 studies matching `"licorice flavonoid oil" OR glabridin OR glavonoid`. Existing Tier 3 evidence (`32162239`, `27643690`, `24345587`, `21310080`, `29433679`, `17634165`, `18448224`, `25765239`) therefore remains accurate and unchanged.

### Newly Verified PubMed Records Added to `new_pmids` (2024–2026)

1. **PMID `42771606`** (2026, *PLoS One* 21(9):e0358710; Åstrand et al.) — Secondary analysis of a 2×2 randomized crossover trial (n=28 healthy young adults, 2-wk alternating periods) quantifying glabridin (0.25 ± 0.14 µg/mg) in whole liquorice confectionary. No effects on HbA1c, glucose, lipids, calcium, or PTH; hsCRP rose less vs control (+32.5% vs +311.5%, p=0.045). Authors conclude glabridin metabolic benefits are unlikely to outweigh glycyrrhizic-acid hypertensive risk in whole liquorice, reinforcing the distinction from deglycyrrhizinated LFO.
2. **PMID `39080737`** (2024, *J Ovarian Res* 17(1):157; Hooshmandi et al.) — Double-blind, placebo-controlled RCT in 66 overweight/obese women with PCOS (1.5 g/d licorice extract + low-calorie diet vs placebo + diet, 8 wk). Reported between-group improvements in body weight, BMI, body fat, TG, TC, LDL-C, HDL-C, FBS, insulin, HOMA-IR, and HOMA-B (p<0.05). Indirect evidence only (whole licorice extract rather than standardized LFO).
3. **PMID `41971075`** (2026, *Front Pharmacol* 17:1795069; Jiang et al.) — Preclinical impurity/QC toxicology study detecting **glabrol** in all 10 commercial licorice extracts tested, correlating with cell and zebrafish toxicity. Seven-day oral gavage in C57BL/6 mice of high-glabrol extract (319.23 µg/g vs 1.54 µg/g) caused low survival, hypoactivity, acute liver and kidney injury, and elevated inflammatory cytokines; AP-1 signaling disruption impaired myofiber organization and osteoclast differentiation in zebrafish.
4. **PMID `39201673`** (2024, *Int J Mol Sci* 25(16); Li et al.) — Preclinical impurity/QC study identifying **glabrene** in industrial glabridin (90–98% purity). In zebrafish larvae, glabrene exhibited lethality (LC10 = 2.8 µM), cartilage malformation, reduced mobility, neural tissue damage, and dysregulated phenylalanine metabolism.

### Additional Contextual & Safety Findings

- **Adjacent human RCT (different matrix/indication):** PMID `39929150` (2025, *Complement Med Res* 32(1):26–36) — Phase III DB-PC RCT (n=200, 28 d) of GutGard® (≥3.5% glabridin, ≥10% total flavonoids, ≤3.0% glycyrrhizin) improved GERD-HRQL (p=0.014), heartburn, and regurgitation; not directly transferable to aging or body-composition claims for LFO.
- **Class-level meta-analysis:** PMID `43092970` (2026, *Nutrients*) — 3-level meta-analysis of 12 RCTs (adults ≥60 y) found polyphenols + exercise slightly reduced body fat vs exercise alone (Hedges' g = 0.19, 95% CI 0.03–0.35, p=0.031) with no added effect on lean mass, physical performance, or inflammatory markers (low to very low certainty).
- **Pre-existing unindexed direct LFO RCT:** PMID `26639849` (2015, *J Nutr Sci Vitaminol (Tokyo)* 61(5):406–416; Mori et al.) assessed acute (600 mg) and 8-day (300 mg/d) LFO on fat oxidation during light exercise in healthy adults; older than the 2024–2026 window and does not alter Tier 3.
- **Safety / regulatory watch:** No new PubMed/Europe PMC human DILI reports, recalls, or regulatory bans surfaced for LFO/glabridin in 2024–2026. The 2024–2026 glabrene and glabrol findings remain preclinical, but warrant tracking contaminant/impurity specs in non-standardized licorice-derived extracts on future refreshes.

```json
{
  "new_pmids": [
    "42771606",
    "39080737",
    "41971075",
    "39201673"
  ]
}
```