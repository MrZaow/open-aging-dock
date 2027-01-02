<!-- task_key=evidence_refresh:otc:lycium_barbarum_goji_berry_lacto_wolfberry_formu:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Assessment — Tier 3 Confirmed

**Scope:** 90-day PubMed watch (`2024-01-01` to `2027-01-02`) plus formulation-specific historical check for **Lycium barbarum (Goji Berry) Lacto-Wolfberry Formulation** (`lycium_barbarum_goji_berry_lacto_wolfberry_formu`, OTC, current Tier 3).

#### 1. Lacto-Wolfberry Formulation-Specific Evidence
Live PubMed search for `("lacto-wolfberry" OR "milk-based wolfberry" OR "lactowolfberry")` returned only **6 indexed records total** (all published between 2010 and 2012: 4 preclinical and 2 human RCTs). **Zero new human trials** of the proprietary milk-based Lacto-Wolfberry formulation have been published since 2012.

Importantly, the **two foundational double-blind, placebo-controlled Lacto-Wolfberry RCTs** were missing from `current_pmids` and are added now via `new_pmids`:
- **PMID 22352435** (*Rejuvenation Res*, 2012 Feb; Vidal et al.): 3-month RCT in 150 healthy Chinese elderly (65–70 y) at 13.7 g/day Lacto-Wolfberry vs. placebo. Significantly increased post-vaccination influenza-specific IgG and seroconversion rate between days 30 and 90; post-vaccination positive rate was higher but not statistically significant; no significant effect on delayed-type hypersensitivity or inflammatory markers; no serious adverse reactions.
- **PMID 21169874** (*Optom Vis Sci*, 2011 Feb; Bucheli et al.): 90-day RCT in 150 healthy elderly (65–70 y; n = 75/arm) at 13.7 g/day Lacto-Wolfberry vs. placebo. Increased plasma zeaxanthin (+26%) and total antioxidant capacity (+57%) and stabilized macular hypopigmentation/soft drusen relative to placebo, though lack of correlation between plasma zeaxanthin and macular changes left the mechanism unclear. No product-related adverse events.

#### 2. Broader *Lycium barbarum* / LBP Studies (2024–2026)
No 2024–2026 trial or meta-analysis provides evidence strong enough to upgrade Tier 3:
- **PMID 38439925** (*Front Nutr*, 2024; Toh et al.) — *added to `new_pmids`*: 16-week parallel RCT in middle-aged/older adults (n = 41) consuming 15 g/day whole wolfberry alongside a healthy dietary pattern (companion lipidomics evaluation alongside the already-indexed *Am J Clin Nutr* trial, PMID 33964853). Seven of 427 lipid species showed markedly different fold changes between groups and HDL-C correlated positively with 10 phosphatidylcholine species, with no differential CVD-risk associations between groups.
- **PMID 42297463** (*BMJ Open Ophthalmol*, 2026 Jun 15; Sherratt-Mayhew et al.) — *added to `new_pmids`*: PRISMA/PROSPERO systematic review of neuroprotective RCTs in retinitis pigmentosa (10 trials, n = 1,364). *L. barbarum* was the only intervention linked to modest BCVA improvement in a single phase II trial (cf. PMID 30877066), explicitly rated **very low GRADE certainty of evidence**—reinforcing Tier 3 rather than warranting an upgrade.
- **Other screened 2024–2026 records (not added):** PMID 38227533 (*Neural Regen Res*, 2024; small 6-week RCT of LBP 300 mg/d in adolescents with subthreshold depression, n = 24 completers, lower IL-17A); PMID 41032943 (*Tissue Cell*, 2026; 2-month 400 mg extract RCT in varicocele patients, oxidative-stress markers); PMID 40746172 (*Nutr Health*, 2026; non-randomized pre-post NAFLD study); PMID 41817298 (*J Med Food*, 2026; confounded multi-herb skin-aging formula); PMID 42653218 (*Int J Mol Sci*, 2026; LBP extraction, anti-inflammatory mechanisms, and low-toxicity safety review).

#### 3. Safety & Regulatory Watch (2024–2026)
- **No new FDA, EFSA, or EMA safety alerts** or hepatotoxicity warnings for *Lycium barbarum* or Lacto-Wolfberry were identified in 2024–2026.
- PubMed safety screening (2024–2026, 21 records) returned preclinical models and food-chemistry studies, with no new clinical adverse-event signals.
- Existing **warfarin/coumarin anticoagulant interaction caution** (potential CYP2C9-mediated INR elevation and bleeding risk, already anchored by PMID 32478963) remains the primary clinical safety caveat.

#### 4. Conclusion
**Verdict: `CONFIRMED` (Tier 3).** Existing evidence strength remains limited by the absence of independent post-2012 replication of Lacto-Wolfberry itself, small exploratory sample sizes, and very low GRADE certainty for niche endpoints. Adding PMIDs `22352435`, `21169874`, `38439925`, and `42297463` closes the gap on the two core Lacto-Wolfberry elderly RCTs and anchors the most relevant 2024–2026 updates.

```json
{
  "new_pmids": [
    "22352435",
    "21169874",
    "38439925",
    "42297463"
  ]
}
```