<!-- task_key=evidence_refresh:otc:guanidinoacetic_acid_gaa:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

Live NCBI PubMed review (2024–early 2027) and regulatory checks confirm **Tier 3** for **Guanidinoacetic Acid (GAA)** (OTC). No FDA or EFSA consumer safety alerts, recalls, or emergency bans targeting human GAA dietary supplements were identified. Existing core trials already indexed in the atlas remain consistent with newly published human studies: signal is intriguing for bioenergetics/brain oxygenation and exploratory muscle indices, but trials are small, short-term, predominantly test creatine + GAA blends, and rely heavily on surrogate or mixed endpoints.

### Pre-Fetched & Existing Anchor Evidence
- **Already indexed 2026 RCTs:** `42730704` (ISRCTN68542582; n=58 healthy active adults, 6 wk, 2 g/d GAA ± 10 g/d CrM) reported selective improvements in delayed verbal recognition reaction-time indices (overall interaction p=0.031, YES RT p=0.004) but null/limited effects across Delayed Picture Recognition, Digit Vigilance, Corsi Block, and Stroop, with no clinically meaningful blood-marker changes or self-reported side effects. `42669527` (n=25 adults ≥65 y, 21 completers, 8 wk without exercise, 2.0 g/d GAA vs equimolar CrM) reported greater handgrip gain (interaction p=0.04; Hedges' g=0.91, 95% CI 0.00–1.81) and no adverse events (>97% compliance), explicitly framed as hypothesis-generating.
- **Mechanistic/Safety Context:** `41439404` models GAMT near-saturation at low oral doses (1–4 g/d) and creatine competition at SLC6A8, echoing prior human methylation/homocysteine caveats (`35010949`).
- **Pre-fetched items excluded from human efficacy/tiering:** `42846206` (Oct 2026 *EFSA J*) is a FEEDAP Panel renewal/extension of Creamino® solely as an **animal feed additive** (chickens, piglets; 600 mg/kg for suckling piglets), not a human supplement clearance. `42652912`, `42589155`, and `42502997` are livestock/poultry nutrition studies; `42693772` (hepatitis B metabolomics) and `42050931` (arginase deficiency gene therapy) are out of scope.

### Newly Verified Human & Safety Evidence (`new_pmids`)
- **42904673** (Oct 2026, *Nutr Health*, RCT): Acute creatine–GAA after 24-h sleep deprivation (n=22 healthy young adults; 4-arm comparison) increased frontal (50.8%±4.1%→61.0%±5.9%, p=0.01) and temporal (63.1%±4.8%→70.2%±2.6%, p=0.01) cortical SpO2, with significant time×treatment interactions (p=0.043 and p=0.021), but **no between-group differences in attention performance**.
- **39569437** (Jun 2025, *Nutr Health*, NCT06371651): 7-day crossover pilot (n=19 young adults, 2 g Cr + 2 g GAA vs placebo) improved prefrontal SpO2 at rest (p=0.028), meditation (p=0.026), and recovery (p=0.018). Surrogate NIRS endpoint; blend confounding.
- **39135558** (2024, *Front Nutr*): 6-month post-marketing surveillance of a Cr–GAA mixture (n=38 completers) reported no serious adverse events, 5.3% (2/38) transient nausea, and a mild decline in total plasma homocysteine (11.6±3.1→9.3±2.8 μmol/L, p=0.028). Limited by uncontrolled, social-media recruitment and Cr co-administration.
- **39231873** (Dec 2024, *Eur J Nutr*): NHANES 2001–2002 cross-sectional analysis (N=9,115) linked higher dietary GAA intake to lower RBC/serum folate (both p<0.001), lower MMA (p=0.007), and **higher total homocysteine** (p<0.001) post-adjustment, supporting continued monitoring of methylation status rather than assuming zero burden.

### Additional Watch Items (Not Added to `new_pmids`)
- **40498546** (Sep 2025, *J Gerontol A*): Fujian Prospective Aging Cohort (N=1,972) identified lower endogenous plasma GAA as a frailty biomarker (highest quartile OR=0.15, 95% CI 0.07–0.33; AUC=0.670)—observational only, not an intervention trial.
- **39434888** (2024, *J Nutr Metab*): 7-day crossover (n=23) noting extracellular mass BIA shift with Cr–GAA vs CrM (p=0.009).
- **42014751** (Apr 2026, *Sci Rep*): Small rectal adenocarcinoma fecal metabolomics cohort (n=33 vs 34) plus in vitro CRC cell-line assays suggesting pro-proliferative effects of GAA—preclinical signal only; monitor in future refreshes, insufficient for tier change.

### Conclusion
Evidence does not meet criteria for Tier 2 (no large, independent, long-term RCTs of isolated GAA with validated clinical outcomes), nor is there a human clinical safety signal warranting downgrade. **Tier 3 is confirmed.**

```json
{
  "new_pmids": [
    "42904673",
    "39569437",
    "39135558",
    "39231873"
  ]
}
```