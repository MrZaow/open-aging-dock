<!-- task_key=evidence_refresh:otc:silybin_phosphatidylcholine_phytosome:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh: Silybin-Phosphatidylcholine Phytosome (OTC)

**Verdict: `CONFIRMED` at Tier 3** — No landmark 2024–2026 human RCT or regulatory safety alert justifies upgrading or downgrading the current Tier 3 placement. Because the pre-fetched 2024–2026 PubMed query encountered HTTP 429 and returned only a 2007 canine PK study (PMID 17348898, excluded from `new_pmids`), we ran live NCBI E-utilities searches (`esearch`, `esummary`, `efetch`) plus regulatory web checks through January 2027.

#### Baseline vs. New Evidence (2024–2026)
Existing citations (`2088770`, `9850434`, `30635055`, `22343419`, `25617046`, `8225695`, `18458640`) already anchor enhanced human silybin bioavailability via phosphatidylcholine/softgel formulations alongside early NAFLD/MASLD and chronic hepatitis surrogate data. Four newly verified human clinical PMIDs refine—without overturning—that assessment:

1. **Cochrane MASLD Review — PMID 40552569** (*Cochrane Database Syst Rev*, 2025 Jun 24; 6(6):CD015524; Wang C et al., search date 15 May 2024): 17 RCTs (2,069 adults) separating silymarin monotherapy (9 trials) from silymarin complexes including phosphatidylcholine/vitamin E (8 trials). For **silymarin complex vs. no intervention/placebo**, effects were very uncertain: ALT MD -1.10 U/L (95% CI -8.12 to 5.92; 4 trials, n=309), AST MD 0.84 U/L (95% CI -1.03 to 2.71; 4 trials, n=309), and GGT MD -1.21 U/L (95% CI -6.76 to 4.35; 3 trials, n=249) — all very low certainty. Monotherapy vs. placebo may reduce ALT (MD -7.21 U/L; 95% CI -10.62 to -3.80; 6 trials, n=409; very low certainty). Critically, **all-cause mortality and quality of life were unreported** across included trials.
2. **Chronic Liver Disease Review — PMID 43030311** (*Nutrients*, 2026 Nov 6; 18(21); Lee HY et al., search through 11 June 2026): 47 studies (37 RCTs, 10 non-randomized). Monotherapy vs. placebo lowered ALT (MD -7.25 IU/L; 95% CI -11.60 to -2.89; 6 trials) and AST (MD -5.36 IU/L; 95% CI -8.45 to -2.27; 4 trials). An exploratory meta-analysis of 3 placebo-controlled RCTs reported reduced liver stiffness measurement (LSM MD -0.60 kPa; 95% CI -1.04 to -0.16), though authors call for long-term RCTs with validated fibrosis or histological endpoints.
3. **Alcoholic Liver Disease Meta-Analysis — PMID 39968181** (*Front Pharmacol*, 2025; 16:1516204; Wang Y et al., PROSPERO CRD42024509676): 15 RCTs (n=1,221) evaluating silibinin capsules as adjuvant therapy in ALD reported reductions in ALT (SMD -1.16), AST (SMD -1.56), GGT (SMD -1.48), total bilirubin (SMD -1.14), TG (SMD -1.29), TC (SMD -1.11), and PC-III (SMD -1.94), with higher effective rate (OR 3.60; 95% CI 2.28 to 5.70). Note: product-level equivalence to standard Siliphos/IdB 1016 phytosome varies across included trials.
4. **MASLD Phospholipid Combination Study — PMID 40564891** (*Int J Mol Sci*, 2025 Jun 6; 26(12); Gheonea DI et al.): Prospective single-arm study (200 enrolled, 190 completers, 6 months) of silymarin + vitamin E + essential phospholipids showing baseline-to-month-6 reductions in ALT, AST, GGT, ALP, TG, total cholesterol, glucose (p < 0.0001), and fibrosis score (p = 0.002). Absence of a control arm limits causal inference.

*Supporting PK context (not added to `new_pmids`):* A 2026 human crossover trial (*Food Nutr Res*, PMID 41583423) showed a krill-oil phospholipid matrix increased silybin AUC0-8h 8.59-fold and Cmax 15.08-fold vs. standard extract (p < 0.0001), reinforcing phospholipid-carrier absorption principles using a distinct carrier.

#### Safety & Regulatory Status
No new FDA, EFSA, or NIH LiverTox hepatotoxicity alerts were identified for pure silybin or phytosome formulations through 2026. Cochrane 2025 (`40552569`) reported zero serious adverse events across 3 trials (n=920) comparing silymarin complex vs. other interventions (moderate-certainty evidence), and the one trial with SAEs judged none drug-related. Observed adverse events remain mild (GI upset, occasional insomnia in PMID 39968181).

#### Rationale for Keeping Tier 3
Phytosomal silybin maintains reproducible human PK superiority and a clean tolerability profile with supportive hepatic-enzyme/stiffness signals, justifying retention above Tier 4. However, the absence of mortality/QoL endpoints, lack of definitive histology, and Cochrane's very-low-certainty finding for silymarin complexes in MASLD preclude any upgrade to Tier 2.

```json
{
  "new_pmids": [
    "40552569",
    "43030311",
    "39968181",
    "40564891"
  ]
}
```