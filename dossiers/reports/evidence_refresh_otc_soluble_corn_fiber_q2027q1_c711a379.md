<!-- task_key=evidence_refresh:otc:soluble_corn_fiber:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh — Soluble Corn Fiber (SCF) (`otc`, Tier 2)

**Verdict: `CONFIRMED` (Tier 2 unchanged).** No new standalone human RCT, meta-analysis, or regulatory alert warrants upgrading or downgrading the current Tier 2 classification. All major 2025–2026 standalone SCF human studies and the December 2026 meta-analysis are already tracked in `current_pmids`.

#### Already-Tracked Core 2025–2026 Evidence (verified via PubMed)
- **Cardiometabolic meta-analysis (`42829185`, *Diabetes Res Clin Pract*, Dec 2026):** Corn-derived dietary fibers significantly reduced total cholesterol (WMD −7.93 mg/dL, 95% CI −14.00 to −1.86) and LDL-C (WMD −8.82 mg/dL, 95% CI −14.31 to −3.33), with no significant effects on glycemic control, other lipids, anthropometrics, blood pressure, or CRP (all P > 0.05).
- **Bone mass (`41936980`, *Am J Clin Nutr*, Jun 2026; NCT02916862):** 1-year MetA-Bone RCT (n = 177 randomized, 151 completers; 9–14 y with low habitual calcium intake; 12 g/d SCF vs maltodextrin placebo). Whole-body BMC gain was higher in girls only (216.3 ± 138.3 g / 18.8% vs 139.9 ± 84.0 g / 12.9%, adjusted P < 0.05), with similar BMD findings; no benefit in boys or with added calcium (600 mg/d).
- **Cognition & microbiota (`41825740`, *J Nutr*, May 2026; NCT05066425):** 4-week crossover RCT (n = 42 healthy adults, 45–75 y; 18 g/d SCF vs 22 g/d maltodextrin). Improved flanker reaction times (congruent β = −9.8 ms, FDR P = 0.01; incongruent β = −14.2 ms, FDR P = 0.003) and ~4-fold higher *Parabacteroides* abundance (β = 1.44 log, FDR P < 0.001).
- **Combined SCF + fish oil baseline (`40754387`, *Am J Clin Nutr*, Aug 2025; NCT04211766):** 30-day crossover pilot (n = 30 adults, 50–75 y; 33 g/d SCF + 7.7 g/d EPA+DHA vs maltodextrin + corn oil; 60-day washout) altered gut β-diversity (27/73 genera), reduced *Roseburia* / `but` gene abundance without changing fecal butyrate, and inhibited the glucose-insulin receptor-PI3K signaling axis in exfoliated colonocytes.

#### Newly Verified PMIDs Added (`new_pmids`)
- **`43148836` (*Am J Clin Nutr*, Dec 8, 2026; NCT04211766):** Circulating lipidomics/metabolomics analysis from the same SCF+FO crossover RCT (n = 27, ages 50–75 y). 393/790 lipid species and 7/20 lipid classes differed (FDR < 0.05), with lower ceramides (β = −0.259), triglycerides (−0.457), PCs (−0.129), and PEs (−0.116), and higher lactosylceramides (+0.212), sphingomyelins (+0.094), and hexosylceramides (+0.121); 5/166 aqueous metabolites shifted. Cannot isolate SCF from EPA+DHA.
- **`41461276` (*J Nutr*, Feb 2026; NCT04211766):** Same n = 30 SCF+FO crossover pilot paired with mouse/cell experiments. Upregulated intestinal ferroptosis-related gene expression in stool-exfoliated colonocyte mRNA—mechanistic/exploratory colorectal cancer biology rather than clinical outcome or toxicity signal; confounded by fish oil.
- **`40644449` (*Nutr Rev*, Jan 2026; CRD42023395182):** Systematic review of 48 randomized crossover trials on cereal fibers and satiety. Rye and oat showed superior appetite effects, whereas **SCF** (with wheat, barley, and resistant starch) showed only weak effects on appetite sensations and ad libitum energy intake.
- **`41647190` (*Front Allergy*, 2025; NCT03673618):** Double-blind, placebo-controlled pilot in children with asthma (12 g/d SCF, 4–6 wk; 20 enrolled, 15 completers, 83% adherence). Null for asthma symptoms, serum SCFAs, and gut/nasal diversity; trend toward higher *Bifidobacterium* (P = 0.0004, FDR q = 0.073).

#### Additional Screen Context & Safety Watch
- `40937939` (*Vopr Pitan*, 2025): Small regional diet+SCF trial (n = 48 obese adults with dysbiosis, 21 g/d SCF × 28 d) reporting higher *Bifidobacterium* (P = 0.035) and improved stool characteristics; lower methodological weight (culture-based assay, ambiguous English abstract wording on body composition) and excluded from `new_pmids`.
- `41787416` (*Nutr J*, Mar 2026; CRD42023429881): Adjacent-class meta-analysis of 13 RCTs on *resistant dextrin* (not SCF-isolated) showing modest FBG (−0.15 mmol/L, P = 0.049, I² = 77.5%) and HOMA-IR (−0.51, P = 0.02, I² = 25.2%), borderline HbA1c (−0.18%, P = 0.07), and null FBI (P = 0.29). Does not override the null glycemic finding for corn-derived fibers in `42829185`.
- `39413989` (*Contemp Clin Trials*, Dec 2024; NCT02916862): Recruitment-cost report for MetA-Bone only.
- **Safety / regulatory:** No FDA or EFSA safety alerts or recalls targeting SCF were identified for 2025–2026.

**Bottom line:** Evidence continues to support Tier 2 (modest lipid-lowering, calcium/bone support in specific subgroups, laxation, selective gut-microbiota/cognitive signals), while new SCF+FO omics remain exploratory and satiety effects appear weak.

```json
{
  "new_pmids": [
    "43148836",
    "41461276",
    "40644449",
    "41647190"
  ]
}
```