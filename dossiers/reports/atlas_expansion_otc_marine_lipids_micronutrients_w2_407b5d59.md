<!-- task_key=atlas_expansion:otc:marine_lipids_micronutrients:w2 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 2 Expansion Rationale (`marine_lipids_micronutrients`)

This wave expands the atlas beyond existing marine/lipid and micronutrient entries (such as Calanus oil, OM3-MAG, SPM-enriched marine lipids, green-lipped mussel oil, scallop plasmalogens, delta-tocotrienol, fucoxanthin, MK-4, sucrosomial iron, zinc L-carnosine, plant stanol esters, and gamma-oryzanol) without duplicating core staples. All 12 PMIDs below were live-verified via NCBI E-utilities (`esummary.fcgi` and `efetch.fcgi`), carry `Humans` MeSH indexing, and have zero retraction notices.

### 1. Specialized Marine, Microalgal & Esterified Lipid Fractions
- **Herring Roe Oil (Phospholipid Omega-3)** — PMID `27151222` (Cook et al., 2016, *Prostaglandins Leukot Essent Fatty Acids*): Distinct DHA-rich (3:1 DHA:EPA) phospholipid fraction. In a randomized crossover trial (n=32, TAG 100–399 mg/dL), acute 0–12 h plasma phosphatidylcholine EPA, DHA, and EPA+DHA net iAUC were higher than TAG fish oil (p<0.01); after 2 weeks daily intake, fasting PC EPA+DHA rose ~2.8–3.0-fold in both arms with no between-group difference (p=0.422).
- **Nannochloropsis Polar-Lipid EPA** — PMID `32585854` (Rao et al., 2020, *Nutrients*): DHA-free (>25% EPA, >15% polar lipid) microalgal extract. In a 12-week RCT (n=120 healthy adults, 1 g/day), Omega-3 Index increased from 4.96% to 5.75% and VLDL cholesterol fell 25% vs placebo without increasing LDL.
- **Ahiflower Oil (Buglossoides arvensis)** — PMID `28287415` (Lefort et al., 2017, *Nutrients*): Stearidonic acid-rich (20% SDA) plant omega-3 precursor. A 28-day RCT (n=88) increased plasma and mononuclear cell ALA, ETA, EPA, and DPA dose-dependently (p<0.05; DHA unchanged) and raised LPS-stimulated IL-10 at the 100% dose.
- **Cetylated Fatty Acids (CFA)** — PMID `12180734` (Hesslink et al., 2002, *J Rheumatol*): Oral esterified fatty acid complex. In 64 adults with chronic knee OA over 68 days, CFA improved knee flexion (+10.1° vs +1.1°, p<0.001) and Lequesne score (-5.4 vs -2.1, p<0.001), with no extension change.

### 2. Fat-Soluble Xanthophyll Carotenoids
- **Meso-Zeaxanthin** — PMID `29053808` (Akuffo et al., 2017, *Invest Ophthalmol Vis Sci*): Central macular carotenoid distinct from lutein and zeaxanthin. In n=121 nonadvanced AMD patients, adding 10 mg meso-zeaxanthin to AREDS2 (25 mg zinc) yielded significant contrast-sensitivity (P=0.013) and macular-pigment gains (P<0.0005) over time that were statistically comparable to the non-MZ arm (P=0.881).
- **Beta-Cryptoxanthin** — PMID `37242207` (Tan et al., 2023, *Nutrients*): Provitamin A xanthophyll. An 8-week RCT in 90 healthy women (3 or 6 mg/day) confirmed safety, tolerability, and dose-responsive plasma elevation (6.0 and 9.0 vs 0.4 µmol/L placebo, p<0.001) without altering retinol or other carotenoids.

### 3. Bioavailable Trace-Mineral Forms
- **Choline-Stabilized Orthosilicic Acid** — PMID `18547426` (Spector et al., 2008, *BMC Musculoskelet Disord*): Bioavailable silicon form. Over 12 months in 136 completers (184 randomized osteopenic women) receiving Ca/Vit D3, 6 and 12 mg Si/day increased PINP vs placebo without significant lumbar spine BMD change or treatment-related adverse events.
- **Calcium Fructoborate** — PMID `24940052` (Pietrzkowski et al., 2014, *Clin Interv Aging*): Boron-fructose complex. In a 14-day RCT (n=60, 110 mg twice daily), MPQ and WOMAC knee-discomfort scores improved significantly by day 14 (-8.9 and -13.73 vs placebo, P<0.0001).
- **Se-Methyl-L-Selenocysteine** — PMID `28412747` (Marshall et al., 2017, *Oncotarget*): Organoselenium alternative to selenomethionine. In an 84-day Phase I randomized PK trial (n=29 selenium-replete men), no toxicity occurred; selenomethionine raised total blood selenium more, and neither markedly altered SEPP1 or GPX.
- **Chromium Dinicocysteinate** — PMID `22674882` (Jain et al., 2012, *Mol Nutr Food Res*): Chromium-niacin-L-cysteine complex. In 74 completers (100 randomized T2D adults, 3 months), CDNC reduced insulin resistance (p=0.02), insulin (p=0.01), protein oxidation (p=0.02), and TNF-alpha (p=0.01) vs baseline, unlike chromium picolinate; HbA1c and glucose were unchanged.

### 4. Dietary Sterols & Polar-Lipid Matrices
- **Avocado-Soybean Unsaponifiables** — PMID `31328413` (Simental-Mendía et al., 2019, *Int J Rheum Dis*): Standardized phytosterol/unsaponifiable lipid fraction. A meta-analysis of RCTs showed reduced VAS pain (WMD -9.64 mm, P=0.02), driven by knee OA (-17.36 mm; Lequesne -2.33) rather than hip OA, with placebo-like adverse events (RR 1.02, P=0.88).
- **Milk Fat Globule Membrane** — PMID `28202846` (Minegishi et al., 2016, *J Nutr Sci Vitaminol*): Polar-lipid/sphingomyelin matrix. In n=22 adults aged 60–73 (1 g/day for 10 weeks plus light exercise), EMG muscle fiber conduction velocity rose significantly more vs placebo, while quadriceps area and knee extension strength increased from baseline only with MFGM.

### Notable Screening Exclusion
Purified palmitoleic acid (omega-7, e.g., Bernstein et al. 2014) was excluded because the pivotal RCT was retracted in 2021.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Herring Roe Oil (Phospholipid Omega-3)",
      "pmid": "27151222",
      "rationale": "Randomized single-blind crossover trial (n=32, mildly elevated TAG) showed higher acute 0–12 h plasma phosphatidylcholine EPA, DHA, and EPA+DHA net iAUC vs TAG fish oil (p<0.01)"
    },
    {
      "name": "Nannochloropsis Polar-Lipid EPA",
      "pmid": "32585854",
      "rationale": "Double-blind RCT (n=120 healthy adults, 1 g/day AlmegaPL DHA-free >25% EPA polar-lipid extract for 12 weeks) raised the Omega-3 Index (4.96% to 5.75%) and reduced VLDL cholesterol by 25% and total cholesterol vs placebo without raising LDL."
    },
    {
      "name": "Ahiflower Oil (Buglossoides arvensis)",
      "pmid": "28287415",
      "rationale": "Double-blind RCT (n=88 healthy adults, 28 days, 20% stearidonic acid seed oil at 30–100% of 9.7 mL/day) significantly increased plasma and mononuclear cell ALA, ETA, EPA, and DPA vs control (p<0.05"
    },
    {
      "name": "Cetylated Fatty Acids (CFA)",
      "pmid": "12180734",
      "rationale": "Double-blind RCT (n=64 chronic knee osteoarthritis, 68 days oral Celadrin) significantly improved knee flexion (+10.1° vs +1.1° placebo, p<0.001) and Lequesne Algofunctional Index (-5.4 vs -2.1 points, p<0.001), with no change in knee"
    },
    {
      "name": "Meso-Zeaxanthin",
      "pmid": "29053808",
      "rationale": "Head-to-head RCT (n=121 nonadvanced AMD, AREDS2 + 25 mg zinc with vs without 10 mg meso-zeaxanthin) improved primary letter contrast sensitivity at 6 cpd (P=0.013) and macular pigment (P<0.0005) over time, with statistically comparable"
    },
    {
      "name": "Beta-Cryptoxanthin",
      "pmid": "37242207",
      "rationale": "Double-blind RCT (n=90 healthy women, 3 or 6 mg/day for 8 weeks) confirmed safety and tolerability while dose-dependently elevating plasma beta-cryptoxanthin (6.0 ± 2.6 and 9.0 ± 4.1 µmol/L vs 0.4 ± 0.1 placebo, p<0.001) without altering"
    },
    {
      "name": "Choline-Stabilized Orthosilicic Acid",
      "pmid": "18547426",
      "rationale": "12-month double-blind RCT (136 completers of 184 randomized osteopenic women on Ca/Vit D3) found 6 and 12 mg Si/day significantly increased the bone-formation marker PINP vs placebo without significant lumbar BMD change or ch-OSA-related"
    },
    {
      "name": "Calcium Fructoborate",
      "pmid": "24940052",
      "rationale": "Double-blind RCT (n=60 adults with knee discomfort, 110 mg twice daily for 14 days) significantly reduced McGill Pain Questionnaire (-8.9, P<0.0001) and WOMAC scores (-13.73, P<0.0001) at day 14 vs placebo"
    },
    {
      "name": "Se-Methyl-L-Selenocysteine",
      "pmid": "28412747",
      "rationale": "Randomized double-blind Phase I PK trial (n=29 selenium-replete men, 84 days) comparing Se-methylselenocysteine vs selenomethionine observed no toxicity; selenomethionine increased blood selenium more, and neither form markedly altered"
    },
    {
      "name": "Chromium Dinicocysteinate",
      "pmid": "22674882",
      "rationale": "Double-blind RCT (74 completers of 100 T2D adults, 3 months) showed CDNC lowered HOMA insulin resistance (p=0.02), insulin (p=0.01), protein oxidation (p=0.02), and TNF-alpha (p=0.01) vs baseline, whereas chromium picolinate did not"
    },
    {
      "name": "Avocado-Soybean Unsaponifiables",
      "pmid": "31328413",
      "rationale": "Systematic review and meta-analysis of RCTs showed oral ASU reduced overall OA VAS pain (WMD -9.64 mm, P=0.02) and improved knee OA VAS (-17.36 mm) and Lequesne index (-2.33) without hip OA benefit, with adverse events comparable to"
    },
    {
      "name": "Milk Fat Globule Membrane",
      "pmid": "28202846",
      "rationale": "Double-blind pilot RCT (n=22 adults aged 60–73, 1 g/day for 10 weeks plus twice-weekly light exercise) showed greater muscle fiber conduction velocity gains vs placebo and within-group improvements in knee extension strength and quadriceps"
    }
  ]
}
```