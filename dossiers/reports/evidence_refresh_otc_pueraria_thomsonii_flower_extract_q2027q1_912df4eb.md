<!-- task_key=evidence_refresh:otc:pueraria_thomsonii_flower_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3, OTC)

A 90-day living-evidence watch on **Pueraria thomsonii Flower Extract** (*Puerariae Flos*, OTC) confirms that **Tier 3** remains appropriate. Neither the pre-fetched 2024–2026 PubMed feed (0 hits) nor live NCBI PubMed E-utilities queries (2024–2027, checked 2027-01-02) identified any new standalone human RCT, meta-analysis, or hepatotoxicity/safety alert specific to *P. thomsonii* flower extract.

### Baseline Human Evidence (Current PMIDs Verified)

All 8 existing `current_pmids` were verified via `esummary.fcgi`. Clinical efficacy still rests on three older, small-to-moderate trials:
- **Visceral fat / BMI (PMID 22878195, 2012, *Biosci Biotechnol Biochem*)**: 12-week RCT in 81 obese Japanese adults (BMI ≥ 25 kg/m²); 200 mg or 300 mg/day *P. thomsonii* flower extract reduced BMI via visceral fat area reduction, with no subcutaneous fat reduction.
- **Menopausal hot flashes & bone markers (PMID 33105861, 2020, *Nutrients*)**: 12-week RCT (n = 84) of a kudzu flower + mandarin peel mixture (1,150 mg/day); attenuated hot flash scores (p = 0.041) and severity (p < 0.001), lowered CTx (p = 0.027), with no serious adverse events or hormonal changes. Note: combination extract, not isolated flower extract.
- **Acetaldehyde kinetics (PMID 12395916, 2002, *Int J Clin Pharmacol Res*)**: dried *P. thomsonii* flower extracts increased blood acetaldehyde elimination rate constant in humans without altering blood ethanol elimination.
- Supporting preclinical/PK references (`31212773`, `24245900`, `25045319`, `35807350`, and `40008132` [2025 *Front Pharmacol* in vitro CYP2E1/CYP3A4 metabolism of tectorigenin]) remain consistent with existing framing.

### Newly Added References (`new_pmids`)

Four PubMed-verified *Puerariae Flos* / tectoridin references not currently tracked are flagged to strengthen background context (none warrant a tier change):
- **PMID 36621660** (2023 Apr 24, *J Ethnopharmacol*, Systematic Review): *Oriental traditional herbal Medicine--Puerariae Flos: A systematic review.* Covers *P. lobata* and *P. thomsonii* dried flowers (39 flavonoids, 19 saponins, 25 volatile oils), Japanese fat-lowering functional foods, pharmacology, toxicology, and the need for further clinical translation.
- **PMID 42198377** (2026 Apr 29, *Pharmaceuticals (Basel)*, Review): *From Nature to Pharmacy: A Review of Tectoridin for Modern Therapeutics.* Summarizes PK, pharmacology, and toxicity of tectoridin (a key *Puerariae Flos* isoflavone glycoside also present in *Belamcanda*/*Iris*), noting relative safety in medicinal food contexts alongside limited comprehensive in vivo toxicity data.
- **PMID 41328621** (2025 Dec 10, *J Agric Food Chem*): Mechanistic rat study showing *Puerariae Flos*-derived tectoridin alleviates acute ethanol-induced ataxia via its BBB-permeable aglycone tectorigenin targeting cerebellar adenosine A1 receptors.
- **PMID 42431285** (2027 Jan 10 / epub 2026 Jul 10, *J Ethnopharmacol*): Preclinical mouse study of *Flos Puerariae* (*P. lobata* flower) + *Semen Hoveniae* against acute alcohol-induced liver injury via CYP2E1/ROS, IL-11, and PI3K/AKT/mTOR pathways.

### Distinguishing Non-Flower Kudzu Clinical Trials (Excluded from `new_pmids`)

Several 2024–2026 kudzu trials appeared in broader PubMed searches and were intentionally **excluded** from `new_pmids` to avoid species/plant-part conflation:
- **PMID 42978081** (2026 Nov 4, *Am J Psychiatry*; `NCT03709043`): Phase 2b RCT (n = 120) of as-needed 2 g "standardized kudzu" for binge drinking in AUD (ITT IRR = 0.73, 95% CI 0.54–0.99; no serious related AEs). Neither PubMed nor ClinicalTrials.gov specifies *P. thomsonii* flower extract.
- **PMID 42779941** (2026 Dec, *Drug Alcohol Depend Rep*): Small 8-week RCT (n = 19) of NPI-031 (750 mg isoflavones/day) in treatment-seeking AUD; no superiority over placebo, no safety concerns.
- **PMID 38879879** (2024 Oct, *Clin Nutr ESPEN*) and **PMIDs 39767027 / 39766963** (2024 Dec, *Foods*): Multi-ingredient *P. lobata* / puerarin or *Hovenia dulcis* combinations.

### Safety & Source Limitations

No PubMed-indexed *P. thomsonii* flower hepatotoxicity (DILI/HILI) case reports or clinical safety withdrawals appeared in 2023–2027 searches. ClinicalTrials.gov (`NCT04861376`, completed *P. lobata* vs *P. thomsonii* granules for mild dyslipidemia) showed no new flower-extract RCT signal. External web search returned HTTP 429 during this run, so verification relied directly on live NCBI PubMed E-utilities and ClinicalTrials.gov API v2; non-indexed regulatory notices were not externally scraped.

```json
{
  "new_pmids": [
    "36621660",
    "42198377",
    "41328621",
    "42431285"
  ]
}
```