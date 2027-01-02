<!-- task_key=evidence_refresh:otc:black_soy_peptide:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Summary — Black Soy Peptide (`black_soy_peptide`, OTC, Tier 3)

**Verdict: CONFIRMED (Tier 3 retained)**  
The pre-fetched 2024–2026 PubMed feed returned no entries. To verify completeness across naming variants (`black soy peptide(s)`, `black soybean peptide(s)`, and `black soy/soybean` peptide/hydrolysate clinical and safety queries), live NCBI PubMed E-utilities searches (`esearch`, `esummary`, `efetch`) were executed on 2027-01-02. No new human randomized controlled trials, BSP-specific meta-analyses, or clinical safety alerts were found since 2013.

#### 1. Existing Human Evidence Base (Unchanged)
All human BSP clinical studies in PubMed are already captured in `current_pmids`:
- **PMID 23924691 (2013, *Hypertens Res*)**: 8-week RCT in n = 100 adults with prehypertension or stage I hypertension; 4.5 g/day black soy peptides reduced baseline-adjusted SBP (-9.69 ± 12.37 vs -2.91 ± 13.29 mm Hg; P = 0.015) and improved plasma MDA, SOD activity, and NO vs control.
- **PMID 22739624 (2012, *Food Funct*)**: 12-week double-blind RCT in overweight/obese adults (n = 80 randomized, n = 64 completed; 35 test / 29 placebo); net reductions in body weight and body fat mass exceeded placebo, with within-group drops in leptin (p = 0.047) and fasting insulin.
- **PMID 21091245 (2010, *J Med Food*)**: 12-week double-blind placebo-controlled trial in prediabetes and newly diagnosed T2D; in the subgroup with fasting glucose ≥ 110 mg/dL, 2-hour postload glucose fell (-41.25 ± 13.67 vs +12.42 ± 9.80 mg/dL; two-tailed P = 0.015), fasting glucose showed a non-significant trend (two-tailed P = 0.098), and HbA1c did not significantly improve.
- **PMID 23862058 (2013, *J Obes*)**: Secondary UPLC-Q-TOF-MS metabolomics analysis (n = 34) from the 12-week BSP weight-loss intervention.

Contextual PMIDs (`25623084`, `26996569`, `28675204`, `28168353`) remain background references covering gut peptide absorption, broader soy protein metabolic/blood-pressure effects, and isoflavone supplement considerations.

#### 2. New 2025–2026 BSP Literature (Preclinical Only — Added to `new_pmids`)
Four newly published black soybean peptide studies were verified on PubMed; all are cell or mouse models and do not warrant a tier change:
- **PMID 39961801 (2025 Feb, *J Food Sci*)**: High-salt diet-induced hypertension in C57BL/6J mice; BSP and sprouting BSP (SBSP) attenuated renal/circulating ACE/Ang II activation, preserved NO/ET-1 balance, lowered TNF-α, IFN-γ, and IL-6, and improved fibrosis, renal edema, and cardiomegaly (preventive > interventional; SBSP > BSP).
- **PMID 41315141 (2025 Nov, *Mol Neurobiol*)**: Lead-exposed HT22 hippocampal cells; BSP1/BSP4 (200 µM) raised viability ~35%, lowered ROS up to 40% and MDA 30%, increased SOD 1.8-fold, and attenuated RhoA/ROCK1/2/MAPK signaling.
- **PMID 39643189 (2025 Jan, *Int J Biol Macromol*)**: Lead-exposed HT22 cells; BSP1 downregulated BACE1/APP, inhibited tau phosphorylation, reduced Aβ1-42 and NF-κB cytokines, and activated AMPK/SIRT1 while inhibiting mTOR.
- **PMID 42426921 (2026 Nov, *J Sci Food Agric*)**: α-gliadin p31-43 Caco-2 celiac oxidative-stress model; BSPs upregulated Nrf2/Keap1-mediated GCLC/GCLM antioxidant defenses.

#### 3. Excluded Adjacent / Indirect Papers & Safety Check
- **PMID 41976485 (2026 Apr, *Foods*)**: Meta-analysis of 18 RCTs on *general* soy peptides (not black soy specifically) pooling humans and mice (overall BW WMD = -1.96 g, 95% CI: -3.52 to -0.40; human subgroup WMD = -12.71 g, 95% CI: -30.42 to 5.00). Excluded from `new_pmids` and tier upgrading due to non-specificity, mixed-species pooling, a null-spanning human CI, and gram-scale reporting.
- **Non-peptide black soybean trials**: PMID `42626912` (2026 Sep, dry eye RCT), PMID `40501501` (2025 Jun, sleep quality RCT), and PMID `32927677` (2020 Sep, whole-soybean vascular crossover, n = 22) used polyphenol/seed-coat extracts or whole black soybean rather than isolated peptides.
- **Safety**: No PubMed-indexed adverse-event reports, toxicity alerts, or new safety signals specific to BSP were identified in 2024–2026 (soy allergenicity and isoflavone background from `28168353` still apply). Limitation: external web search was rate-limited (HTTP 429) during this run, so non-PubMed FDA/EFSA web bulletins were not independently polled.

#### Conclusion
Because no new human RCTs, replication trials, or BSP-specific safety alerts have appeared since 2013, **Tier 3 remains appropriate**. Keep existing human-efficacy claims scoped strictly to small short-term cardiometabolic RCTs pending independent replication.

```json
{
  "new_pmids": [
    "39961801",
    "41315141",
    "39643189",
    "42426921"
  ]
}
```