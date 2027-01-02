<!-- task_key=evidence_refresh:otc:portulaca_oleracea_extract_purslane:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 1. Verdict: CONFIRMED (Tier 3)
Recent 2024–2026 human evidence broadens *Portulaca oleracea* (purslane) extract across blood pressure, MASLD, rheumatoid arthritis (RA), and irritable bowel syndrome (IBS), without new serious safety alerts. However, high heterogeneity, modest single-center cohorts, lack of standardized extract assays or long-term hard endpoints, and overlap between NAFLD reports keep the evidence firmly at **Tier 3** (emerging/mixed human clinical support).

### 2. Review of Pre-Fetched PubMed Hits
- **PMID 42327473** (*Health Sci Rep*, Jun 2026 — **already in `current_pmids`**): Double-blind RCT in 70 NAFLD patients given 700 mg/day hydro-ethanolic purslane extract for 8 weeks alongside calorie restriction; reported significant DASS-21 improvements in depression (p=0.002) and stress (p=0.05), but not anxiety (p=0.12 adjusted). Importantly, it shares registration `IRCT20211116053073N1`, sample size (n=70), age (44.01 ± 8.6 yr), and sex split (34 women, 48.6%) with **PMID 39135554** (*Front Nutr*, 2024), so it is a secondary-outcome paper rather than an independent replication.
- **PMID 43047087** (*J Cosmet Dermatol*, Jul 2026): 4-week open-label multicenter study (n=104) of a multi-ingredient topical herbal cream (*Prinsepia utilis* oil + purslane extract) for sensitive skin/rosacea. Excluded from `new_pmids` (topical, unblinded, multi-ingredient).
- **PMID 40957858** (*J Cosmet Dermatol*, Sep 2025): Split-face RCT (n=30) of a platinum-liposome facial mask containing panthenol, dipotassium glycyrrhizate, madecassoside, and purslane extract post-photorejuvenation. Excluded from `new_pmids` (topical, multi-ingredient).

### 3. Key New Oral Human Evidence Identified (Recommended `new_pmids`)
- **PMID 41306619** (*J Res Med Sci*, 2025; Vajdi & Tahvilian): GRADE-assessed systematic review and meta-analysis of 5 RCTs on blood pressure. Pooled SBP fell modestly (WMD −3.06 mmHg, 95% CI −6.02 to −0.11, p=0.042; **I² = 95.5%**; GRADE: moderate due to indirectness); DBP did not change overall (WMD −0.62 mmHg, 95% CI −2.01 to 0.87, p=0.386; I² = 81.7%; GRADE: low).
- **PMID 42871022** (*Front Pharmacol*, 2026; Xie & Chen; PROSPERO CRD420251229711): Network meta-analysis of 32 RCTs (n=2,053; 28 plant extracts) in MASLD. Purslane ranked highest for liver stiffness measurement (LSM, SUCRA 94.16%), yet the authors explicitly caution that most extracts fail to show statistically significant superiority vs placebo and do **not** support standalone use outside lifestyle modification.
- **PMID 39306881** (*Phytomedicine*, Dec 2024; Karimi & Aryaeian): 12-week double-blind placebo-controlled RCT in RA (n=86 randomized, 77 completers; 500 mg twice daily). Significant improvements vs placebo/baseline endpoints across DAS28, VAS pain, swollen/tender joint counts, morning stiffness, hs-CRP, ESR, TNF-α, SOD, and TAC.
- **PMID 42002973** (*Intest Res*, Oct 2026; Nam & Choi): 8-week RCT in Rome IV IBS (n=108 enrolled, 101 analyzed). Greater improvements than placebo in GSRS (44.1→31.7 vs 41.4→39.9) and IBS-SSS (232.0→120.6 vs 202.7→178.2); intra-group IL-6 declined without between-group difference; no significant adverse events.

Additional lower-priority context (not added to `new_pmids`): **PMID 37872023** (*Explore*, 2024; oral purslane syrup RCT in chronic hand eczema, n=70), **PMID 39596339** (*Int J Mol Sci*, 2024; qualitative diabetes review noting lower NF-κB/CRP but unchanged MDA/TAC), **PMID 39440465** (*Food Funct*, 2025; *P. oleracea* + *Perilla* oil crossover RCT), and **PMID 41182319** (*Cutan Ocul Toxicol*, 2025; topical mask).

### 4. Safety & Regulatory Watch
- No FDA or EFSA hepatotoxicity/nephrotoxicity alerts, recalls, or bans were found for *Portulaca oleracea* extract (2024–2026).
- No new 2024–2026 human purslane-induced acute oxalate nephropathy case reports appeared in PubMed beyond the existing **PMID 37443012** (*BMC Nephrol*, 2023; high dietary intake in two elderly patients). Mild-to-moderate AEs occurred slightly more often with oral syrup in PMID 37872023 (10 vs 4, p=0.068), while PMID 42002973 reported no significant adverse events. Oxalate exposure caution remains appropriate for patients with nephrolithiasis or CKD.

### 5. Why Tier 3 Is Maintained
Consistent with existing metabolic meta-analyses (PMIDs 39454818, 37661794, 37970383), the 2025–2026 additions indicate plausible adjunctive anti-inflammatory and cardiometabolic benefits without confirming robust, reproducible superiority over placebo across large multicenter trials. No tier upgrade or downgrade is justified.

```json
{
  "new_pmids": [
    "41306619",
    "42871022",
    "39306881",
    "42002973"
  ]
}
```