<!-- task_key=evidence_refresh:otc:moringa_oleifera_leaf_powder:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict Rationale: CONFIRMED (Tier 3)
`Moringa oleifera` leaf powder remains accurately classified at **Tier 3** (preliminary, heterogeneous, low-certainty human evidence with material safety/contamination caveats). Live NCBI PubMed screening (2024–2026) and regulatory surveillance identified **four new human clinical studies/meta-analyses** not yet in `current_pmids`, plus major U.S. multistate *Salmonella* recall alerts, without justifying a tier upgrade (existing GRADE certainty in PMID 41305552 remains *very low*) or downgrade (human RCTs and pooled syntheses exist; recalls reflect supply-chain contamination, not an intrinsic hepatotoxicity ban).

### Pre-Fetched Queue Triage (2024–2026)
- **Non-human / non-target (6/8)**: Broiler, laying hen, or Japanese quail feed/toxicity studies (PMIDs 42894075, 41902361, 41534295, 40110847, 39693963) and HeLa cervical cancer cell silver nanoparticles (PMID 41793676) do not move human longevity evidence.
- **Human / food-safety relevant (2/8)**:
  - **PMID 39408390** (*Nutrients*, Oct 2024): 3-mo pilot cluster-RCT in Kenyan breastfeeding mother-infant pairs (20 g/d leaf powder; n=50 enrolled, n=44 analyzed). Higher exit milk alpha-carotene (p=0.014), with no correlation to maternal or infant serum RBP (vitamin A status).
  - **PMID 42443746** (*BMC Microbiol*, Jul 2026): Retail agro-food quality survey in Burkina Faso (30 samples, 10 products). *M. oleifera* leaf powder ranked **#1 highest** post-production supply-chain vulnerability composite index (PPVCI), corroborating contamination risks.

### Newly Verified Human Meta-Analyses & RCTs (Added to `new_pmids`)
1. **PMID 42254443** (*Food Sci Nutr*, May 2026) — SR/meta-analysis of 8 RCTs (search cutoff Jul 2024): SBP WMD -6.00 mmHg (p<0.001), DBP WMD -7.32 mmHg (p<0.001); no effect on BMI (p=0.435) or weight (p=0.938). Note that its search cutoff precedes current anchor **PMID 41305552** (*Nutrients*, Nov 2025; 9 RCTs, search cutoff Apr 2025), which found no robust effects on sensitivity analysis and graded all outcomes as **very low certainty**.
2. **PMID 41816507** (*Metabol Open*, Mar 2026; CRD420251184037) — Registered SR, **exploratory** meta-analysis & meta-regression of 20 clinical studies in metabolic diseases: FBG SMD -0.70 (95% CI -1.06 to -0.34, p=0.0002), HbA1c MD -0.62% (-0.99 to -0.25, p=0.0009), DBP MD -6.82 mmHg (-7.84 to -5.80), SBP MD -7.50 mmHg (-10.96 to -4.03). Authors explicitly label results preliminary/hypothesis-generating, with condition and continent moderating effect sizes.
3. **PMID 42666703** (*Food Sci Nutr*, Sep 2026; CTR2400089558) — 90-day double-blind RCT in simple obesity (n=35, leaf *extract* + lifestyle guidance vs placebo): greater BMI drop while better preserving BMR, muscle mass, and fat-free mass; lower HbA1c and higher HDL-C (all p<0.05); 9 differential gut taxa and 132 metabolites. Small sample size precludes tier upgrade.
4. **PMID 41282517** (*Curr Dev Nutr*, Nov 2025) — Pilot single-blinded cluster-RCT (n=50 dyads, n=45 completed, 20 g/d leaf powder × 3 mo in Kenya): higher 24-h expressed milk volume (947 vs 618 mL, p=0.003) and infant serum IGF-1 (25.2 vs 17.8 ng/mL, p=0.017), no change in milk macronutrients or infant growth.

*Additional verified human/safety notes (outside the 4-PMID cap)*: **PMID 37229639** (*Nutr Health*, Mar 2025; n=40 T2D RCT, 20/40/60 g/d × 14 d) showed null baseline-adjusted ANCOVA outcomes (p>0.05); **PMID 42993711** (*PLoS One*, 2026) found *seed* toxicology LD50/NOAEL estimates unreliable due to high risk of bias (distinct from leaf powder).

### Safety, Drug Interactions & 2025–2026 Regulatory Alerts
- **Anticoagulation / warfarin interaction**: Already captured in **PMID 42974563** (*Surg Neurol Int*, 2026), documenting acute ischemic stroke with INR collapse in a mechanical-valve patient taking moringa leaf powder + protein shakes (INR normalized to 2.6 within a week of cessation).
- **Hepatotoxicity**: No new FDA, EFSA, or NIH LiverTox alerts identifying intrinsic *M. oleifera* liver injury.
- **2025–2026 CDC/FDA multistate *Salmonella* recalls (supply-chain hazard)**: Multiple outbreaks linked to contaminated imported moringa leaf powder/capsules (late 2025–Jul 2026):
  - *S.* Typhimurium / Newport / Richmond: 131 cases, 36 hospitalizations, 38 states (closed Jul 22, 2026).
  - Mogo capsules (*S.* Typhimurium): 34 cases, 11 hospitalizations, 22 states (closed Jul 17, 2026).
  - Rosabella capsules (**extensively drug-resistant** NDM-1 *S.* Newport & *S.* Kentucky): 10 cases, 3 hospitalizations, 8 states (closed Apr 1, 2026).
  - Earlier *S.* Richmond (Member's Mark / Super Greens): 11 cases, 3 hospitalizations, 7 states (closed late 2025).

**Recommended monitoring**: Retain Tier 3; consider adding a brief sourcing/microbial-testing caution (independent *Salmonella* COA) on the next editorial copy pass if not already present.

```json
{
  "new_pmids": [
    "42254443",
    "41816507",
    "42666703",
    "41282517"
  ]
}
```