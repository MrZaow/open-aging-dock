<!-- task_key=atlas_expansion:otc:marine_lipids_micronutrients:w10 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Overview

Wave 10 expansion (`marine_lipids_micronutrients_w10`) identifies **12 novel OTC aging and health candidates** balanced evenly across the four sub-pillars of `marine_lipids_micronutrients` (3 per pillar), avoiding duplicates against `existing_sample` (e.g. MAG-EPA/DHA, AlmegaPL, SPM-enriched marine lipids, scallop plasmalogen, 9-cis beta-carotene, LactoLycopene, Aquamin, Se-methylselenocysteine, aloe sterols, SheaFlex70) and core staples.

Every PMID below was verified live via NCBI PubMed `esummary.fcgi` and its abstract checked via `efetch.fcgi` to confirm real human evidence, exact trial design, and non-overstated endpoints.

### Pillar Breakdown

#### 1. Specialized Marine & Omega-3 Fractions
- **Herring Roe Phospholipid Oil** (PMID `24886291`, *Lipids Health Dis* 2014): 3:1 DHA:EPA phospholipid- and choline-rich matrix (MOPL30). Improved fasting TAG, NEFA, HDL-C, and 10-/120-min OGTT glucose in 21 healthy young adults over 14 days (2.4 g/d EPA+DHA).
- **Cetoleic Acid-Rich Mackerel Oil** (PMID `42529937`, *Br J Nutr* 2026): Omega-11 long-chain monounsaturated marine oil. In a 4-week double-blind RCT (n=49 healthy adults), it elevated plasma 20:4n-3 and EPA and erythrocyte 20:4n-3 compared to n-3-matched control oil, suggesting enhanced endogenous elongation.
- **Structured Phospholipid DHA (AceDoPC)** (PMID `31963708`, *Nutrients* 2020): Stabilized sn-1 acetylated 2-DHA-LysoPC designed for sustained red-cell ethanolamine phospholipid incorporation. Outperformed TAG-DHA in a human single-dose 13C-tracer bioavailability trial.

#### 2. Fat-Soluble Vitamins, Carotenoids & Bioavailable Delivery Forms
- **Beta-Cryptoxanthin** (PMID `31841744`, *Nutr Res* 2020): Provitamin A xanthophyll carotenoid distinct from beta-carotene and lycopene. Evaluated in a 12-week double-blind RCT (n=92 NAFLD adults) alongside an energy-restricted high-protein diet, lowering MDA, hs-CRP, IL-6, and CK18-M65 while raising total antioxidant capacity and adiponectin vs control.
- **Crocetin** (PMID `30477864`, *Complement Ther Med* 2018): Lipophilic apocarotenoid distinct from hydrophilic crocin/whole saffron. Increased objective EEG delta power and improved subjective awakening freshness in a 30-adult double-blind crossover RCT (7.5 mg/d).
- **Self-Emulsifying Tocotrienol (Tocovid SupraBio)** (PMID `33477404`, *Nutrients* 2021): Self-emulsifying delivery form addressing poor oral tocotrienol absorption. In a 12-month multicenter Phase IIb RCT (n=59 diabetic kidney disease patients, 400 mg/d), it improved serum creatinine and eGFR at 8 months (and through 12 months in stage 3 CKD), without altering UACR.

#### 3. Trace Minerals & Novel Bioavailable Forms
- **Chromium Dinicocysteinate** (PMID `22674882`, *Mol Nutr Food Res* 2012): L-cysteine/niacinate chromium complex distinct from chromium picolinate. In an NIH-supported 3-month RCT (n=74 T2D completers), CDNC lowered HOMA-IR, insulin, protein oxidation, and TNF-alpha vs baseline whereas chromium picolinate did not; HbA1c and glucose were unchanged.
- **Sucrosomial Iron** (PMID `34710946`, *Surg Technol Int* 2021): Sucrosome-encapsulated ferric pyrophosphate engineered for improved GI tolerance. In a 1,000-patient preoperative RCT (NCT03560687, 60 mg/d), it raised admission hemoglobin by 0.67 g/dL and halved transfusion proportion (35.4% vs 64.6%) with 98% tolerability.
- **Choline-Stabilized Orthosilicic Acid** (PMID `18547426`, *BMC Musculoskelet Disord* 2008): Stabilized bioavailable silicon form (ch-OSA). In a 12-month RCT (184 randomized / 136 completers, osteopenic women), 6 and 12 mg Si/d plus Ca/vitamin D3 increased serum PINP collagen formation vs placebo with no ch-OSA-related adverse events; overall lumbar BMD was unchanged.

#### 4. Dietary Sterols & Unsaponifiables
- **Phytosterol-Phospholipid Complex** (PMID `41770719`, *Food Funct* 2026): Emulsified sterol-phospholipid co-delivery. In a 60-day double-blind RCT (83 completers, borderline hyperlipidemia), 2 g phytosterols + 0.825 g phospholipids reduced TC by 7.8% and ApoB by 6.4% vs baseline (LDL-C -7.7% at day 30).
- **Diosgenin-Rich Yam Extract** (PMID `29064406`, *Nutrients* 2017): Olive-oil-formulated steroidal sapogenin. Improved total RBANS score and semantic fluency in a 12-week double-blind crossover RCT (n=28 healthy adults, ages 20-81) with no reported adverse effects.
- **Avocado/Soybean Unsaponifiables** (PMID `31328413`, *Int J Rheum Dis* 2019): Plant sterol/unsaponifiable lipid fraction supported by RCT meta-analysis showing significant knee OA pain (VAS -17.36 mm) and Lequesne (-2.33) reductions with placebo-like adverse event risk (RR 1.02).

### Screened Out During Abstract Audit
- **Capsanthin**: Not detected in human plasma after 12 weeks of paprika oleoresin intake (PMID `29367485`).
- **Phytoene/Phytofluene**: Recent UV RCT (PMID `30836363`) tested a multi-ingredient tomato complex (lycopene + carnosic acid) with non-significant MED difference.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Herring Roe Phospholipid Oil",
      "pmid": "24886291",
      "rationale": "Phospholipid- and choline-rich herring roe oil (3:1 DHA:EPA, MOPL30) reduced fasting triacylglycerol and NEFA, increased HDL-C (p<0.05), and lowered 10- and 120-minute OGTT glucose in a 14-day clinical pilot trial in 21 healthy young"
    },
    {
      "name": "Cetoleic Acid-Rich Mackerel Oil",
      "pmid": "42529937",
      "rationale": "In a 4-week double-blind RCT in 49 healthy adults, mackerel oil rich in omega-11 cetoleic acid increased plasma 20:4n-3 and EPA and erythrocyte 20:4n-3 alongside lower PBMC ELOVL5 expression versus n-3-matched control oil, with no"
    },
    {
      "name": "Structured Phospholipid DHA (AceDoPC)",
      "pmid": "31963708",
      "rationale": "In a randomized comparative single-dose 13C-tracer human bioavailability study, sn-1 acetylated 2-DHA-LysoPC (AceDoPC) yielded significantly higher 13C-DHA enrichment in plasma phospholipids (peak 24 h) and sustained higher enrichment in"
    },
    {
      "name": "Beta-Cryptoxanthin",
      "pmid": "31841744",
      "rationale": "In a 12-week double-blind parallel RCT of 92 overweight/obese adults with NAFLD, an energy-restricted high-protein diet plus beta-cryptoxanthin produced greater reductions in MDA, hs-CRP, IL-6, and CK18-M65 and higher TAC and adiponectin"
    },
    {
      "name": "Crocetin",
      "pmid": "30477864",
      "rationale": "In a randomized double-blind placebo-controlled crossover trial of 30 healthy adults with mild sleep complaints (7.5 mg/d for two 14-day periods, 14-day washout), this lipophilic apocarotenoid increased objective EEG delta power and"
    },
    {
      "name": "Self-Emulsifying Tocotrienol (Tocovid SupraBio)",
      "pmid": "33477404",
      "rationale": "In a 12-month multicenter Phase IIb double-blind RCT in 59 diabetic kidney disease patients (400 mg/d vs placebo), self-emulsifying tocotrienol-rich vitamin E reduced serum creatinine (p=0.029) and improved eGFR (p=0.011) at 8 months, with"
    },
    {
      "name": "Chromium Dinicocysteinate",
      "pmid": "22674882",
      "rationale": "In a 3-month NIH-supported double-blind RCT in type 2 diabetic subjects (n=74 completers), this L-cysteine chromium complex reduced HOMA insulin resistance (p=0.02), insulin (p=0.01), protein oxidation (p=0.02), and TNF-alpha (p=0.01)"
    },
    {
      "name": "Sucrosomial Iron",
      "pmid": "34710946",
      "rationale": "In a prospective RCT of 1,000 elective heart surgery patients (NCT03560687), 1 month of oral sucrosomial ferric pyrophosphate (60 mg/d) raised admission hemoglobin by 0.67 g/dL (p<0.001) and reduced transfusion proportion (35.4% vs 64.6%"
    },
    {
      "name": "Choline-Stabilized Orthosilicic Acid",
      "pmid": "18547426",
      "rationale": "In a 12-month double-blind RCT in osteopenic women (184 randomized, 136 completers), 6 and 12 mg Si/d as ch-OSA plus Ca/vitamin D3 significantly increased serum PINP collagen formation marker versus placebo with no ch-OSA-related adverse"
    },
    {
      "name": "Phytosterol-Phospholipid Complex",
      "pmid": "41770719",
      "rationale": "In a 60-day double-blind placebo-controlled RCT in borderline hyperlipidemia (87 enrolled, 83 completed), 2 g phytosterols combined with 0.825 g phospholipids reduced total cholesterol by 7.8% and ApoB by 6.4% versus baseline (p<0.001) and"
    },
    {
      "name": "Diosgenin-Rich Yam Extract",
      "pmid": "29064406",
      "rationale": "In a 12-week double-blind placebo-controlled crossover RCT of 28 healthy adults aged 20-81 (6-week washout), olive-oil-formulated diosgenin-rich yam extract significantly increased total RBANS cognitive score and semantic fluency with no"
    },
    {
      "name": "Avocado/Soybean Unsaponifiables",
      "pmid": "31328413",
      "rationale": "A systematic review and meta-analysis of randomized placebo-controlled trials found avocado/soybean unsaponifiables significantly reduced knee osteoarthritis pain (VAS WMD -17.36 mm, p<0.0001) and Lequesne index (WMD -2.33, p<0.00001),"
    }
  ]
}
```