<!-- task_key=evidence_refresh:otc:balanced_deep_sea_water_mineral_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

Live NCBI PubMed (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) and regulatory web checks (through early January 2027) for **Balanced Deep-Sea Water Mineral Extract (BDSW)** and related deep-sea/microfiltered seawater interventions identified **no new meta-analyses, no hard-endpoint longevity or cardiometabolic trials, and no FDA/EFSA safety alerts**. Tier 3 remains accurate.

### Baseline Evidence Verification
All 8 existing `current_pmids` resolve on PubMed and reflect mixed, surrogate-driven human literature:
- **Metabolic/prediabetes & MetS:** `32085495` (2020 *Nutrients*, 8-week crossover RCT, 440 mL/d BDSW hardness 4000; lower fasting insulin, HOMA-IR, TC, LDL-C) and `42860741` (Sep 2026 *Phys Act Nutr*, 8-week RCT, n=56 randomized / 48 completed, 440 mL/d DSW ± Kinect exercise; waist circumference decreased in WG p=0.002, MetS score fell in EG p=0.004 and WEG p=0.002).
- **Gut health & hydration:** `32878045` (2020 *Nutrients*, n=98, RDSW hardness 1000, SCFAs/constipation), `35276942` (2022 *Nutrients*, n=82, MIU hardness 88, SCFAs/sIgA/equol), `30947727` (2019 *J Int Soc Sports Nutr*, acute recovery), and `36364871` (2022 *Nutrients*, systematic review on endurance hydration).
- **Context reviews:** `38130469` (2023 *SAGE Open Nurs*, prediabetes diet review) and `37487817` (2023 *Adv Nutr*, perspective reviewing the 1997 US IOM 350 mg/d supplemental Mg UL).

### Newly Verified Human Publications (added to `new_pmids`)
1. **Ham JY et al. (`39202546`, *Medicina (Kaunas)*, Aug 2024; 60(8), doi:10.3390/medicina60081265)** — 12-week double-blind RCT in impaired glucose tolerance (n=37 Mg-rich DSW mineral extract vs n=38 placebo; CRIS KCT0008695, *retrospectively registered* Aug 2023). Fasting insulin, C-peptide, HOMA-IR, QUICKI, HOMA-β, and Stumvoll ISI improved vs placebo, **but fasting glucose, postprandial glucose, HbA1c, and iAUC showed no significant between-group differences**. Note: abstract does not report adverse-event rates.
2. **Aragón-Vela J et al. (`38673531`, *J Clin Med*, Apr 2024; 13(8), doi:10.3390/jcm13082258)** — Acute randomized crossover in 19 trained male triathletes comparing Totum SPORT DSW (Quinton), isotonic placebo, and tap water. Peak isometric net force dropped post-triathlon in placebo (p=0.045) and tap water (p=0.026) but not DSW (p=0.121); **countermovement jump and overall sports performance did not improve**. Formulation differs from standardized BDSW hardness 4000.
3. **Babiloni-Lopez C et al. (`38255091`, *Healthcare (Basel)*, Jan 2024; 12(2), doi:10.3390/healthcare12020204)** — 32-week double-blind RCT in 93 postmenopausal women (mean age 70 y) combining elastic-band resistance training (RT) with microfiltered seawater (SW). Diastolic BP decreased in both SW groups (RT+SW p=0.002; CON+SW p=0.028); IL-6 decreased (p=0.003) and vitamin D increased (p=0.008) in RT+SW. No adverse hepatic or oxidative stress signals were observed. Formulation caveat: microfiltered seawater rather than BDSW extract.
4. **Juesas A et al. (`36981609`, *Int J Environ Res Public Health*, Mar 2023; 20(6), doi:10.3390/ijerph20064700)** — Companion report from the same 93-woman, 32-week cohort showing **non-significant differences between RT+SW and RT+placebo** on strength, BMD, body composition, and QoL, concluding RT rather than SW drove adaptations.

*Screened and excluded from `new_pmids`:* `39502204` (*Heliyon* Oct 2024, aged-mouse treadmill study, non-human), `42747526` and `36207156` (pediatric hypertonic seawater nasal sprays), `42662566` (laying hens), and environmental/microplastic papers.

### Safety & Regulatory Watch
- No FDA recalls, warning letters, or EFSA safety alerts specific to BDSW/DSW were identified for 2024–2026.
- Existing practical cautions remain valid: monitor supplemental magnesium against established ULs (`37487817`), exercise caution in chronic kidney disease or electrolyte-restricted patients, and verify contaminant filtration (heavy metals, microplastics).

### Rationale for Keeping Tier 3
The new human evidence replicates modest surrogate shifts (insulin sensitivity in prediabetes; diastolic BP/IL-6 alongside RT; isometric fatigue preservation) while highlighting null glycemic, performance, and strength-vs-placebo outcomes, small single-region cohorts, retrospective registration (`39202546`), and heterogeneous seawater formulations. Without large multicenter RCTs, standardized BDSW dosing, or hard clinical endpoints, upgrading to Tier 2 is not justified.

```json
{
  "new_pmids": [
    "39202546",
    "38673531",
    "38255091",
    "36981609"
  ]
}
```