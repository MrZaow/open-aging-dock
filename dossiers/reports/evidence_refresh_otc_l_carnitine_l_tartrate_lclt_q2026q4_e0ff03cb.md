<!-- task_key=evidence_refresh:otc:l_carnitine_l_tartrate_lclt:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Decision: Tier 3 Confirmed

Current classification (**Tier 3**, OTC) and core reference set (`21224234`, `29473908`, `18545197`, `18993165`, `17313301`, `23563705`, `12908852`) remain scientifically accurate after reviewing the 2024–2026 pre-fetched PubMed hits, live NCBI PubMed queries through January 2027, and a regulatory alert check. No FDA or EFSA human safety alert, recall, or consumer restriction targeting L-carnitine L-tartrate (LCLT) was identified, and no landmark monotherapy RCT justifies upgrading or downgrading the tier.

### Review of Pre-Fetched PubMed Records (2024–2026)

- **PMID 41079160** (*EFSA J*, Oct 2025): EFSA FEEDAP renewal opinion for L-carnitine (`3a910`) and LCLT (`3a911`) as **animal feed additives** (Lonza Sales AG). Found no new evidence requiring reconsideration; additives remain safe for target species, consumers, and the environment (user safety inconclusive for uncharacterized preparations). Not a human intervention trial or safety alert.
- **PMID 41001334** (*Cureus*, Aug 2025): Open-label real-world study of a topical multi-ingredient scar gel (ThriveCo Scar Fader Gel with copper tripeptide-1, LCLT, alpha-glucosyl hesperidin, and sodium hyaluronate). Confounded blend and topical use; irrelevant to oral LCLT healthspan claims.
- **PMID 39249665** (*Int Urol Nephrol*, Jan 2025): Double-blind, placebo-controlled crossover RCT (n=100) of **Fertitonex** (LCLT plus other micronutrients) in idiopathic male infertility. Sperm concentration, motility, progressive motility, and abnormal forms improved (p < 0.001), with persistent carryover after crossover to placebo. Multi-ingredient formula prevents attributing effects to LCLT alone.

### Additional Live-Verified PubMed Evidence (2025–2027)

- **PMID 40944177** (*Nutrients*, Aug 2025 — *new_pmids*): Double-blind crossover RCT in 20 trained male recreational CrossFit athletes testing **3 g L-carnitine tartrate** acutely 90 min pre-workout ("Cindy", 20 min). Primary outcome was null (202.4 ± 69.9 vs. 204.5 ± 78.8 reps, p = 0.810); no RPE (p = 0.180) or blood-pressure difference; 10% reported difficulty sleeping.
- **PMID 42887880** (*Int J Sport Nutr Exerc Metab*, Jan 2027 — *new_pmids*): PRISMA 2020 systematic review of 18 RCTs (10 acute 2–15 g, 7 chronic 2–3 g/day for 2–24 weeks, 1 both; RoB 2: 15/18 some concerns, 3/18 high risk, 0 low risk). Supports selective endurance benefits, but reports **no significant fat-oxidation benefit** during exercise after short-term acute (2–4 g) or chronic (2 g/day, 2–4 weeks) use.
- **PMID 39722590** (*Gut Microbes*, Dec 2025 — *new_pmids*): Human oral carnitine challenge test (OCCT) multi-omic study (292 paired datasets across three cohorts plus gnotobiotic validation). Identifies fecal `gbu` genes (strongest: `gbuB`, enriched in `JAGTTR01 sp018223385`)—not `cntA/B` or `cai`—as the main driver of L-carnitine-to-TMAO conversion; fecal `gbu` abundance **increased with L-carnitine supplementation** and decreased on plant-based diets. Refines the TMAO caution already anchored by `23563705`.
- **PMID 42896553** (*Cell*, Dec 2026 — *new_pmids*): Mechanistic preclinical/human-macrophage study showing extracellular L-carnitine imported via OCTN2 represses mevalonate synthesis and activates the **pyrin inflammasome** in LPS-primed human/murine macrophages and LPS-challenged mice. Not human clinical outcome evidence, so not tier-changing, but warrants surveillance in future refresh cycles.
- **Safety & adjunct context:** A single confounded case report (**PMID 41611337**, *BMJ Case Rep*, Jan 2026) documented a 24.1 × 35.6 mm calcium tartrate tetrahydrate bladder stone in a man in his early 60s with untreated diabetes, neurogenic bladder, pesticide exposure, and heavy energy-drink/LCLT supplement intake. Other recent reports reflect confounded blends or broader L-carnitine forms: Phase II Parkinson's CMA trial (**PMID 39816194**, *Brain Commun*, 2025), synbiotic + LCLT obesity trial without placebo (**PMID 39921845**, *Probiotics Antimicrob Proteins*, Dec 2025), general L-carnitine obesity umbrella meta-analysis (**PMID 40298161**, *Int J Vitam Nutr Res*, Apr 2025; I² = 90.6% for weight), and a CAD systematic review noting mixed heart-failure/reinfarction outcomes (**PMID 41709059**, *Inflammopharmacology*, Mar 2026).

### Conclusion

Retain **Tier 3** and append four newly verified PMIDs (`40944177`, `42887880`, `39722590`, `42896553`) to capture null acute LCLT performance data, updated systematic review quality limits, personalized `gbuB`/TMAO stratification, and the emerging pyrin-inflammasome mechanism.

```json
{
  "new_pmids": [
    "40944177",
    "42887880",
    "39722590",
    "42896553"
  ]
}
```