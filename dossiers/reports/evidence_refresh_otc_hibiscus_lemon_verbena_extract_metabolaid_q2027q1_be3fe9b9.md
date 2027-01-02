<!-- task_key=evidence_refresh:otc:hibiscus_lemon_verbena_extract_metabolaid:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Watch Summary (2024–2027-01)

Pre-fetched NCBI queries returned HTTP 429, so verification was performed directly against live NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`). All 8 existing PMIDs in `current_pmids` resolved cleanly, confirming **Tier 2** remains well-calibrated without needing an atlas copy rewrite.

### Existing Evidence Verification (`current_pmids`)
- **Meta-analysis — PMID 42191680 (*Nutr Diabetes*, May 2026):** Systematic review and meta-analysis of 11 RCTs (503 participants, 3–12 weeks) evaluating *Lippia citriodora* extract alone or combined with *Hibiscus sabdariffa*. Significant pooled reductions in body weight (WMD −2.09 kg), BMI (−0.70 kg/m²), fat mass (−0.62%), total cholesterol (−9.06 mg/dL), SBP (−8.59 mmHg), and DBP (−3.73 mmHg), plus HDL-C (+2.10 mg/dL). No significant effects on glycemic markers or other lipid fractions; heterogeneity generally low. Subgroup analyses suggested greater benefits in ≤8-week interventions, metabolic syndrome cohorts, and combined formulations.
- **Core human RCTs & PK/interaction base:** Appetite, body composition, and blood pressure RCTs remain verified — PMIDs **29862395** (*Food Funct* 2018), **30816148** (*Sci Rep* 2019), **31935957** (*Foods* 2020), **33810049** (*Molecules* 2021), and **34591168** (*Eur J Nutr* 2022) — alongside the *in vivo* simvastatin interaction study (**28925046**, *J Clin Pharm Ther* 2017) and the recent urinary metabolomics study after *Olea europaea*/*L. citriodora* intake (**43171519**, *J Agric Food Chem* Dec 2026; n = 25).

### Newly Identified PubMed Records (`new_pmids`, 2024–2026)
No new PubMed-indexed randomized controlled trial or meta-analysis of Metabolaid® (beyond already-tracked **42191680**) appeared in 2024–2026. Three relevant supporting records were verified live via NCBI E-utilities:
- **PMID 42514335 (*Nutrients*, Jul 2026 — Narrative Review):** Synthesizes 61 clinical studies (2012–2026) on plant-derived bioactives as adjuncts around GLP-1 pharmacotherapy, highlighting *Lippia citriodora*/*Hibiscus sabdariffa* combinations among extracts demonstrating clinically meaningful metabolic improvements.
- **PMID 42925973 (*Fitoterapia*, 2026 — Narrative Review):** Notes mild natriuretic/aquaretic cardiovascular properties of *Hibiscus sabdariffa* and flags potential interactions with standard diuretic therapy (hyperkalaemia, dehydration, altered drug absorption).
- **PMID 38397815 (*Antioxidants*, Feb 2024 — *In vitro* study):** Compares five phenolic plant matrices (including *H. sabdariffa* and *L. citriodora*) across antioxidant and enzyme-inhibition assays; preclinical only.

### Safety, Regulatory & Non-PubMed Context
- **Safety / Pharmacovigilance:** A targeted PubMed safety/hepatotoxicity search (2024–2027) and web check identified **no EFSA or FDA safety alerts, bans, or hepatotoxicity warnings** specific to Metabolaid® (*H. sabdariffa* + *L. citriodora*). Caution remains appropriate with antihypertensives, diuretics (PMID 42925973), and statins such as simvastatin (PMID 28925046).
- **Non-PubMed items (context only, not added as PMIDs):** A 2024 *Applied Sciences* RCT (DOI: `10.3390/app14093882`, Martínez-Rodríguez et al.) is not indexed in PubMed. Industry/regulatory press also reports Health Canada NPN `80151765` authorization (Nov 2026) covering satiety, weight-management, and healthy blood-pressure claims.

### Verdict Rationale
**CONFIRMED (Tier 2).** The flagship May 2026 meta-analysis (PMID 42191680) is already captured, no contrary human RCT or regulatory safety alert emerged, and newly verified PubMed items reinforce existing efficacy and drug-interaction framing rather than altering tier classification.

```json
{
  "new_pmids": [
    "42514335",
    "42925973",
    "38397815"
  ]
}
```