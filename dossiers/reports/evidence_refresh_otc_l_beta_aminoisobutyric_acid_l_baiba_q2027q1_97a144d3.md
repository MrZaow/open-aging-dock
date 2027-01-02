<!-- task_key=evidence_refresh:otc:l_beta_aminoisobutyric_acid_l_baiba:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Scope & Search Coverage (Q1 2027 Watch)
Because the pre-fetched PubMed arrays were empty (likely due to the full compound string missing synonym hits), live NCBI PubMed queries (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) were executed on 2027-01-02 using synonyms (`"L-BAIBA"`, `"BAIBA"`, `"beta-aminoisobutyric acid"`, `"3-aminoisobutyric acid"`, `"MitoBurn"`, `"L-beta-aminoisobutyric"`) covering 2024–2027, plus all-years interventional queries and a retraction/toxicity/adverse-event filter. All 8 `current_pmids` were also re-verified live. A targeted web search checked for FDA/EFSA safety alerts or newly published human clinical trial results.

### Existing Baseline Check (`current_tier: 3`)
Both landmark 2026 papers are already indexed in `current_pmids`:
- **PMID 42271377** (*Nutr J*, 2026 Jun 10 — double-blind RCT, 56 days, n=37: PLA n=12, 500 mg/day L-BAIBA MitoBurn n=13, 500 mg/day L-BAIBA + 40 mg grains of paradise n=12 during calorie restriction and exercise): No statistically significant group × time interactions (`p > 0.05`) for body mass, resting metabolic rate, DXA fat mass, DXA fat-free mass, % body fat, resting HR, SBP/DBP, glucose, lipids, or energy/focus/appetite VAS. Only **hunger VAS** differed significantly (`p = 0.011`), lower for L-BAIBA vs placebo at days 14, 28, and 56.
- **PMID 42613329** (*Nat Commun*, 2026 Aug 18): Demonstrates L-BAIBA mediates exercise performance and skeletal muscle adaptation via a PGC1α–BAIBA–PPARδ axis in mice, regulates human myotube fiber-type/differentiation markers via MRGPRD, and correlates with aerobic fitness in humans.
- Earlier baseline studies confirm oral absorption kinetics (PMID 36184601, n=12 crossover, 250–1,500 mg) and a 90-day rat NOAEL of 900 mg/kg/day (PMID 35549583).

### Newly Verified PubMed Findings (2024–2026, not in `current_pmids`)
No new human RCTs, meta-analyses, retractions involving L-BAIBA supplementation, or human safety alerts were found beyond PMID 42271377. (A 2022 vascular-remodeling paper, PMID 36694438, was marked retracted, unrelated to clinical supplementation.) Four informative preclinical/review records merit addition to the reference set:
1. **PMID 41045489** (*Aging (Albany NY)*, 2025 Oct 1; Vallejo JA): Middle-aged male mice given L-BAIBA (100 mg/kg/day) plus voluntary wheel running for 3 months improved soleus mass, force, type I fibers, and trabecular bone properties while reducing marrow adiposity. **Safety/efficacy nuance:** conscious ECG showed slightly prolonged QTc (`p < 0.05`) in VWR+L-BAIBA vs control, and EDL fatigue-resistance gains seen with VWR alone were absent in the combined group.
2. **PMID 41997406** (*Eur J Pharmacol*, 2026 May 10; Begriche K): Narrative review summarizing 75 years of BAIBA biology, signaling axes (AMPK, PKA, PGC-1, PPARα/δ), metabolic/cytoprotective preclinical data, and translational status.
3. **PMID 40789518** (*J Sport Health Sci*, 2025 Aug 9; Huang ZW): Exercise-induced muscle L-BAIBA suppressed osteoclastogenesis in ovariectomized mice and cultured human PBMCs.
4. **PMID 38810919** (*Biochim Biophys Acta Mol Basis Dis*, 2024 Aug; Tu C): **Preclinical caution signal:** chronic BAIBA loading exacerbated hyperalgesia in ovariectomized mice and induced hyperalgesia in intact female mice via MrgprD/DRG neuron signaling.

Additional verified mechanistic context (not added to `new_pmids` due to the 4-PMID cap): osteocyte Fgf23/phosphate regulation via MRGPRD (PMID 38935499, *Cell Rep* 2024), intervertebral disc ECM/PANoptosis protection (PMID 39511429, *Exp Mol Med* 2024), and endothelial PGC-1β anti-inflammatory signaling (PMID 41565295, *J Atheroscler Thromb* 2026).

### Regulatory & Safety Assessment
No FDA recalls, safety warnings, or EFSA adverse safety alerts specific to L-BAIBA were identified. Given null body-composition/RMR/cardiometabolic efficacy in the only 56-day human RCT (PMID 42271377) and emerging preclinical mechanistic cautions (QTc prolongation in mice, MRGPRD-mediated hyperalgesia, Fgf23 signaling), **Tier 3 remains fully appropriate** pending larger, longer human RCTs monitoring ECG, pain sensitivity, and phosphate/FGF23 markers.

```json
{
  "new_pmids": [
    "41045489",
    "41997406",
    "40789518",
    "38810919"
  ]
}
```