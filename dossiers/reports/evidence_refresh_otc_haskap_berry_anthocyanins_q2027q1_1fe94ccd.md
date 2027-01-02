<!-- task_key=evidence_refresh:otc:haskap_berry_anthocyanins:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

Live NCBI PubMed surveillance (2024–2026, queried 2027-01-02), ClinicalTrials.gov registry checks, and FDA/EFSA regulatory screening found **no new standalone *Lonicera caerulea* (haskap berry) chronic human RCTs, no human RCT meta-analyses, and no human safety alerts** that would justify revising Tier 3.

### 1. Pre-fetched & existing evidence alignment
- **PMID 41470833** (*Nutrients*, Dec 2025; already in `current_pmids`): Narrative review comparing blueberries and haskap/blue honeysuckle for vascular endothelial health. Explicitly characterizes haskap berry research as mainly cell and animal models with early human data on vascular function, blood pressure, and physical performance — directly consistent with Tier 3.
- **Core standalone human evidence unchanged**: Existing records comprise the acute pilot dose-response study in older adults (PMID 30535796, 2019), endurance running performance study (PMID 35215430, 2022), the *L. caerulea* cardiometabolic systematic review (PMID 38929133, 2024), and the gut microbiome RCT protocol (PMID 42087172, May 2026).

### 2. Newly verified PubMed additions (`new_pmids`)
- **PMID 41901190** (*Nutrients*, Mar 2026; RCT): Double-blind crossover trial in 23 adults aged >50 years using AKB — a **multi-berry blend** (*Aronia melanocarpa*, *Lonicera caerulea*, *Vaccinium myrtillus*; >=25% anthocyanins, >=4.5% iridoids), 400 mg twice daily for 6 weeks with a 5-week washout. Reported preliminary improvements in selected visual-function outcomes (near contrast sensitivity, visual-field parameters) and exploratory shifts in circulating alphaA-/alphaB-crystallin, ALDH1A1, and TRPV4; antioxidant enzymes and AGEs were unchanged.
- **PMID 38612968** (*Nutrients*, Mar 2024; RCT): Earlier report on the same-sized presbyopia crossover cohort (n=23, >50 years, 17-week crossover with washout) evaluating the ternary AKB blend on visual acuity. Because both studies test a multi-berry extract and appear to represent related/overlapping cohort analyses, they cannot be counted as independent standalone haskap efficacy evidence.
- **PMID 39769201** (*Int J Mol Sci*, Dec 2024; RCT): 60-day trial (n=61 URTI-prone adults) of an ELA blend (*Echinacea purpurea*, *Lonicera caerulea*, *Aronia melanocarpa*) reporting lower URTI incidence (2 vs. 8; p = 0.044) and throat symptoms (8 vs. 16; p = 0.038). Confounded by *Echinacea* and *Aronia*.
- **PMID 39996766** (*Cells*, Feb 2025; in vitro): Primary human fibroblast study showing structure-, combination-, and cell line-dependent modulation of SIRT1 protein abundance and deacetylase activity by haskap phenolics (no effect on SIRT1 transcript or localization). Mechanistic only.

*(Additional context verified, outside `new_pmids` 4-item cap: PMID 42898042, Oct 2026 *J Food Sci*, PRISMA systematic review of cyanidin-3-O-glucoside broadly, not haskap-specific.)*

### 3. Clinical trial pipeline (no results posted yet)
- **NCT06546020** (protocol in PMID 42087172): `RECRUITING`, last updated 2025-04-02, no results.
- **NCT06764121** (hypertension and acuity in women): `ACTIVE_NOT_RECRUITING`, last updated 2025-12-04, no results.
- **NCT07119788** (cognitive health supplement): `RECRUITING`, last updated 2025-08-13, no results.

### 4. Safety, PK & regulatory watch
- **Human safety / regulators**: No FDA warning letters, recalls, or EFSA negative risk assessments were found; *L. caerulea* remains authorized as a traditional food under Regulation (EU) 2015/2283.
- **Hepatotoxicity query check**: All three PubMed hits (PMIDs 42251778, 38936574, 32250024) describe **hepatoprotective** rodent models, not liver injury.
- **Preclinical watchpoints**: Mouse data showed hepatic cyp2a4/cyp2a5 modulation and molecular docking of C3G/metabolites to human CYP2A13 (PMID 39770457, Nov 2024; clinical relevance untested). One *Galleria mellonella* invertebrate study reported toxicity from 20 µL fermented **unripe** honeysuckle brine (PMID 43253976, Dec 2026), a matrix distinct from ripe berry extracts/powders.

### Recommendation
Retain **Tier 3** and append PMIDs `41901190`, `39769201`, `38612968`, and `39996766` as contextual/blend/mechanistic references. Re-evaluate tier upon publication of results from NCT06764121, NCT06546020, or NCT07119788.

```json
{
  "new_pmids": [
    "41901190",
    "39769201",
    "38612968",
    "39996766"
  ]
}
```