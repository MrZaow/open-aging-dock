<!-- task_key=atlas_expansion:otc:bioavailable_forms:w9 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 9 Bioavailable OTC Delivery Forms — Evidence Summary

All 12 candidates target distinct bioavailability-enhancing chemistries or standardized delivery systems not represented in the provided `existing_sample` (which already covers Ubiqsome CoQ10 phytosome, Levagen+ PEA, Sucrosomial Magnesium, SupraBio tocotrienols, Na-R-ALA, and selenium forms). Every PMID was verified live via NCBI PubMed `esummary.fcgi` and `efetch.fcgi` XML abstracts.

#### 1. Phytosomes, Inclusion Complexes & Modified Flavonoids
- **Citrus Bergamot Phytosome** (PMID 33188552, 2021 *Phytother Res*): Lecithin-complexed bergamot polyphenolic fraction; 12-week RCT (n=64) showed significant time-by-group reductions at 30 days in visceral adipose tissue, total cholesterol, and LDL-C, without significant changes in glycemic markers, HDL-C, or triglycerides.
- **Curcumin Gamma-Cyclodextrin Complex** (PMID 28204880, 2018 *Eur J Nutr*): Molecular inclusion complex increasing aqueous solubility and post-digestive stability; double-blind crossover PK study (n=12) demonstrated 39-fold higher total curcuminoid AUC0-12 versus unformulated curcumin (corroborated in Flory et al., 2021, PMID 34665507).
- **Enzymatically Modified Isoquercitrin (EMIQ)** (PMID 31870463, 2020 *Br J Nutr*): Alpha-oligoglucosyl quercetin derivative (~17-fold higher reported bioavailability vs quercetin aglycone); crossover RCT (n=25) raised plasma quercetin metabolites (p<0.001) and acute brachial artery FMD (+1.80%, p=0.025).

#### 2. Reduced / Dihydro Forms & Active Folate Salt
- **Dihydroberberine** (PMID 35010998, 2021 *Nutrients*): Reduced berberine derivative with higher lipophilicity; crossover PK pilot (n=5) showed 100 mg dihydroberberine achieved substantially higher berberine Cmax and AUC0-120 than 500 mg berberine (p<0.05), though acute glucose and insulin did not change—larger chronic glycemic trials remain needed.
- **Dihydrocapsiate** (PMID 20826626, 2010 *Am J Clin Nutr*): Non-pungent reduced capsaicinoid analog; 28-day RCT (n=78) showed a modest ~53 kcal/d pooled RMR increase (p=0.04) within day-to-day variability and no change in fat oxidation.
- **(6S)-5-MTHF Glucosamine Salt** (PMID 42716224, 2026 *Clin Nutr ESPEN*): Reduced active folate glucosamine salt; 12-week double-blind RCT (n=96 completed) matched equimolar folic acid for RBC folate gain and homocysteine reduction, with a borderline-higher plasma 5-MTHF response (adjusted p=0.055) and lower median UMFA.

#### 3. Specialized Chelates & Stabilized Mineral Complexes
- **Ferrous Bisglycinate Chelate** (PMID 36728680, 2023 *Nutr Rev*): Amino-acid iron chelate; meta-analysis of 17 RCTs showed higher hemoglobin (+0.54 g/dL SMD) and markedly lower GI adverse events (IRR 0.36) versus other iron supplements in pregnant women, though pediatric trials showed no pooled benefit.
- **Chromium Dinicocysteinate** (PMID 22674882, 2012 *Mol Nutr Food Res*): Chromium-niacin-L-cysteine complex; 3-month RCT (n=74 completed) lowered insulin resistance, insulin, TNF-alpha, and protein oxidation from baseline in type 2 diabetes—effects not observed with chromium picolinate—without changing HbA1c or fasting glucose.
- **Calcium Fructoborate** (PMID 24940052, 2014 *Clin Interv Aging*): Nature-identical boron-fructose complex; 14-day RCT (n=60) significantly lowered MPQ and WOMAC knee discomfort scores versus placebo.
- **Choline-Stabilized Orthosilicic Acid (ch-OSA)** (PMID 18547426, 2008 *BMC Musculoskelet Disord*): Bioavailable stabilized silicon complex; 12-month RCT in osteopenic women (n=136 completed) elevated the type I collagen formation marker PINP at 6–12 mg Si/d with Ca/Vit D3, without significant lumbar BMD change.

#### 4. Enzyme-Coupled & Solubility-Engineered Botanical Extracts
- **Glucoraphanin With Mustard Seed Myrosinase** (PMID 41692762, 2026 *Sci Rep*): Exogenous myrosinase-coupled broccoli seed extract; crossover PK RCT (n=16) doubled sulforaphane bioavailability (39.8% vs 18.6%) versus glucoraphanin alone.
- **Soluble Mango Leaf Extract (Zynamite S)** (PMID 40284006, 2025 *Pharmaceuticals*): Solubility-enhanced mangiferin-rich extract; crossover RCT (n=119) acutely improved processing speed, cognitive flexibility, and POMS mood subscales across 5 hours without affecting verbal memory.

#### Limitations & Key Uncertainties
Several PK studies (dihydroberberine n=5, γ-CD curcumin n=12, EMIQ n=25, glucoraphanin+myrosinase n=16) are small or acute; longer-term morbidity and hard-endpoint aging RCTs remain lacking across these delivery technologies.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Citrus Bergamot Phytosome",
      "pmid": "33188552",
      "rationale": "Lecithin-complexed bergamot polyphenolic fraction; in a 12-week double-blind RCT (n=64) in overweight/obese adults with mild hypercholesterolemia, 500 mg daily significantly lowered visceral adipose tissue (p=0.005), total cholesterol"
    },
    {
      "name": "Curcumin Gamma-Cyclodextrin Complex",
      "pmid": "28204880",
      "rationale": "Cyclodextrin inclusion complex enhancing aqueous solubility and post-digestive stability; in a randomized double-blind crossover PK study (n=12 healthy adults), the gamma-cyclodextrin formulation achieved 39-fold higher total curcuminoid"
    },
    {
      "name": "Enzymatically Modified Isoquercitrin (EMIQ)",
      "pmid": "31870463",
      "rationale": "Alpha-oligoglucosyl quercetin derivative with approximately 17-fold higher reported bioavailability than quercetin aglycone; in a randomized crossover trial (n=25 adults with CVD risk factors), acute EMIQ significantly increased plasma"
    },
    {
      "name": "Dihydroberberine",
      "pmid": "35010998",
      "rationale": "Reduced berberine derivative with greater lipophilicity and intestinal absorption; in a randomized crossover pilot trial (n=5 males), four 100 mg dihydroberberine doses yielded markedly higher plasma berberine Cmax (3.76 vs 0.40 ng/mL,"
    },
    {
      "name": "Dihydrocapsiate",
      "pmid": "20826626",
      "rationale": "Reduced non-pungent capsaicinoid analog; in a 28-day double-blind parallel RCT (n=78 healthy adults), pooled 3 mg and 9 mg/d dihydrocapsiate slightly elevated resting metabolic rate versus placebo (53 ± 9 vs -1 ± 12 kcal/d, p=0.04), within"
    },
    {
      "name": "(6S)-5-MTHF Glucosamine Salt",
      "pmid": "42716224",
      "rationale": "Reduced biologically active folate formulated as a glucosamine salt; in a 12-week double-blind RCT (n=110 randomized, 96 completed), equimolar 5-MTHF glucosamine salt matched folic acid for RBC folate gains (p=0.714) and homocysteine"
    },
    {
      "name": "Ferrous Bisglycinate Chelate",
      "pmid": "36728680",
      "rationale": "Amino-acid-chelated iron designed for improved absorption and tolerability; a systematic review and meta-analysis of 17 RCTs found higher hemoglobin concentrations (SMD 0.54 g/dL, p<0.01) and fewer gastrointestinal adverse events (IRR"
    },
    {
      "name": "Chromium Dinicocysteinate",
      "pmid": "22674882",
      "rationale": "Chromium-niacin-L-cysteine chelate complex; in a 3-month double-blind RCT in type 2 diabetes (n=74 completed), it significantly reduced insulin resistance (p=0.02), insulin (p=0.01), TNF-alpha (p=0.01), and protein oxidation (p=0.02)"
    },
    {
      "name": "Calcium Fructoborate",
      "pmid": "24940052",
      "rationale": "Nature-identical boron-fructose complex with enhanced physiological stability; in a 14-day double-blind RCT (n=60 adults with knee discomfort), 110 mg twice daily significantly reduced McGill Pain Questionnaire (-8.9, p<0.0001) and WOMAC"
    },
    {
      "name": "Choline-Stabilized Orthosilicic Acid (ch-OSA)",
      "pmid": "18547426",
      "rationale": "Choline-stabilized monomeric silicon form preventing polymerization; in a 12-month double-blind RCT in osteopenic women taking calcium and vitamin D3 (n=136 completed), 6 and 12 mg Si/d significantly increased serum PINP collagen formation"
    },
    {
      "name": "Glucoraphanin With Mustard Seed Myrosinase",
      "pmid": "41692762",
      "rationale": "Enzyme-coupled sulforaphane precursor system using exogenous mustard seed myrosinase; in a randomized double-blind crossover PK study (n=16 adults), adding myrosinase to glucoraphanin-rich broccoli seed extract doubled sulforaphane"
    },
    {
      "name": "Soluble Mango Leaf Extract (Zynamite S)",
      "pmid": "40284006",
      "rationale": "Water-solubility-enhanced, mangiferin-standardized mango leaf extract; in a double-blind crossover RCT (n=119 young adults), acute 100 mg and 150 mg doses improved processing speed, cognitive flexibility, and POMS tension, depression, and"
    }
  ]
}
```