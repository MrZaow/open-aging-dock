<!-- task_key=evidence_refresh:otc:spirulina:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 2 — OTC)

The 90-day PubMed living-evidence review and targeted safety check confirm that **Spirulina (*Arthrospira* / *Limnospira*)** remains appropriately placed at **Tier 2**. No new human RCT, meta-analysis, or regulatory action warrants upgrading it to Tier 1 (lack of hard cardiovascular, aging, or mortality endpoints; modest and heterogeneous surrogate effects) or downgrading it to Tier 3.

### Comparison Against Existing Evidence Base (`current_pmids`)
The current Tier 2 profile already anchors cardiometabolic, inflammatory, hematologic, PK, and contaminant-safety dimensions:
- **Cardiometabolic & BP**: PMID `40953712` (35 RCTs; FBG -5.51 mg/dL, LDL-C -7.69 mg/dL, SBP -3.85 mmHg, DBP -3.09 mmHg, weight -1.78 kg; low-to-high GRADE), PMID `39529406` (SBP -4.41 mmHg, DBP -2.84 mmHg; moderate GRADE, I² > 62%), and PMID `37263369` (lipids).
- **Iron & Inflammation**: PMID `43125631` (already tracked; 12 RCTs, n = 836; hemoglobin WMD +0.385 g/dL, moderate certainty; ferritin null SMD -0.18, very low certainty), PMID `41873104` (8 RCTs; CRP WMD -0.09 mg/L; TNF-α/IL-6 null), and PMID `33908048`.
- **PK & Safety**: PMID `42968249` (n = 6 healthy men, midazolam probe; no significant CYP3A inhibition in vivo) and PMID `42874982` (cyanotoxin contamination review including microcystins and BMAA).

### Newly Verified 2026 Evidence Added (`new_pmids`)
1. **PMID `42321101` (Nov 2026, *Nutr Metab Cardiovasc Dis*) — Null BP/Vascular RCT (Matrix Effect)**: In an 8-week randomized, placebo-controlled trial in overweight/obese adults at high cardiometabolic risk (n = 64 completers, 32/arm; NCT06114563), daily spirulina-enriched yogurt-like dessert (4 g/day) produced **no significant group×time changes** in peripheral/central BP, PWV, or AIx. In vitro testing showed the yogurt-like matrix abolished ACE-inhibitory peptide activity preserved in raw biomass.
2. **PMID `41899062` (Mar 2026, *J Clin Med*) — Exercise-Combined SR/MA**: Across 10 RCTs (9 pooled; 1–6 g/day, 6–12 weeks) in adults with BMI ≥ 25, spirulina plus structured exercise lowered BMI (-1.34 kg/m²), body fat (-3.03%), FBG (-14.47 mg/dL), LDL-C (-12.68 mg/dL), and TG (-9.81 mg/dL), and raised VO2max (+3.25 mL/kg/min) and HDL-C (+4.21 mg/dL). Supplementation-only arms showed smaller and less consistent effects—consistent with a Tier 2 adjunct.
3. **PMID `43114303` (Sep 2026, *BMC Complement Med Ther*) — Allergic Rhinitis NMA**: Across 27 RCTs (n = 1,681) comparing 24 plant-derived actives, spirulina ranked highest on VAS symptom reduction and quality of life (SUCRA = 100%).
4. **PMID `43248317` (2026, *Front Nutr*) — Pediatric Scoping Review**: Mapped 22 studies (10 RCTs, median n = 84); only 7/22 reported nutritional composition, underscoring standardization gaps.

### Other Screened 2026 Studies (Not Added to `new_pmids`)
- **Additional human studies**: PMID `41919083` (*Front Nutr*, pediatric growth MA, 2 pooled studies: null weight SMD -0.526, 95% CI -1.289 to 0.236, p = 0.176, I² = 99%); PMID `41299126` (*Obes Surg*, post-RYGB pilot RCT, n = 30 completers, 2 g/day × 30 days, improved body composition without adverse effects); PMID `41657534` (*Food Sci Nutr*, n = 50 men on methadone, 1 g/day × 12 weeks: anxiety/stress reduced, cognition/craving/depression null).
- **Excluded pre-fetched records**: `43125631` (already tracked), `43095225` (multi-component polyphenol/microbiome diet RCT in PLWH; confounded), `43091399` (pentoxifylline NMA in oral submucous fibrosis; spirulina comparator only, low/very low certainty), `43071007` (toxic-metal narrative review), `43146748` (in vitro silver nanoparticles), and `43094198` (porcine study).

### Safety & Regulatory Watch
No new FDA, EFSA, or ANSES recall or prohibition changing OTC status was identified. Key caveats remain unchanged: third-party testing for microcystins/cyanotoxins, heavy metals, and bacterial contamination (covered by `42874982` and ANSES/FDA guidance), plus caution in autoimmune conditions.

### Tier Justification
- **Why not Tier 1**: Lack of hard clinical endpoints, modest surrogate effect sizes, formulation sensitivity (`42321101`), and smaller standalone vs. exercise-paired effects (`41899062`).
- **Why not Tier 3**: Repeated positive human meta-analyses across lipids, BP (non-yogurt delivery), glucose/CRP, hemoglobin, exercise pairing, and allergic rhinitis.

```json
{
  "new_pmids": [
    "42321101",
    "41899062",
    "43114303",
    "43248317"
  ]
}
```