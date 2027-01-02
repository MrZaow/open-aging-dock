<!-- task_key=evidence_refresh:otc:diosgenin_rich_yam_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

**Scope & Method:** Because the pre-fetched PubMed payload returned `HTTP Error 429`, live verification was executed directly against NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) covering 2024–2026 (plus 2018–2027 cognitive-trial check). Web search was unavailable due to quota exhaustion (HTTP 429), so external agency advisories outside PubMed indexing could not be independently scraped during this cycle.

#### 1. Comparison Against Current Tier 3 Evidence
- **Cognitive aging (unchanged, unreplicated):** No randomized or clinical cognitive/memory/RBANS trials of diosgenin or yam extract were indexed in PubMed after the single crossover pilot (`PMID 29064406`, *Nutrients* 2017; n=28, 12 weeks in olive-oil softgels).
- **Standalone OTC RCTs remain small or null:** `PMID 36217795` (*Nutr Health* 2024; n=10 crossover, *D. esculenta* 300 mg/day) showed reductions in PGE2, COX-2, VAS menstrual pain, and DRSP scores. `PMID 40781783` (*J Int Soc Sports Nutr* 2025; n=28 resistance-trained men, n=24 completers) found no training benefit over placebo and exposed severe label failure (LC-MS/MS: <1% claimed 20-hydroxyecdysone, 10.4% claimed diosgenin; no C2C12 activity).
- **Multi-ingredient RCTs cannot isolate diosgenin:** `PMID 39400265` (n=72 knee OA, GJ 191 blend containing *Dioscorea*) showed no significant between-group WOMAC pain or stiffness benefit vs placebo. `PMID 41763617` (n=90 older adults with diabetic sarcopenia) tested an 8-herb paste (Shenqi paste containing *D. opposita*), non-attributable to diosgenin.

#### 2. Newly Verified PMIDs (added in `new_pmids`)
- **`41373986`** (*Nutrients*, Nov 2025 — pilot clinical study): Single-arm combination of *Dioscorea villosa* (600 mg/day; 120 mg diosgenin), α-lactalbumin (100 mg), and vitamin D (50 μg) for 6 months in n=24 women (ages 22–34) with PCOS phenotype D. Eumenorrhea reached 50% at 6 months (vs 0% baseline), with LH/FSH/ratio shifts and lower insulin/HOMA at 3 months; no adverse events reported. Too small, uncontrolled, and confounded by co-ingredients to alter Tier 3.
- **`42966154`** (*Phytomedicine*, Nov 2026 — review): Synthesizes intestinal microbial β-glucosidase conversion of dioscin to lipophilic diosgenin, poor oral bioavailability, and gut-microbiota variability ("diosgenin metabotypes"), reinforcing largely preclinical ADME limitations already flagged by `23970424` and `42163995`.
- **`41461207`** (*Planta Med*, Jul 2026 — systematic review): Evaluates *Dioscorea bulbifera* (air potato), highlighting hepatotoxicity driven by furanoid diterpenoids (diosbulbin B, 8-epidiosbulbin E acetate), additional nephrotoxicity/cardiotoxicity/GI/thyroid risks in unstandardized preparations, and the complete absence of human trials. Corroborated by `41655723` (*J Ethnopharmacol* 2026) and genus review `38552992` (2024). This is a **species-adulteration/QC risk**, distinct from edible/standardized diosgenin-rich yam extracts.
- **`42963866`** (*Gynecol Endocrinol*, Dec 2026 — retrospective study): n=28 reproductive-age breast cancer survivors with *BRCA* mutation (mean age 44.0 ± 5.5 y) treated with a phyto-progestin mix (*D. villosa*, *Vitex agnus-castus*, *Turnera diffusa*; mean 19.2 ± 15.5 mo). Induced menses in 27/28 (96.4%) and endometrial thickness <5 mm in 100% within 45 days; 3/28 (10.7%) experienced loco-regional recurrence over mean 42.2 ± 12.6 mo follow-up. Authors emphasize oncological safety requires further evaluation.

#### 3. Safety & Watch Summary
No new PubMed-indexed DILI case reports or regulatory bans emerged for edible diosgenin-rich yam extract during 2024–2026 (preclinical rat toxicity of modified excipient DPGS in `PMID 42480106` showed NOAEL >2000 mg/kg/day). However, two practical caveats remain relevant for ongoing monitoring: (1) strict botanical identity/potency verification to exclude *D. bulbifera* (diosbulbin B) and under-dosed products (`40781783`), and (2) caution in hormone-sensitive cancer populations given the unresolved oncological safety caveat in `42963866`. Overall evidence remains squarely **Tier 3 — CONFIRMED**.

```json
{
  "new_pmids": [
    "41373986",
    "42966154",
    "41461207",
    "42963866"
  ]
}
```