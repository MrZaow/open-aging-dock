<!-- task_key=evidence_refresh:otc:fava_bean_peptide_hydrolysate_peptistrong:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

Live verification across NCBI PubMed (`esummary.fcgi` / `efetch.fcgi`), ClinicalTrials.gov API v2, and regulatory updates (checked January 2027) confirms that **Tier 3** remains appropriate for Fava Bean Peptide Hydrolysate (PeptiStrong™, `NPN_1`). No newly published relevant human RCTs, systematic reviews, meta-analyses, or safety alerts appeared beyond `current_pmids`.

### 1. Live PubMed Watch (2024–2026)
- Targeted searches for `"PeptiStrong"`, `"NPN_1"`, and `*Vicia faba* / fava bean / faba bean` peptide hydrolysates (muscle, strength, sarcopenia, endurance, recovery, clinical trials, safety, G6PD/favism, myostatin) returned **no new relevant peer-reviewed human papers** beyond `current_pmids`.
- All 3 PubMed hits mentioning `"PeptiStrong"` are already indexed (`40238385`, `36839344`, `32751276`).
- Three newer 2026 *Vicia faba* PubMed entries (`41881884`, *Ultrason Sonochem*, waste-leaf extraction; `41667003`, *Int J Biol Macromol*, antimicrobial edible films; `41308488`, *Int J Food Microbiol*, LAB/*Bacillus* fermentation) are unrelated food-science studies and are **excluded** from `new_pmids`.

### 2. Core Human Evidence (All Already in `current_pmids`)
- **PMID `40771513`** (2025, *BMJ Nutr Prev Health*, `NCT05946746`): Double-blind parallel RCT, `n = 72` healthy men and women (19–40 y), 56 days resistance training + VFH (5 capsules/day) vs. placebo. Significant between-group leg strength gains at day 28 (`p = 0.045`) and day 56 (`p = 0.05`), 2.2x difference in change in repetitions to exhaustion (`+21.6%`, `p = 0.022`), and `+0.7%` bone mineral content (`p = 0.032`). *Limitation:* all coauthors employed by Nuritas; funded by Nuritas (conducted by KGK Science).
- **PMID `37277162`** (2023 Jun, *J Nutr*): `n = 30` young men (24 ± 5 y), 7 d unilateral knee immobilization + 14 d remobilization, 10 g NPN_1 twice daily vs. isonitrogenous milk protein concentrate (MPC). *Primary outcome negative between groups:* quadriceps CSA did not differ (`P > 0.05`). Secondary myofibrillar protein synthesis was higher with NPN_1 during remobilization (`1.53% ± 0.38%` vs. `1.23% ± 0.36%/d`, `P = 0.027`).
- **PMID `36839344`** (2023 Feb 16, *Nutrients*, `NCT05159375`): `n = 30` healthy men (30–45 y), 2.4 g/day NPN_1 vs. placebo. Improved 72 h post-DOMS strength recovery (`p = 0.027`, not at individual timepoints), reduced fatigue (`p = 0.041`), suppressed plasma myostatin (`p = 0.006`). Nuritas-funded and coauthored.
- **Supporting entry `40238385`** (2025 Mar 28, *Foods*): Analytical quantification of three non-tryptic peptides in PeptiStrong™ (Nuritas-authored).

### 3. Why Tier 3 Holds (No Upgrade Yet)
- Only 3 small-to-moderate human RCTs (`n = 30–72`), **all in young/healthy adults (19–45 y)** — no peer-reviewed trials yet in older or sarcopenic populations, and no hard aging/longevity endpoints.
- Heavy **industry sponsorship** with no independent replication RCTs or meta-analyses.
- **Pending trial to watch:** `NCT07322653` (Nuritas Ltd, `RECRUITING`, est. `n = 75`, est. primary completion Oct 2026, last updated Dec 2025) evaluating MediDrink Platinum+ ± PeptiStrong in malnourished/sarcopenic older adults; no results published yet.

### 4. Safety & Regulatory Check
- No new 2025–2026 safety alerts, hepatotoxicity signals, or retractions identified.
- FDA closed **GRAS Notice GRN No. 1166** with a "no questions" letter for *Vicia faba* protein hydrolysate at 2.4 g/serving.
- Standard precaution remains warranted for **G6PD deficiency / favism** (due to *Vicia faba* source glycosides vicine/convicine, even if reduced by hydrolysis/purification) and **legume allergy**.

### 5. Minor Reference-Hygiene Note
- Two entries already in `current_pmids` are off-target or legacy preclinical: `3887180` (1985 *Nahrung*, rat intestinal absorption of fava bean hydrolysates) and `39203021` (2024 *Molecules*, *Vicia faba* pod valves in Parkinson's disease). Neither affects the Tier 3 rating, so no `UPDATED` payload is triggered; editors may prune them during routine curation.

```json
{
  "new_pmids": []
}
```