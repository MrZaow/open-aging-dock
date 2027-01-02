<!-- task_key=evidence_refresh:otc:dealcoholized_red_wine_polyphenols:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day PubMed Watch Summary (checked 2027-01-02)

**Verdict: `CONFIRMED` at Tier 3.** Note: the pre-fetched 2024–2026 list was empty due to British-spelling sensitivity (`dealcoholised` vs `dealcoholized`). Direct NCBI PubMed queries covering both spellings, alcohol-free/non-alcoholic red wine, and red wine polyphenol extracts (2024–2027) returned **21** targeted records plus **8** broader RCT/systematic-review records. No new alcohol-free human RCT, meta-analysis, or regulatory safety alert supersedes the baseline evidence anchored by `41059655` (Nov 2025).

### Baseline Check (Already in Entry)
- **PMID 41059655** (*Drug Alcohol Rev*, Nov 2025): Systematic review and meta-analysis of 36 RCT/crossover trials of dealcoholised red wine (DRW). Versus water, DRW raised serum/plasma antioxidant capacity (*d* = 0.72, 95% CI [0.42, 1.01]) and microbiome diversity (*d* = 0.63, [0.32, 0.93]), though less than alcoholic red wine (*d* = −0.32, [−0.52, −0.11]). No significant differences were found for cardiovascular, immune, liver, metabolic, or inflammatory endpoints; authors flagged small samples, short follow-up, and heterogeneity.
- **PMID 32303823** (*Eur J Nutr*, 2021): Meta-analysis (48 animal, 37 human studies) showing modest SBP reduction (−2.6 mmHg, 95% CI [−4.8, −0.4]; pure resveratrol −3.7 mmHg) and null DBP/FMD effects.
- **Prior human RCTs remain mixed:** positive crossover findings in 67 high-CV-risk men (`22955728`, `22999066`) vs null double-blind RCTs on 24-h/central BP (`22421906`, n=61) and clamp-measured insulin sensitivity (`28643477`, n=29 obese).

### Newly Verified Literature (Not in `current_pmids`)
Four verified PMIDs are proposed for `new_pmids`:
- **PMID 42924874** (*ESC Heart Fail*, Oct 2026 — ex vivo human tissue): In human atrial trabeculae, failing LV slices (n=6 transplant recipients), and preconstricted pulmonary arteries, DRW and isolated polyphenols showed alcohol-independent inotropy (7-day DRW twitch amplitude, *p* = 0.0177) and 80% pulmonary artery relaxation (partially NO-mediated; L-NAME reduced 59% → 28%, *p* < 0.05). Watch ongoing trial **DARE-WINE-PH** (`DRKS00035605`).
- **PMID 42992506** (*Food Funct*, Dec 2026 — cross-sectional, n=50, mean age 69.1 ± 4.3 y): Urinary wine polyphenol metabolites (catechin sulfate, methyl-catechin sulfate, resveratrol derivatives) correlated positively with handgrip strength, muscle mass, and ultrasound quadriceps thickness (mostly women). Hypothesis-generating only; authors call for DRW intervention trials.
- **PMID 42383318** (*Food Funct*, Sep 2026 — double-blind RCT, n=43 overweight adults, 5–6 wk): Reduced-alcohol (not fully alcohol-free) grape-skin-polyphenol-enriched red wine lowered serum ALT (*p* < 0.05) vs control reduced-alcohol wine without raising uric acid or lowering albumin (*p* = 0.03 in control).
- **PMID 26599039** (*Food Funct*, Apr 2016 — randomized crossover, n=10 metabolic syndrome + n=10 healthy, 30 d): Pre-fetched RCT directly testing DRW showing increased fecal *Bifidobacterium*, *Lactobacillus*, *F. prausnitzii*, and *Roseburia* with lower *E. coli* and *E. cloacae* in metabolic syndrome patients.

### Additional Contextual Records & Safety Watch
- **Processing QC — PMID 43029160** (*Molecules*, Oct 2026): Mass-balance analysis showed processed dealcoholized wine retained only 22–30% of starting phenolic constituents after volume reduction (500 → ~100 mL), whereas dry extract kept ~68% of anthocyanins—relevant to OTC standardization caveats.
- **Other pre-fetched RCTs:** `24958563` (2014, n=9, DRW raised *Bifidobacterium*), `23578197` (2013, fecal phenolic metabolites unchanged by ethanol), `23576043` (2013, null LPS differences), `29789130` (2018, n=24 T2D, null SPM differences). Narrative reviews (`40509383`, `40282758`, 2025) reiterate ethanol harms outweigh claimed wine benefits.
- **Safety / regulatory:** No new FDA or EFSA safety alert was identified for ethanol-free DRW polyphenols; regulatory stance against health claims for alcoholic beverages and requirement for causal human data for extracts remain unchanged.

### Tier Rationale
Tier 3 remains justified: short-term antioxidant and microbiome signals are reproducible, but cardiometabolic, hepatic, muscular, and longevity clinical outcomes remain unproven in adequately powered, long-duration, alcohol-free human RCTs.

```json
{
  "new_pmids": [
    "42924874",
    "42992506",
    "42383318",
    "26599039"
  ]
}
```