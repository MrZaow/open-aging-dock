<!-- task_key=evidence_refresh:otc:dieckol_rich_ecklonia_cava_phlorotannin_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

Live NCBI PubMed (`esearch.fcgi` / `esummary.fcgi` / `efetch.fcgi`) watch for **2024–2026** (checked January 2, 2027) retrieved 87 records matching broad phlorotannin/*Ecklonia cava* queries (29 human-tagged, 4 clinical-trial/systematic-review hits), alongside targeted regulatory checks. Because the pre-fetched PubMed payload returned HTTP 429, all cited PMIDs below were verified directly via live NCBI E-utilities in this review.

### Baseline Evidence Check (`current_pmids`)
All 8 indexed PMIDs remain valid and accurately frame Tier 3:
- **Older metabolic RCTs & SR:** Lee & Jeon 2015 (`25608849`, AG-dieckol in pre-diabetes), Shin et al. 2012 (`21717516`, overweight lipids/anthropometrics), Kim et al. 2020 (`32422870`, urinary metabolomics), Almutairi et al. 2023 (`36789057`, pre-diabetes glucose/insulin), and Murray et al. 2018 (`28414549`, human marine polyphenol SR).
- **Recent indexed items:** Shin et al. 2024 (`39590780`, Sprague-Dawley rat IV/oral PK confirming low oral bioavailability and rapid clearance of dieckol and PFF-A); EFSA NDA Panel 2017 (`32625298`, novel-food safety evaluation); and Ali et al. 2026 (`42943001`, *Nutrients*, Oct 2026 crossover RCT in `n = 12` trained male cyclists given acute 263 mg *E. cava* extract: slightly higher overall blood glucose, 4.23 ± 0.23 vs 4.02 ± 0.33 mmol/L, MD 0.213 mmol/L, 95% CI 0.046–0.379, p = 0.023, treatment × time p = 0.939; null for lactate/HR/VO2/RER [all p ≥ 0.096], peak power [p = 0.832], and mean power [p = 0.167]).

### New 2024–2026 PubMed Records (`new_pmids`, not in `current_pmids`)
1. **PMID `41523268`** — Woo et al., *Food Sci Nutr*, 2026 Jan (epub Jan 9): Multicenter, double-blind, placebo-controlled RCT (`n = 106`, 1:1, twice daily for 12 weeks) of an *Ecklonia cava* Kjellman + *Chrysanthemum indicum* extract complex (EEC) for respiratory health. Improved BCSS (total, breathlessness, sputum), FEV1, and VAS (cough, sputum); no significant difference in SGRQ or mMRC; no severe adverse events or clinically significant safety changes. **Why no tier upgrade:** co-formulated with *C. indicum* and targets respiratory symptom relief rather than isolated dieckol-rich extract or aging/cardiometabolic endpoints.
2. **PMID `38749056`** — *Nutr Rev*, 2025 Feb (PROSPERO CRD42022378484): Systematic review and meta-analysis of 11 human RCTs (10 parallel, 1 crossover) on dietary seaweed (including fucoxanthin, alginates, fucoidans, and phlorotannins) in overweight/obese adults. Favored seaweed at ≥8 weeks for BMI (SMD −0.40 kg/m², 95% CI −0.65 to −0.16, p = 0.0013), % fat mass (SMD −1.48%, 95% CI −2.66% to −0.30%, p = 0.0138), total cholesterol (SMD −7.72 mg/dL, 95% CI −12.49 to −2.95, p = 0.0015), and LDL-C (SMD −7.33 mg/dL, 95% CI −11.64 to −3.02, p < 0.001), with **no significant effect on glucose metabolism**. **Why no tier upgrade:** heterogeneous seaweed classes/bioactives, not specific to dieckol-rich *E. cava*.
3. **PMID `40141845`** — Amini et al., *Life (Basel)*, 2025 Mar 20: Pilot RCT (`n = 20` males, Norwood grade 2–3 androgenetic alopecia) of an exosome formulation containing *E. cava* and *Thuja orientalis* (ECPE) vs 0.9% NaCl placebo (bi-weekly × 4 sessions). Week-16 hair count change favored ECPE (Wilcoxon W = 86.5, p = 0.006; Cliff's Delta 0.73, 95% CI 0.41–0.89; median 9.5 [IQR 16.88] vs 1.5 [IQR 3.00]), with no notable adverse effects. Small, multi-active pilot outside oral longevity scope.
4. **PMID `42646459`** — Zeb & Jordheim, *Mar Drugs*, 2026 Jul 26: Review of brown seaweed phlorotannins, aging-related bioactivities, and selective quantification (moving beyond non-specific Folin-Ciocalteu assays toward qNMR). Reinforces major translational barriers: poor standardization, uncertain oral bioavailability, matrix interference, and insufficient clinical validation.

*(Additional verified preclinical context not added to `new_pmids` due to the 4-PMID cap: `42650225`, Antioxidants 2026 Jul, vertebrate in vivo oxidative-stress SR/MA [22 studies] noting unclear SYRCLE risk-of-bias reporting and no direct human extrapolation; `43070814`, Chem Biodivers 2026 Nov, antihypertensive preclinical SR concluding clinical trials remain needed.)*

### Safety & Regulatory Watch
- No new EFSA or US FDA safety alert, recall, hepatotoxicity signal, or thyroid/iodine restriction was identified for *E. cava* phlorotannins in 2024–2026.
- EU Novel Food status (EFSA NDA opinion `32625298`; Commission Implementing Regulation (EU) 2018/460) remains unchanged, and recent human RCTs (`41523268`, `40141845`, `42943001`) reported no severe or notable adverse events.

### Rationale for Retaining Tier 3
No standalone, well-powered human RCT on isolated dieckol-rich *E. cava* extract has delivered replicated hard aging or cardiometabolic outcomes, no dedicated *E. cava*/dieckol meta-analysis exists, oral bioavailability/standardization limitations persist (`39590780`, `42646459`), and the newest acute monotherapy RCT (`42943001`) was null on performance endpoints. Tier 3 remains accurate.

```json
{
  "new_pmids": [
    "41523268",
    "38749056",
    "40141845",
    "42646459"
  ]
}
```