<!-- task_key=evidence_refresh:otc:queen_garnet_plum_anthocyanins:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

Live NCBI PubMed surveillance (2024–2027) confirms that **Tier 3** remains appropriate for **Queen Garnet Plum Anthocyanins** (`queen_garnet_plum_anthocyanins`, OTC). All peer-reviewed human clinical trials specific to Queen Garnet Plum (QGP) through late 2026 are already captured in `current_pmids`, and no new safety, toxicity, or regulatory alerts (FDA/EFSA) were identified.

#### 1. QGP-Specific Human Clinical Evidence (Already Indexed)
- **PMID 40347853** (*Nutr Res*, Jun 2025; `ACTRN12618001184268`): Primary report of an 8-week double-blind RCT in older adults with MCI (N = 42) comparing QGP juice vs low-anthocyanin apricot juice alongside a 6-week group-based memory program. Overall, QGP did **not** yield additional cognitive benefits over the memory program (non-significant CFT-recall interaction trend: p = 0.063, η² = 0.09; Bonferroni pairwise QGP +13.93%, p = 0.007 vs comparator +0.84%, p = 0.855).
- **PMID 43230491** (*Food Funct*, Dec 23, 2026; same trial `ACTRN12618001184268`, N = 42 MCI, mean age 75.76 ± 1.05 y, 250 mL/d for 8 weeks): Biomarker analysis showing a significant TREATMENT × TIME interaction for serum TNF-α (p = 0.028, η² = 0.12) and lower post-treatment TNF-α vs comparator (p = 0.006). Decreases in TNF-α, IL-6, and IL-1β correlated with selected memory/learning scores. This supports an anti-inflammatory mechanistic hypothesis but does not override the null primary cognitive endpoint.
- No additional QGP human RCTs appeared in PubMed for 2024–2026. The two other `"Queen Garnet"` hits are non-clinical: phytochemical/in vitro SH-SY5Y characterization (**PMID 39498635**, *Food Funct*, Nov 2024) and storage-temperature chemistry (**PMID 39407571**, *Molecules*, Sep 2024).

#### 2. Existing Class-Level Anchors (Already Indexed)
- **PMID 42547104** (*Am J Clin Nutr*, Aug 2026): 18 cohorts (27 publications) + 65 RCTs (≥50 mg/d anthocyanins) in healthy adults; GRADE moderate evidence for CVD/MI incidence and chronic FMD (+1.41%, 95% CI 0.90–1.91%), strong for acute FMD (+1.50%), cyanidin subanalysis chronic FMD (+1.62%), insulin -2.24 pmol/L; lipids, BP, glucose, and HOMA-IR unaffected.
- **PMID 43229335** (*BMC Nutr*, Oct 3, 2026): Systematic review of 6 RCTs; platelet aggregation fell up to 29% (ADP) and 17% (collagen) at ≥320 mg/d, constrained by small sample sizes and heterogeneity.

#### 3. Newly Verified Class-Level PubMed Additions (Not in `current_pmids`)
- **PMID 41351717** (*Geroscience*, Oct 2026; epub Dec 2025): Meta-analysis of 59 RCTs reporting improved global cognition (SMD = 0.46, 95% CI 0.30–0.63, I² = 0.0%) and domain scores (visuospatial/attention 0.37, episodic memory 0.30, working memory 0.24, verbal fluency 0.21, processing speed 0.19), with substantial heterogeneity in several domains (I² up to 76.3%) across mixed anthocyanin sources.
- **PMID 43038043** (*Food Funct*, Dec 14, 2026): Meta-analysis of 28 RCTs (n = 1,591) showing improvements in executive function (SMD = 0.58, p = 0.02), global cognition (SMD = 0.65, p = 0.048), and BDNF (SMD = 0.24, p = 0.04), but null results for processing speed, delayed memory, attention, spatial, and language domains. Network pharmacology targeted *Lycium ruthenicum* rather than QGP.
- **PMID 42982344** (*Adv Nutr*, Dec 2026; epub Nov 2026): 65-study review (only 4 human RCTs) on adiponectin in obesity; human results were split (2 increased, 2 unchanged) despite positive rodent pooling (SMD = 1.02).
- **PMID 42666369** (*Front Nutr*, 2026; epub Aug 2026): 30-RCT NMA (n = 595) on EIMD recovery; only pomegranate and tart cherry reduced 48 h DOMS (low certainty), with no clear strength, CK, or CRP gains—highlighting that anthocyanin benefits are source/matrix-specific.

#### 4. Safety & Regulatory Watch
Targeted PubMed searches (2024–2027) for hepatotoxicity, nephrotoxicity, oxalate, adverse events, EFSA, or FDA signals involving QGP or anthocyanins yielded **no new clinical toxicity or regulatory alerts**; hits reflected preclinical protective models, analytical authentication, or well-tolerated human trials. Because QGP-specific efficacy remains limited to small trials with a null primary MCI cognitive outcome, **Tier 3** should be maintained.

```json
{
  "new_pmids": [
    "41351717",
    "43038043",
    "42982344",
    "42666369"
  ]
}
```