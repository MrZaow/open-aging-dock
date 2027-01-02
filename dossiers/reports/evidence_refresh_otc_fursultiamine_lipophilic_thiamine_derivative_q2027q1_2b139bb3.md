<!-- task_key=evidence_refresh:otc:fursultiamine_lipophilic_thiamine_derivative:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

Live NCBI PubMed (`esearch.fcgi` / `esummary.fcgi` / `efetch.fcgi`), EuropePMC, ClinicalTrials.gov v2, and OpenFDA checks were executed directly after the pre-fetched PubMed call encountered HTTP 429. **No new human RCTs, systematic reviews, meta-analyses, or oral OTC safety alerts** on fursultiamine (thiamine tetrahydrofurfuryl disulfide, TTFD) were published in 2024–2026. Existing Tier 3 status remains accurate.

### Existing Evidence Base (Unchanged)
- **Pharmacokinetics:** Crossover single-dose RCT in healthy Korean males (n=24/group; PMID `27707509`, 2016) showed higher plasma/hemolysate thiamine AUC vs benfotiamine (116.6% / 137.5%) and >300% higher plasma AUC vs thiamine nitrate, alongside a 3-subject first-in-human `[11C]TTFD` PET study (PMID `33812058`, 2021).
- **Clinical Efficacy:** Evidence remains limited to small, heterogeneous studies—null 4-day high-dose cycling performance crossover RCT (n=14, 1 g/d; PMID `9202948`, 1997), small 4-week anti-fatigue crossover study (n=9 women, 10 mg/kg; PMID `25566430`, 2013), and a 12-week open-label Alzheimer's study (100 mg/d; PMID `8815393`, 1996).
- **Mechanism (Already Tracked):** PMID `39302148` (2025, *Biofactors*) is already in `current_pmids` (thioredoxin/glutathione reduction of thiamine disulfides and Nrf2/NQO1/TrxR activation in Caco-2 cells). Preclinical comparators (`18549472`, `20385653`) remain unchanged.

### New 2024–2026 Findings
- **Clinical Case Reports (Parenteral Hospital Use):**
  - **PMID `42476772`** (2026, *Intern Med*, Ishikawa et al.): Refeeding syndrome in an older adult woman treated with high-dose **intravenous** fursultiamine for Wernicke encephalopathy; total caloric load including **glucose in the IV infusion** exceeded recommended limits despite oral restriction. Formulation-specific parenteral caveat, not an oral OTC supplement alert.
  - **PMID `41281732`** (2025, *Surg Case Rep*, Oki et al.): Postoperative Wernicke encephalopathy post-lobectomy (75-year-old woman) resolved gradually after IV fursultiamine replacement.
- **Preclinical & In Silico Studies:**
  - **PMID `40008856`** (2024, *J Physiol Sci*, Hata et al.): Acute TTFD injection in rats promoted arousal, reduced slow-wave and REM sleep, and increased physical activity via medial prefrontal cortex dopaminergic regulation. Preclinical only, though worth watching for potential sleep-timing effects in humans.
  - **PMID `40429641`** (2025, *Int J Mol Sci*, Jiang et al.): Molecular dynamics screen of 1,031 FDA-approved drugs identified fursultiamine among five PD-L1 binding hits with in vitro A549 cytotoxicity (pivmecillinam was lead candidate).
- **Adjacent Allithiamine Context (Not Added to `new_pmids`):** Preclinical 2026 papers tested allithiamine in *Drosophila* and mice (PMID `42421918`, *Front Nutr*) and an allithiamine garlic complex in mice (PMID `43092882`, *Nutrients*), reinforcing thiamine-disulfide biology without supplying human outcome data.

### Registry, Acronym Filtering & Pharmacovigilance
- **ClinicalTrials.gov v2:** Only 1 registered study (`NCT02423811`, esophageal squamous cell carcinoma + chemoradiotherapy), completed and last updated 2019-03-13.
- **Excluded Acronym Collisions:** PubMed RCT hits `38320501` (2023), `35843776` (2022), and `32336645` (2020) matched unrelated oncology endpoint acronyms ("TTFD"), not fursultiamine.
- **Safety Surveillance:** OpenFDA returned no drug enforcement recalls for fursultiamine. FAERS lists 411 cumulative spontaneous reports across all years (56 received 2024–2026); top terms include decreased appetite (20), pneumonia (19), diarrhoea (18), hepatic function abnormal (17), condition aggravated (16), nausea (15), off label use (15), pyrexia (15), liver disorder (14), and dehydration (12)—uncontrolled, heavily confounded reports without causality or denominator data. Note prior 2023 IV case report of anaphylaxis to thiamine disulfide phosphate with skin-test cross-reactivity to fluthiamine hydrochloride (PMID `37460290`, *Arerugi*).

### Recommendation
Keep **Tier 3 (OTC)**. Add the 4 verified 2024–2026 TTFD/fursultiamine PMIDs (`42476772`, `40008856`, `41281732`, `40429641`) to the watchlist; revisit tier only if a controlled human RCT on aging, cognition, fatigue, or sleep architecture is published.

```json
{
  "new_pmids": [
    "42476772",
    "40008856",
    "41281732",
    "40429641"
  ]
}
```