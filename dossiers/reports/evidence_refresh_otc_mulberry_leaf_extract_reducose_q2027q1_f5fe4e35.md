<!-- task_key=evidence_refresh:otc:mulberry_leaf_extract_reducose:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 2)

A 90-day PubMed watch and live verification via NCBI E-utilities (`esearch`, `esummary`, `efetch`) confirmed that **Mulberry Leaf Extract (Reducose®)** remains appropriately placed at **Tier 2**. No new standalone Reducose® or mulberry leaf extract (MLE) monotherapy trial with hard clinical outcomes was identified, and no new human hepatotoxicity, drug-induced liver injury (DILI), anaphylaxis, or serious safety alerts were indexed on PubMed for 2024–2026.

#### New Human RCT Evidence (All Multi-Ingredient Blends)
Four newly verified human randomized controlled trials (not in `current_pmids`) are directionally consistent with postprandial glycemic attenuation, though each tests a **multi-ingredient formulation** without single-agent comparator arms:

- **PMID 42738972** (*Nutrients*, 2026 Aug 27; `10.3390/nu18172801`): 12-week double-blind placebo-controlled RCT in Greek adults with obesity (n=93 randomized: 46 active, 47 placebo). Fixed-dose combination of berberine (1,000 mg/day), white MLE (400 mg/day standardized to 5% 1-deoxynojirimycin), and chromium picolinate (0.644 mg/day) improved the OGTT-derived Matsuda insulin sensitivity index (+28% vs placebo; adjusted GMR 1.28, 95% CI 1.14–1.44), BMI (−1.24 kg/m², 95% CI −2.15 to −0.33), BIA-derived total fat mass (−2.35 kg), and visceral fat rating (−0.92). Because berberine and chromium were co-administered without monotherapy arms, MLE's individual contribution cannot be isolated.
- **PMID 40419093** (*J Nutr*, 2025 Jul; `10.1016/j.tjnut.2025.05.036`; NCT05570435): Open-label, 2-arm randomized crossover RCT in healthy Chinese adults >45 y (n=31 enrolled, 28 analyzed). Milk powder fortified with MLE, vegetable oil, and inulin vs skimmed milk did **not** significantly alter the primary outcome (glucose iAUC 0–180 min), but reduced early glucose iAUC 0–60 min (−25%), insulin iAUC 0–60 min (−22%) and 0–120 min (−16%), C-peptide iAUC 0–60 min (−18%) and 0–120 min (−11%), and GIP.
- **PMID 40072601** (*Eur J Nutr*, 2025 Mar 12; `10.1007/s00394-025-03643-8`; NCT05372900): Double-blind randomized crossover RCT in adults aged 25–50 with sleep-initiation complaints (n=43 enrolled, 42 ITT; 14-day phases, 28-day washout). An evening blend of MLE (750 mg), whey protein (120 mg tryptophan), zinc (1.35 mg), magnesium (12.6 mg), and vitamins B3/B6 reduced 1-hour postprandial glucose iAUC (−21%, p<0.001) and iCmax (−16%, p<0.001), alongside modest reductions in actigraphy sleep-onset latency (−3.82 min, p=0.026; self-report −3.09 min, p=0.048) and improved morning mood/sleepiness ratings.
- **PMID 39064681** (*Nutrients*, 2024 Jul 11; `10.3390/nu16142237`): Single-blind randomized placebo-controlled crossover trial in healthy adults (n=116 enrolled, 85 completed). *Malus domestica* peel + *Morus alba* leaf extract (GLUBLOC™) before a 75 g sucrose drink or 300 g tomato rice meal lowered glucose iAUC 0–120 min by 43.36% and 20.26%, respectively (0–60 min: 49.78% and 41.13%).

#### Excluded Pre-Fetched / Background Records
The remaining pre-fetched entries are preclinical, food-processing, veterinary, or broad review papers rather than human RCTs: **42731429** (fermentation), **41645603** (diet-induced obesity preclinical model), **41418633** (digestive cancer review), **40876782** (tau/neuroinflammation preclinical), and **39018653** (laying hens). Existing anchor citations remain current, including **38892603** (Oxford Brookes Reducose® monotherapy crossover RCT), **40943306** (2025 meta-analysis of 15 RCTs, n=1,202, showing metabolic/inflammatory improvements with AST improved and ALT unchanged), and **38837228** (90-day rat NOAEL 2,550 mg/kg bw/day).

#### Safety & Regulatory Note
Targeted PubMed queries (2024–2027) for hepatotoxicity, DILI, adverse events, anaphylaxis, and drug interactions found **zero** new human safety-signal case reports; liver-related hits were preclinical hepatoprotection models. Note that external web search (EFSA/FDA bulletins) returned HTTP 429 during this run, so regulatory monitoring relied solely on PubMed-indexed literature.

#### Rationale Against Tier Change
None of the 2024–2026 trials isolate Reducose®/MLE monotherapy or evaluate hard cardiometabolic/longevity endpoints, so upgrading to Tier 1 is unsupported; conversely, consistency of glycemic effects and absence of human safety signals support maintaining **Tier 2**.

```json
{
  "new_pmids": [
    "42738972",
    "40419093",
    "40072601",
    "39064681"
  ]
}
```