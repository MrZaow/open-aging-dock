<!-- task_key=evidence_refresh:otc:lemon_balm_phytosome:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

Live NCBI PubMed (`esearch`/`esummary`/`efetch`) surveillance covering 2024–2026 returned **5 total publications** specifically evaluating phospholipid/Phytosome-formulated *Melissa officinalis* (MOP), **all 5 of which are already indexed in `current_pmids`**:

- **Already indexed (core Phytosome corpus):**
  - **PMID 37927585** (2023, *Front Pharmacol*): 3-week double-blind, placebo-controlled, parallel-group RCT (n=100) in healthy adults with emotional distress or poor sleep (PSQI > 5).
  - **PMID 39683592** (2024 Dec 4, *Nutrients*): Prospective, double-blind, placebo-controlled, cross-over trial of MOP. Reduced ISI vs placebo (-2.9 points; 6.8 ± 4.1 vs 9.7 ± 3.7, p = 0.003), increased SWS (+15%), lowered REM (-10%), and improved subjective sleep quality (87% vs 30%, p = 0.0003), with no significant changes in anxiety or physical activity.
  - **PMID 41777239** (2026, *Food Nutr Res*): Open-label dose-comparison study (n=32, 200 vs 400 mg/day MOP, 3 weeks). PSQI improved (p < 0.0001; -30% at 400 mg vs -15% at 200 mg, p < 0.05), alongside 400 mg reductions in depression (-26%), anxiety (-18%), stress (-22%, all p < 0.001), WEMWBS (+15%), and QoL (+33%). Routine liver/renal blood biochemistry showed no significant changes and no adverse effects were reported; authors explicitly note future placebo-controlled trials are warranted.
  - **PMID 42232738** (2026, *Food Nutr Res*): Secondary subgroup analysis (n=12, 400 mg/day, 3 weeks) reporting progressive salivary cortisol reduction (p < 0.001) correlating with sleep/mood scores.
  - **PMID 38545418** (2024, *Front Mol Biosci*): In vitro neuromodulatory characterization.

Because no new *Melissa officinalis* Phytosome RCTs or meta-analyses have appeared beyond `current_pmids`, and the 2026 dose-comparison/cortisol papers remain small/open-label, **Tier 3 remains strictly appropriate**.

### Newly Verified Supporting PMIDs (Added to `new_pmids`)

1. **PMID 39458539** (2024 Oct 18, *Nutrients*): Review of clinical efficacy and tolerability of *M. officinalis* in psychological well-being (GABAergic/cholinergic/serotonergic mechanisms); concludes more robust RCTs are still required.
2. **PMID 38461950** (2024 May, *Food Chem Toxicol*): GLP/OECD toxicological evaluation of aqueous lemon balm extract—negative Tier 1 genotoxicity up to 5000 μg/plate or 5000 μg/mL, and 90-day rat NOAEL ≥ 3046.1 mg/kg/day (males) and 3720.9 mg/kg/day (females) with no adverse clinical, hematological, biochemical, or histopathologic findings.
3. **PMID 41782777** (2026, *Ther Adv Psychopharmacol*): Double-blind RCT (NCT06183372, n=106) of acute 300 mg Zensera™ (non-phytosome *M. officinalis* extract) in moderately stressed young adults. Null on primary overall calmness endpoint; improved hardest executive function trials at 5 h and transient calmness recovery.
4. **PMID 40054227** (2025 May, *Sleep Med*): Scoping review of 51 RCTs of OTC insomnia products (search cutoff Dec 2022); cites lemon balm + fennel among promising combinations, mostly mild side effects.

### Other Screened 2024–2026 Records (Not Added)

- **PMID 41350450** (2026 Feb, *Eur J Clin Nutr*, pre-fetched): Preterm lactation systematic review (10 RCTs) noting low-certainty milk-volume increase (+149 mL, 95% CI 38–260 by day 7) for barley malt **plus** lemon balm. Excluded from `new_pmids` as non-phytosome, multi-ingredient, and outside sleep/stress/longevity scope.
- **PMID 38580720** (2024 Apr 5, *Sci Rep*): Multi-ingredient RCT (L-theanine, lemon balm, valerian, saffron; n=64 randomized, 58 completed); null vs placebo on sleep efficiency (p=0.49), TST (p=0.66), PSQI (p=0.41), and salivary cortisol.
- **PMID 41101745** (2025 Dec, *Complement Ther Med*): Liquid *M. officinalis* extract RCT (n=105, stage 1 hypertension, 4 weeks) showing SBP -8 / DBP -4 mmHg vs control (p < 0.001); non-phytosome, requires independent replication.

### Safety Watch

No active FDA, EFSA/EMA, or NIH LiverTox safety alerts or hepatotoxicity/DILI/HILI signals were identified for *Melissa officinalis* in 2024–2026. Clinical biochemistry in PMID 41777239 and GLP toxicology in PMID 38461950 corroborate good tolerability. One confounded hyperthyroidism case report (PMID 39236697, multi-component traditional Persian medicine regimen including *M. officinalis* tea) adds only historical thyroid caution context.

```json
{
  "new_pmids": [
    "39458539",
    "38461950",
    "41782777",
    "40054227"
  ]
}
```