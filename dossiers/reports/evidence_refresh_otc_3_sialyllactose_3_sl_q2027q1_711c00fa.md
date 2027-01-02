<!-- task_key=evidence_refresh:otc:3_sialyllactose_3_sl:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh: 3'-Sialyllactose (3'-SL) — OTC

**Verdict:** `CONFIRMED` (retain **Tier 3**).

#### 1. Search Scope & Verification
Because the pre-fetched PubMed feed returned HTTP 429, NCBI Entrez E-utilities (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) were queried directly (2024-01-01 to 2027-01-02; 107 filtered hits, 18 targeted RCT/safety/aging hits, plus 48 human/aging 2024–2025 hits), alongside targeted web searches covering EFSA, EU Novel Food Regulation (EU) 2017/2470, US FDA GRAS notices, and ClinicalTrials.gov. All cited PMIDs below were verified live via NCBI PubMed.

#### 2. Human Interventional Evidence (No Tier Change)
- **No new adult oral supplementation RCTs or meta-analyses** were identified beyond the existing citations (`current_pmids`):
  - **PMID 39408376** (*Nutrients*, Oct 2024; already cited): 12-week randomized pilot study in n = 60 adults with knee osteoarthritis (KL grades 1–4; KWOMAC ≥ 30) randomized to placebo (n = 20), 200 mg/day (n = 20), or 600 mg/day (n = 20) 3'-SL; reported significant reductions in VAS pain and KWOMAC scores at 12 weeks compared with baseline and no severe adverse effects.
  - **PMID 12950597** (*Helicobacter*, Aug 2003; already cited): older *H. pylori* RCT.
- **Excluded non-adult-supplementation RCTs/reviews** retrieved during the watch:
  - **PMID 41220705** (*Front Nutr*, 2025): randomized crossover trial measuring acute human milk 3'-SL/6'-SL concentrations after maternal endurance exercise (not oral supplementation).
  - **PMID 43174975** (*Nutrients*, Nov 2026) and **PMID 40123480** (*J Pediatr Gastroenterol Nutr*, Jan 2026, ESPGHAN technical review): lactation concentrations and pediatric infant-formula outcomes, respectively.

#### 3. Newly Verified Supporting Evidence (`new_pmids`)
Four verified 2024–2026 papers strengthen biological plausibility for Tier 3 without justifying an upgrade:
- **PMID 42914466** (*Food Res Int*, Dec 2026): In naturally aged male mice, 3'-SL (and LNnT) outperformed 2'-FL in ameliorating age-related intestinal epithelial decline (Muc2, ZO-1, epithelial hyperproliferation, ISC-related function). Benefits depended strongly on gut microbiota and aligned with increased *Alistipes* abundance and spermine levels.
- **PMID 41597549** (*Microorganisms*, Dec 2025): Adult-extending GI review covering HMO roles across the oral cavity, stomach (*H. pylori* decoy), small intestine, and colon (barrier integrity, SCFAs), emphasizing that further adult mechanistic research is needed.
- **PMID 39325548** (*JCI Insight*, Nov 2024): Demonstrated that 3'-SL inhibits TLR4-induced low-grade inflammation in macrophages and endothelium via reduced H3K27ac at LPS-inducible enhancers and enhanced LXR/SREBP1 activity; both oral and s.c. 3'-SL reduced atherosclerosis in mice (complements existing **PMID 42388654**).
- **PMID 38243116** (*Commun Biol*, Jan 2024): 3'-SL promoted osteogenic over adipogenic differentiation in human BMSCs (LAMC2, PI3K/Akt), inhibited RANKL-induced osteoclastogenesis (NF-κB/MAPK), and alleviated bone loss in ovariectomized mice.

*Secondary verified context (not appended due to 4-PMID cap):* **PMID 40195063** (*Gut Microbes*, Dec 2025; colitis synergy with *B. infantis* for SCFA/tight junctions) and **PMID 38399656** (*Microorganisms*, Jan 2024; SHIME human adult fecal microbiome nonbifidogenic SCFA boost via *Phascolarctobacterium*/*Lachnospiraceae*).

#### 4. Safety & Regulatory Watch
- **No active FDA or EFSA safety alerts, recalls, or new restrictions** were identified for commercial 3'-SL sodium salt.
- Already-cited **PMID 42016295** (*EFSA J*, Mar 2026) evaluated a production-strain update (*E. coli* K-12 MG1655 INB-3SL_01) under unchanged target populations, conditions of use, and anticipated intake, raising no safety concerns.
- FDA GRAS "no questions" notices (GRN 766, 880, 921, 1074) and EU Novel Food Union List authorization (Reg. (EU) 2017/2470, with standard food-supplement label warnings against young-child use and same-day co-consumption of other added 3'-SL foods) remain unchanged in safety direction.

#### 5. Rationale for Keeping Tier 3
Preclinical aging-relevant evidence (aged gut, vascular inflammation, bone remodeling) is expanding, and safety remains reassuring, but adult human efficacy still rests on a single small pilot RCT (n = 60, knee OA) without large multicenter confirmatory RCTs or adult aging/longevity meta-analyses. Tier 3 remains accurate.

```json
{
  "new_pmids": [
    "42914466",
    "41597549",
    "39325548",
    "38243116"
  ]
}
```