<!-- task_key=evidence_refresh:otc:mangosteen_garcinia_mangostana_pericarp_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Refresh Verdict: **CONFIRMED** (Tier 3)

No new systemic human RCT, meta-analysis, or regulatory safety alert supersedes the existing Tier 3 classification. Both landmark 2025–2026 anchors are **already present** in `current_pmids`:

- **Regulatory safety alert already indexed (`43023021`, *EFSA J*, Nov 2026):** EFSA's NDA Panel concluded that the safety of a dried, hydro-alcoholic *Garcinia mangostana* peel extract (proposed max 200 mg/day; standardized to 44%–52% total xanthones, 26%–34% α-mangostin, 2%–6% γ-mangostin) **cannot be established**. Marked cytotoxicity severely limited genotoxicity testing (genotoxicity concerns could not be ruled out), and a subchronic rat study showed elevated ALT and total bilirubin already at the lowest dose (liver toxicity), elevated urea/BUN from the mid-dose (kidney toxicity), and lower body-weight gains across all treated groups. No reference point or safe dose could be derived.
- **Largest recent systemic RCT already indexed (`40637133`, *Br J Psychiatry*, Dec 2025; ACTRN12616000028404):** 28-week multisite double-blind RCT in bipolar depression (152 randomized: 70 mangosteen, 82 placebo; 50 and 64 completed) showed limited support for the primary depressive-symptom hypothesis; week-24 secondary differences in mood, clinical impression of bipolar severity, and social functioning attenuated by week 28 post-discontinuation, with no effect on mania or quality of life.
- **Other indexed baseline remains unchanged:** mixed/pilot AD findings (`35415207`, WECAN-AD), null schizophrenia RCT and cognitive secondary analysis (`33355478`, `34211410`), variable human PK (`22399525`), CYP2C8/CYP2C9 inhibition risk (`19541824`), and a lactic acidosis case report (`18436094`).

### Pre-Fetched Late-2026 PubMed Watch Screening
All 7 unindexed items in the pre-fetched 2026 feed are preclinical, veterinary, analytical, or food-microbiology papers—not human longevity RCTs or human safety alerts: `43138893` (rat hepatopulmonary injury, chitosan nanoparticles), `42799066` (UAE-HPLC profiling), `42710445` (laying hens), `42375270` (broiler chickens), `42250064` (obese-diabetic male rats), `42188617` (mycotoxin binder), and `42140023` (garcinone D vs *Bacillus cereus*).

### Newly Verified PubMed Additions (`new_pmids`, n = 4)
Targeted NCBI PubMed screening (2024–2027, 37 records) identified four peer-reviewed papers worth adding to refine context without altering Tier 3:

1. **`41978307` (*Acta Med Indones*, Jan 2026):** PRISMA 2020 systematic review (search cut-off Dec 2022) of human T2DM studies. Only 2 studies met criteria (one 26-week pilot RCT with HOMA-IR −53.2% vs −15.2%, p = 0.004; one 7-day quasi-experimental decoction study). Authors conclude larger standardized RCTs are still required.
2. **`43133433` (*BMC Complement Med Ther*, Sep 2026):** Network meta-analysis of 38 RCTs (search to Dec 30, 2025) on plant extracts as **local adjuncts** to scaling and root planing in periodontitis. *G. mangostana* showed MD 1.00 mm for probing pocket depth (95% CI 0.43–1.56; moderate certainty; 2 RCTs), no detectable CAL benefit, and sparse trial-level safety reporting (21/38 trials overall). Localized dental gel use does not support systemic anti-aging efficacy.
3. **`40845897` (*Planta Med*, Nov 2025):** PRISMA systematic review (40 included of 149 screened, search to Jul 2024) summarizing predominantly preclinical neuroprotective antioxidant/anti-inflammatory data (NF-κB, COX-2), highlighting unresolved druggability and clinical-trial gaps.
4. **`40769443` (*J Ethnopharmacol*, Sep 2025):** Acute and 180-day chronic oral toxicity study in rats of Shanzhu Tiqusan (sucrose-added pericarp preparation, 34.3 mg/g [~3.4%] α-mangostin). NOEL was 0.16 g/kg BW/day (HED ~26 mg/kg BW/day); mild blood/organ changes appeared at 5 g/kg feed and reduced body weight/intake at 15 g/kg feed. Because α-mangostin content is far lower than the 26%–34% extract evaluated by EFSA (`43023021`), this does not overturn EFSA's hepatorenal/genotoxicity warning for concentrated extracts.

*Additional unindexed background noted (not added due to 4-PMID cap):* local periodontal reviews/RCTs (`40314616`, `41461206`) and multi-ingredient trials not isolating pericarp (`39275315`, `38455184` [aril]).

### Conclusion
Retain **Tier 3**. Concentrated xanthone-rich mangosteen peel extracts lack validated systemic longevity/clinical efficacy and remain constrained by EFSA's unresolved Nov 2026 safety opinion (`43023021`).

```json
{
  "new_pmids": [
    "41978307",
    "43133433",
    "40845897",
    "40769443"
  ]
}
```