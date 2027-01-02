<!-- task_key=evidence_refresh:otc:labisia_pumila_standardized_extract_skf7:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict Rationale: Tier 3 Confirmed

Live 90-day surveillance across **NCBI PubMed**, **Europe PMC**, **ClinicalTrials.gov v2**, and **OpenFDA** covering 2024 through early 2027 (including the botanical synonym *Marantodes pumilum* and common name *Kacip Fatimah*) found **no newly published human RCTs, meta-analyses, Phase 2/3 registrations, or new regulatory safety alerts** that warrant upgrading or downgrading **Labisia pumila Standardized Extract (SKF7®)** from **Tier 3**.

### Database & Regulatory Check (2024–early 2027)
- **NCBI PubMed (2024–2027):** 9 hits for `Labisia pumila` / `SKF7` / `Kacip Fatimah` and 7 hits for `Marantodes pumilum` (overlapping). Zero human interventional trials or meta-analyses; existing human trials remain `PMID 37551550` (2023 Phase 2 RCT), `PMID 33061884` (2020 combination RCT), `PMID 25000151` (2014 RCT), and `PMID 22701504` (2012 pilot study), all already indexed.
- **ClinicalTrials.gov v2:** 3 total studies, all `COMPLETED` with no updates since May 2023 — `NCT04557267` (SKF7 obesity, 2020–2021), `NCT05851599` (SKF7 obesity, 2020–2021, last updated 2023-05-09), and `NCT02269891` (Nu Femme combination menopausal trial, 2014–2018).
- **Safety & Regulatory (EFSA / OpenFDA / Case Reports):** No follow-on *EFSA Journal* opinions after `PMID 36381124` (Nov 2022, which capped safe intake of the hydroalcoholic *L. pumila* novel food extract at **5 mg/kg bw/day ≈ 350 mg/day** for non-pregnant, non-lactating adults — half the **750 mg/day** dose used in `PMID 37551550`). The 2024 case report of primary uterine rupture alongside abruptio placentae (`PMID 38283596`) is already indexed. OpenFDA `food/enforcement.json` and `food/event.json` returned no matching records (HTTP 404). No new clinical case reports of hepatotoxicity or serious adverse events were identified. *(Note: external web search was rate-limited [HTTP 429], so checks relied on direct biomedical/regulatory APIs above.)*

### Newly Indexed Context PMIDs (Non-Clinical / Reviews)
Four peer-reviewed, PubMed-verified additions are logged in `new_pmids` for completeness without altering clinical tiering:
1. **`41879897`** (*Biogerontology*, Mar 2026): *L. pumila* **polysaccharides** extended lifespan, locomotor activity, and stress tolerance in *C. elegans* and *D. melanogaster* via DAF-16/SOD-3-linked hormetic pathways — noteworthy aging-biology signal, but strictly invertebrate and chemically distinct from hydroethanolic SKF7®.
2. **`40649931`** (*Int J Mol Sci*, Jun 2025, Review): Comprehensive *Marantodes pumilum* review highlighting phytoestrogenic, bone, anti-obesity, anti-inflammatory, and cardiovascular findings while concluding further clinical validation is required.
3. **`38971345`** (*J Ethnopharmacol*, Jan 2025, Review): Comprehensive *L. pumila* review cataloging 102 phytochemicals, pharmacology, traditional uses, and toxicology.
4. **`39261916`** (*BMC Complement Med Ther*, Sep 2024): *In vitro* study testing the standardized **SKF7®** extract directly (SARS-CoV-2/3CL protease inhibition and LPS-induced TLR4 inhibition, EC50 16.19 µg/mL); strictly preclinical.

Other screened 2024–2027 entries were preclinical or analytical (e.g., `40430554` and `37219787` rat bone models; `40332375` and `38398785` cancer cell lines; `42810031` ATR-FTIR authentication ahead of print) and do not alter human evidence weight. Unreviewed 2026 preprints seen in Europe PMC were excluded from `new_pmids`.

### Summary of Anchor Evidence & Tier 3 Stability
The core clinical signal remains modest and dose-tensioned: `PMID 37551550` (N = 133, multicenter Phase 2 DB-PCT) showed percentage-change reductions vs. placebo at **750 mg/day** SKF7® for BW (−2.915%, CI: −4.546 to −1.285), BMI (−2.921%, CI: −4.551 to −1.291), WC (−2.187%, CI: −3.784 to −0.589), and WHtR (−2.294%, CI: −3.908 to −0.681; p < 0.01), exceeding the EFSA 350 mg/day safety ceiling (`PMID 36381124`). With zero new human RCTs or regulatory shifts, **Tier 3 is confirmed**.

```json
{
  "new_pmids": [
    "41879897",
    "40649931",
    "38971345",
    "39261916"
  ]
}
```