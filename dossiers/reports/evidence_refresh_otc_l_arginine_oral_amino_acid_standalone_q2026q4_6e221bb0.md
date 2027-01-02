<!-- task_key=evidence_refresh:otc:l_arginine_oral_amino_acid_standalone:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

A 90-day PubMed watch and targeted 2025–2026 search (NCBI E-utilities `esummary`/`efetch` plus web check for FDA/EFSA alerts) confirm that **Tier 3** remains appropriate for standalone oral L-arginine (OTC). New 2026 publications refine short-term surrogate and symptomatic evidence while reinforcing existing cautions against chronic high-dose use in advanced cardiovascular disease and older adults; no new human trial demonstrates hard-endpoint longevity or mortality benefit, and no new FDA or EFSA human-supplement safety alert emerged.

### Comparison Against Existing Evidence Base
The current Atlas profile already captures:
- **BP meta-analyses**: `22137067` (2011, 11 RCTs, n=387, SBP −5.39 / DBP −2.66 mmHg), `34967840` (2022, 22 RCTs, SBP −6.40 / DBP −2.64 mmHg; null >9 g/d, >24 d, or in obesity), and `42520885` (Oct 2026, 5 ABPM RCTs, n=202, 24h SBP −4.23 / DBP −3.04 mmHg).
- **Mortality warning**: `16391217` (VINTAGE MI, 2006, 9 g/d post-STEMI for 6 months, 6 deaths vs 0 placebo, P=.01; stopped early).
- **Oral PK**: `10215749` (~20% oral bioavailability at 10 g) and `9918901` (chronic 14–21 g/d PK).

### Newly Verified 2026 PMIDs Added (`new_pmids`)
- **PMID 43115272** (2026, *Front Cardiovasc Med*, systematic review & meta-analysis; 8 RCTs, n=286): Oral L-arginine combined with exercise vs exercise alone significantly reduced acute post-exercise DBP (WMD −3.24 mmHg, 95% CI [−4.16, −2.32], P<0.00001) but had no significant effect on acute post-exercise SBP (MD −2.78 mmHg, P=0.22). Two highly heterogeneous long-term RCTs suggested post-exercise reductions in SBP (−4.62 mmHg, P=0.03) and DBP (−2.75 mmHg, P=0.04).
- **PMID 42942946** (Oct 2026, *Nutrients*, DB-PC-RCT; n=120 randomized, 119 analyzed, 8 weeks, ages 30–59): 6 g/d (but not 3 g/d) reduced Fatigue Severity Scale vs placebo (−6.41 vs −2.23, Holm-adjusted p=0.024) and lowered total lactate AUC (Holm p=0.041) and 15-min recovery lactate (Holm p=0.002), with no serious adverse events; however, resting plasma nitrite was unchanged and mean FSS remained above the ≥27 enrollment threshold.
- **PMID 42534924** (2026, *Front Aging*, review): Synthesizes the "Janus face" of L-arginine in cardiovascular aging, noting that short-term endothelial gains have not translated into hard endpoints and advising caution or avoidance of chronic supplementation in advanced CVD and aged populations given adverse RCT signals.
- **PMID 42533453** (Jun 2026, *J Physiol Pharmacol*, DB-PC-RCT; n=87, 6 g/d, 2 months): In atherosclerotic lower limb ischemia, L-arginine lowered asymmetric dimethylarginine (ADMA) in hypercholesterolemia (30 and 60 d, P<0.05) and mixed hyperlipidemia (60 d, P<0.05), but not isolated hypertriglyceridemia; homocysteine was unchanged.

### Other Screened 2026 Records (Not Added to Core Set)
- **PMID 42621366** (Jul 2026, *Cureus*, pilot RCT; n=38 randomized, 35 completers, ≥60 y, CAD excluded, 6.4 g/d × 30 d): More participants achieved ACE-III >82 vs placebo (37.5% vs 5.3%, p=0.032), with 3 withdrawals in the L-arginine arm (thyroid dysfunction, nausea/diarrhea, bitter taste) vs 0 placebo (p=0.353). Small single-center pilot requiring larger replication.
- **PMID 43195917** (2026, *Front Immunol*, narrative review): Notes strongest evidence for selected vascular/exercise endpoints with L-citrulline/L-arginine and limited direct gut-immune/microbiota evidence.
- **PMID 42783813** (Sep 2026, *Metabolites*, acute crossover, n=18 men): 6 g L-arginine ± creatine; no LA×CR interaction survived Holm correction (pHolm ≥ 0.104).
- **PMID 43147586** (Dec 2026, *JAMA Pediatr*, meta-analysis, n=541): Adjunctive L-arginine shortened pediatric sickle cell vaso-occlusive episode resolution (−14.25 h) and hospital stay (−1.21 d) — off-scope acute pediatric inpatient setting.
- Preclinical/irrelevant hits excluded (`43265280`, `43258722`, `43247338`, `43230383`, `43111016`, and EFSA feed-additive opinion `42063805`).

```json
{
  "new_pmids": [
    "43115272",
    "42942946",
    "42534924",
    "42533453"
  ]
}
```