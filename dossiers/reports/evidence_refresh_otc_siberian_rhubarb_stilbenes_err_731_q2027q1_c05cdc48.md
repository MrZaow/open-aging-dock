<!-- task_key=evidence_refresh:otc:siberian_rhubarb_stilbenes_err_731:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Watch Execution Note
Because the pre-fetched PubMed payload returned HTTP 429, live NCBI E-utilities queries (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) were run for `2024/01/01–2027/12/31` (41 records identified; clinical-type query returned 5 records), paired with targeted regulatory/safety web checks. All cited PMIDs were verified live via PubMed `esummary.fcgi`.

### Baseline Evidence Summary (`current_pmids`)
- **Efficacy meta-analysis**: `38646867` (*J Biomed Res*, 2024; PROSPERO CRD42023416808) pooled 4 studies (n = 390; 193 ERr 731 vs 197 control), reporting an MRS reduction of MD −15.12 (P < 0.001) while flagging potential bias and high heterogeneity.
- **Pivotal RCTs & long-term extension**: `16894335` (2006), `18978638` (2009), and `19161045` (2009) remain the foundational perimenopausal trials (note: older 2007 anxiety/well-being RCT `17213754` is also indexed on PubMed but omitted from `current_pmids`).
- **Safety & real-world data**: `40358648` (*Breast Cancer Res Treat*, 2025; German IQVIA Disease Analyzer, 1993–2022) found no excess breast cancer diagnosis in ERr 731 users vs non-users (5,686 vs 17,058; OR 1.01, 95% CI 0.81–1.26) or HRT users (2,616 vs 7,848; OR 0.96, 95% CI 0.69–1.33). `27547165` (2016) documented 124 AE reports across ~140 million German daily doses (mainly hypersensitivity and GI events). PK/metabolism are covered by `22452262` and `34363627`.

### Newly Verified PubMed Records (`new_pmids`)
- **PMID `42416823`** (*Front Pharmacol*, epub Jun 23, 2026; Heger PW, Meinert I, Hotz D): Reports a 12-week RCT (n = 112 perimenopausal women, aged 45–55, MRS ≥ 18, ERr 731 4 mg/day vs placebo) followed by a 52-week open-label extension (n = 89, evaluated every 13 weeks) for headache/migraine, dizziness, paresthesia, fluor vaginalis, and well-being. Symptom severity declined through week 52 (>90% reported "good" or "very good spirits"); dizziness remained significantly different between prior RCT groups (p = 0.0086). **Critical appraisal**: Uses descriptive statistics and exploratory t-tests, shares the core author group with historical/industry-linked ERr 731 publications, and may represent additional endpoints from the classic 112/89-woman perimenopausal cohort rather than an independent replication.
- **PMID `42973544`** (*Front Nutr*, epub Oct 19, 2026; Sun Z et al.): Narrative review (searched through July 31, 2026) summarizing small RCT signals for standardized rhapontic rhubarb preparations on perimenopausal psychological symptoms while calling for STRAW+10-staged trials.
- **PMID `41377590`** (*Front Aging*, epub Nov 25, 2025; Bolgova O et al.): Mini-review (48 studies, 2015–2025) noting rhapontic rhubarb among botanicals reducing vasomotor symptoms in aging women.
- **PMID `41508121`** (*Chin Med*, epub Jan 9, 2026; Liu S et al.): **Preclinical** study showing rhapontigenin (a major stilbene aglycone metabolite) reduced senescence markers (p16, p21, SA-β-Gal) in NIH3T3/IMR90 cells and improved physical function and liver senescence/fibrosis in aged mice (8 weeks) via SIRT1/autophagy. (A separate 2026 preclinical study, `43213785`, *Front Endocrinol (Lausanne)*, examined rhapontigenin in glucocorticoid-induced osteoporotic rats/BMSCs.)

### Safety & Regulatory Watch (2024–2026)
No new ERr 731-specific FDA, EFSA, or drug-induced liver injury (DILI) alerts were found. Regulatory scrutiny of rhubarb under EFSA hydroxyanthracene-derivative (HAD) opinions and EU Regulation (EU) 2021/468 (and *LiverTox* notes on crude anthraquinone *Rheum* species) targets anthraquinone/HAD-rich botanicals rather than purified stilbene-standardized ERr 731 (4 mg/day).

### Verdict Rationale
**CONFIRMED (Tier 2).** No safety reversal or independent large-scale human RCT on hard aging/longevity endpoints emerged in 2024–2026. The 2026 exploratory extension report (`42416823`), recent reviews, and preclinical rhapontigenin data remain consistent with Tier 2 for perimenopausal symptom relief.

```json
{
  "new_pmids": [
    "42416823",
    "42973544",
    "41377590",
    "41508121"
  ]
}
```