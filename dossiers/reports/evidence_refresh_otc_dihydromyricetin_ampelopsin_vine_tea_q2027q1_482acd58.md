<!-- task_key=evidence_refresh:otc:dihydromyricetin_ampelopsin_vine_tea:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

A targeted 90-day PubMed watch (`esearch`/`esummary`/`efetch`, covering 2024–early 2027 with focus on Jul 2026–Jan 2027) and regulatory web check found **no new human randomized controlled trials (RCTs), no DHM-specific human meta-analyses, and no clinical safety or regulatory alerts** that would justify revising Tier 3 or the current core verdict for dihydromyricetin (DHM, ampelopsin, *Ampelopsis grossedentata* / vine tea).

### Comparison Against Existing Atlas Evidence
The existing reference list already captures the key human clinical evidence available to date:
- **RCTs:** NAFLD monotherapy trial (`26032587`, *Pharmacol Res* 2015), T2DM *A. grossedentata* trial (`30089792`, *Eur J Clin Nutr* 2019), and the double-blind, placebo-controlled MASLD RCT (`41612982`, *Ann Gastroenterol* Jan–Feb 2026; n=55 randomized, 9 early withdrawals; 300 mg/day DHM combined with vitamins C/E and choline for 12 months; ALT/GGT normalization 35% vs 5%, P=0.028). Because `41612982` is small and multi-ingredient, it supports retaining Tier 3 pending larger monotherapy trials.
- **Alcohol/hangover literature:** Narrative systematic review of alcohol-attributed conditions (`42514290`, *Nutrients* Jul 2026; 22 studies including 2 clinical, no meta-analysis) and an observational cohort of a DHM + L-cysteine multi-ingredient product (`42588049`, *Nutrients* Jul 2026; n=90 adults).
- **PK/DDI baseline:** Rat PK (`27951743`), in vitro human CYP inhibition (`28614988`), and albumin/CYP2C9/2C19/3A4/OATP1B1/2B1 interaction profiling (`39344282`).

### Newly Verified PubMed Records Added (`new_pmids`)
- **PMID `40416369` (*Front Nutr*, 2025):** Bayesian network meta-analysis of 54 RCTs (3,132 participants) evaluating 13 dietary polyphenols in NAFLD. DHM was highlighted for LDL-C reduction (SUCRA 73.22%), but authors explicitly call for larger RCTs, bioavailability improvements, and clearer safety profiling.
- **PMID `42022551` (*Front Nutr*, 2026):** PRISMA 2020 preclinical systematic review and meta-analysis (PROSPERO CRD420251119087; 14 controlled murine MASLD/NAFLD studies). Confirms favorable hepatic lipid, enzyme (ALT/AST/ALP), glycemic, inflammatory, and pAMPK/AMPK effects, with moderate-to-high heterogeneity and explicit need for clinical dose/bioavailability trials.
- **PMID `42625734` (*Front Pharmacol*, 2026):** Dose- and duration-stratified preclinical NAFLD meta-analysis (PROSPERO CRD420251124831; 13 studies, 14 experiments, 316 animals). Reports metabolic improvements alongside persistently high heterogeneity.
- **PMID `42568500` (*Front Pharmacol*, 2026):** Translational review of 33 single flavonoids in MASLD underscoring poor oral bioavailability and insufficient human clinical validation.

### Triage of Pre-Fetched 90-Day Batch & Other Recent Hits
- The 8 pre-fetched late-2026 records contain no human clinical or toxicity evidence: `43028092` (mouse exercise-induced hepatic dysfunction) and `42836020` (HO-1/bilirubin cardiovascular review) are preclinical/mechanistic, while `43005472`, `42981838`, `42908502`, `42810095`, `42720127`, and `42650484` cover food packaging films, broiler/chicken models, antibacterial assays, unrelated nanoparticles, and fruit metabolomics.
- Additional late-2026 live PubMed checks noted a *C. elegans* healthspan study (`42939825`, *Antioxidants*, Sep 2026), an in vitro artifact caution regarding EV-A71 3C protease fluorescence quenching (`42584567`, *Med Chem Res*, Aug 2026), and a corrigendum to a mouse cyclophosphamide hepatoprotection study (`42729474`, *Pharm Sci Adv*, Dec 2026). None represents a human clinical signal or toxicity alert.

### Safety & Regulatory Watch
No new human hepatotoxicity case reports, serious adverse-event signals, FDA recalls/alerts, or EFSA bans were found. Existing in vitro CYP/OATP drug-interaction cautions (`28614988`, `39344282`) and EU Novel Food framework considerations (Regulation (EU) 2015/2283 for non-traditional isolated extracts) remain appropriate. Tier 3 stands confirmed.

```json
{
  "new_pmids": [
    "40416369",
    "42022551",
    "42625734",
    "42568500"
  ]
}
```