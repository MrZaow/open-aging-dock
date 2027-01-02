<!-- task_key=evidence_refresh:otc:bis_hexanoyl_r_1_3_butanediol_bh_bd:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Scope & Search Methodology
Because the pre-fetched PubMed feed returned HTTP 429, live verification was performed via Europe PMC full-text search (2024-01-01 to 2027-01-31) plus throttled NCBI PubMed `esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` queries covering `"bis-hexanoyl"`, `"BH-BD"`, `"hexanoyl"` + `"butanediol"`/`"ketone ester"`, and author activity (Crabtree, Buga, Stubbs, Mah, Newman). All 8 `current_pmids` and every cited PMID below were verified directly against NCBI PubMed `esummary.fcgi` / `efetch.fcgi`. A targeted web check also reviewed FDA GRAS and EFSA Novel Food status.

### Key Findings (Compound-Specific: BH-BD, C6 Diester)
- **No new BH-BD human RCTs post-March 2025:** The most recent BH-BD clinical trial on PubMed remains the already-indexed acute cardiac MRI study (`40102665`, *Physiol Rep*, Mar 2025; 50 g BH-BD, n=11 vs lipid placebo n=10; R-BHB 2.1 mM at 120 min; cardiac output +31% [SV +11%, p=0.02; HR +22%, p<0.001], myocardial blood flow +29%, p<0.001).
- **Existing foundation unchanged:** BH-BD human data remain limited to acute/1-week PK trials (`35512774`, `36278841`, `37427402`), the 28-day safety/tolerability RCT up to 25 g/day in healthy adults (`34208742`, *Nutrients*, Jun 2021), and `40102665`, backed by 2021 preclinical PK/genotoxicity/subchronic rat toxicology (`33212214`, `33611970`, `33621607`). No chronic clinical endpoints or longevity trials exist for BH-BD.
- **Research shift toward the C8 analog (BO-BD):** Nearly all 2024–2026 human ketone diester RCTs investigated **bis-octanoyl (R)-1,3-butanediol (BO-BD)** rather than BH-BD — including the Buck Institute 12-week older-adult safety/exploratory pilot NCT05585762 (`39137624`, Sep 2024; `41313689`, Dec 2025), acute older-adult PK (`39985761`, 2025), cardiopulmonary exercise (`40443044`, Jun 2025), neuromuscular RFD (`42294671`, Dec 2026), sleep-restriction shooting (`42753265`, Sep 2026), and SPARK interim pilot (`43264316`, 2026). These are **not** counted as BH-BD RCTs or added to `new_pmids` to avoid conflating C8 and C6 esters.
- **Excluded hits:** `33356362` (Jan 2021) tested `hexanoyl-hexyl-3-hydroxybutyrate` (KE-1) in mice and DeltaG monoester (KE-2) in rats, not BH-BD. `42262870` (Aug 2026, *JCI Insight*) is a preclinical mouse semaglutide co-administration study. `38787369`, `36289534`, `29504649`, and `24296549` are unrelated false positives.

### Newly Verified Contextual PMIDs (2025–2026)
- `40875150` (*Curr Atheroscler Rep*, Aug 2025): Cardiac/nutritional ketosis review (full text cites BH-BD); notes acute dose-dependent cardiac output/perfusion gains but emphasizes that **no long-term studies have been performed**.
- `40680507` (*JACC Basic Transl Sci*, Aug 2025): Review of ketone bodies and vasculature as a therapeutic target (full text cites BH-BD).
- `41231045` (*Scand J Med Sci Sports*, Nov 2025): Narrative review of acute/intermittent exogenous ketosis for exercise recovery and training adaptations (full text cites BH-BD); describes evidence as largely exploratory.
- `42063954` (*Front Nutr*, 2026): PRISMA systematic review and meta-analysis of exogenous ketones on cognition (38 studies/41 protocols, n=1,602; 29 pooled protocols, n=1,117; SMD=0.29, 95% CI 0.16–0.41, p<0.001; no significant subgroup difference by formulation, p=0.083). Class-level context across heterogeneous ketone formulations, not BH-BD-specific.

### Regulatory & Safety Watch
- No BH-BD-specific recalls, clinical safety alerts, or EFSA Novel Food clearances were identified in targeted regulatory checks.
- Note that FDA scrutiny under GRN 1165 targeted standalone *(R)-1,3-butanediol* (reporting human tolerance symptoms such as headache, dizziness, euphoria, nausea, and GI upset), which is a hydrolysis backbone rather than BH-BD itself; in BH-BD's 28-day RCT (`34208742`), daily intake up to 25 g/day was well tolerated, while single-dose 50 g BH-BD (`40102665`) acutely elevated heart rate (+22%).

### Tier Verdict Rationale
**Tier 3 CONFIRMED.** Neither BH-BD-specific chronic human RCTs nor major safety alerts emerged since `40102665`. Tier 3 accurately reflects acute/short-term PK, tolerability, and surrogate hemodynamic evidence without long-term aging or clinical outcome trials.

```json
{
  "new_pmids": [
    "40875150",
    "40680507",
    "41231045",
    "42063954"
  ]
}
```