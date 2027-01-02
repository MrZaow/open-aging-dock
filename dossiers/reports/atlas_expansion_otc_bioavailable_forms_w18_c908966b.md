<!-- task_key=atlas_expansion:otc:bioavailable_forms:w18 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 18 Expansion Audit — Bioavailable OTC Delivery Forms (`otc`)

All 12 proposed candidates target distinct, formulation-specific OTC delivery systems NOT duplicated in the provided wave 18 sample (`CurQfen`, `AquaCelle`, `Tocovid SupraBio`, `Reducose`, `LactoLycopene`, `Oligonol`, `UP446`, `ERr 731`, `D-002`) or core generic staples. Every PMID below was live-verified via NCBI E-utilities (`esummary.fcgi` and full-abstract `efetch.fcgi`).

| # | Candidate | Delivery Class | PMID | Design & Key Reported Finding |
| :- | :--- | :--- | :--- | :--- |
| 1 | Fisetin-Galactomannoside Hydrogel (FF-20) | Hybrid hydrogel | 36304817 | 2022 DB crossover PK (n=15): 26.9-fold AUC0-12h, >23x Cmax vs unformulated fisetin |
| 2 | LipiSperse Trans-Resveratrol (Veri-Sperse) | Aqueous lipid dispersion | 33302446 | 2020 DB RCT PK: 150 mg gave 2x AUC and 3x Cmax of conjugates vs 150 mg Veri-te |
| 3 | Bergamot Polyphenol Phytosome | Phospholipid phytosome | 33188552 | 2021 DBPC RCT (n=64, 12 wk): VAT (p=0.005), TC (p<0.0002), LDL-C (p=0.004) improved |
| 4 | Sucrosomial Magnesium | Sucrosome matrix | 29630135 | 2018 DB crossover PK (350 mg Mg): higher 24 h blood/urine vs oxide; RBC vs bisglycinate |
| 5 | Calcium Fructoborate | Borate-fructose chelate | 25433580 | 2015 DBPC RCT (30 d, 112 mg/d): CRP -31.3%, IL-1b -29.2%, MCP-1 -31%, IL-6 down vs placebo |
| 6 | Chromium Dinicocysteinate | Amino-acid chelate | 22674882 | 2012 DBPC RCT (n=74 T2D, 3 mo): IR, insulin, TNF-a, protein oxidation improved vs baseline |
| 7 | Capsaicinoid-Galactomannoside (Capsifen) | Sustained-release hydrogel | 38571755 | 2024 DBPC RCT (n=105, 28 d): higher energy expenditure, fat oxidation, time to exhaustion |
| 8 | Dihydrocapsiate | Dihydro/reduced analog | 20826626 | 2010 DBPC RCT (n=78, 28 d): pooled 3/9 mg raised RMR +53 vs -1 kcal/d (p=0.04) |
| 9 | Sodium R-Lipoate (Na-R-ALA) | Stabilized R-isomer salt | 18069903 | 2007 human PK (n=12, 600 mg): water-soluble, higher Cmax/AUC, shorter Tmax vs RLA/rac-LA |
| 10 | Colloidal Coenzyme Q10 (VESIsorb) | Self-assembling colloid | 19284181 | 2009 DB PK (n=20, 120 mg): AUC0-10h 30.6 ug/mL*h vs 4.9-10.7 for comparators |
| 11 | Eriocitrin Lemon Extract (Eriomin) | Standardized extract | 31183921 | 2019 DBPC RCT (n=103, 12 wk): GLP-1 +15%, hsCRP -12%, 24% prediabetes reversal |
| 12 | Soluble Mango Leaf Extract (Zynamite S) | Solubility-enhanced extract | 40284006 | 2025 DBPC crossover (n=119): faster processing, cognitive flexibility, mood up to 5 h |

### Corroborating Evidence & Scope Notes
- **Replication / sibling RCTs verified in the same session**: Eriomin 2022 crossover RCT (35796695, n=30, GLP-1 +17%), Zynamite S 2026 replication RCT (42515793, n=88, 100 mg, 30 min-5 h onset/duration), and bergamot phytosome plus artichoke combination RCT (35010984, n=60).
- **Platform overlap check**: FF-20 and Capsifen use fenugreek galactomannan fiber scaffolds related to CurQfen (already in `existing_sample`), but deliver completely different actives (fisetin and capsaicinoids). Brand names are used only when explicitly present in the verified abstract.
- **Excluded / held in reserve**: EMIQ (37154870, n=9 co-ingested with soy protein), tetrahydrocurcumin (41432971, open-label pilot with non-significant HAMD-17), and monoglucosyl hesperidin (42270667, null full-cohort primary endpoint). SAC-standardized aged black garlic (37686723, triple-blind RCT, SBP -1.8 / DBP -1.5 mmHg) is a verified reserve if any candidate collides with an existing unlisted slug.

### Evidence Caveats
- Five entries (FF-20, Veri-Sperse, Sucrosomial Magnesium, Na-R-ALA, VESIsorb) are supported primarily by single-dose human pharmacokinetic trials rather than chronic clinical endpoints; keep evidence grading clearly separated between PK superiority and outcome efficacy.
- Dihydrocapsiate shows a modest thermic effect (~50 kcal/d, within day-to-day RMR variability), and Chromium Dinicocysteinate did not alter HbA1c or fasting glucose in 22674882.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Fisetin-Galactomannoside Hydrogel (FF-20)",
      "pmid": "36304817",
      "rationale": "Encapsulates fisetin micelles inside a fenugreek galactomannan hydrogel scaffold (Hybrid-FENUMAT). In a double-blind crossover human PK study (n=15), 1000 mg FF-20 (192 mg fisetin) achieved a 26.9-fold higher AUC0-12h (341.4 vs 12.67) and"
    },
    {
      "name": "LipiSperse Trans-Resveratrol (Veri-Sperse)",
      "pmid": "33302446",
      "rationale": "Uses LipiSperse aqueous-dispersion lipid technology to overcome the poor oral solubility of trans-resveratrol. In a single-dose, double-blind randomized human PK study, 150 mg Veri-Sperse produced a 2-fold higher AUC (0-24 h) and 3-fold"
    },
    {
      "name": "Bergamot Polyphenol Phytosome",
      "pmid": "33188552",
      "rationale": "Phospholipid phytosome delivery complex of Citrus bergamia polyphenols designed to improve absorption. In a 12-week randomized placebo-controlled trial (n=64 overweight/obese adults with mild hypercholesterolemia), 500 mg (two daily"
    },
    {
      "name": "Sucrosomial Magnesium",
      "pmid": "29630135",
      "rationale": "Formulates magnesium inside a sucrosomial phospholipid matrix to facilitate intestinal absorption. In a single-day double-blind repeated crossover PK study in healthy adults (350 mg magnesium), Sucrosomial magnesium yielded significantly"
    },
    {
      "name": "Calcium Fructoborate",
      "pmid": "25433580",
      "rationale": "Nature-identical calcium-fructose-borate mineral complex studied for systemic inflammation and lipid markers. In a 30-day double-blind placebo-controlled trial (ISRCTN90543844), 112 mg/day lowered CRP (-31.3%), IL-1beta (-29.2%), MCP-1"
    },
    {
      "name": "Chromium Dinicocysteinate",
      "pmid": "22674882",
      "rationale": "Amino-acid chelate coordinating chromium with dinicotinate and L-cysteine. In a 3-month three-arm randomized double-blind placebo-controlled trial in type 2 diabetic subjects (n=74 completers), CDNC lowered HOMA insulin resistance"
    },
    {
      "name": "Capsaicinoid-Galactomannoside (Capsifen)",
      "pmid": "38571755",
      "rationale": "Pungency-masked, sustained-intestinal-release fenugreek fiber hydrogel of red chili capsaicinoids. In a 28-day three-arm double-blind placebo-controlled RCT (n=105 overweight adults, CTRI/2018/04/013157), 100 and 200 mg/day"
    },
    {
      "name": "Dihydrocapsiate",
      "pmid": "20826626",
      "rationale": "Non-pungent dihydro/reduced capsinoid analog of capsaicin evaluated for thermogenesis. In a 28-day double-blind parallel-arm RCT in healthy adults (n=78, NCT00999297), pooled 3 and 9 mg/day doses yielded a modest resting metabolic rate"
    },
    {
      "name": "Sodium R-Lipoate (Na-R-ALA)",
      "pmid": "18069903",
      "rationale": "Stabilized, water-soluble sodium salt of natural R-(+)-lipoic acid that resists polymerization. In a 600 mg oral pharmacokinetic study in 12 healthy adults, Na-R-ALA achieved markedly higher Cmax and AUC with shorter Tmax and half-life"
    },
    {
      "name": "Colloidal Coenzyme Q10 (VESIsorb)",
      "pmid": "19284181",
      "rationale": "Lipid-based ubiquinone formulation that self-assembles into an association colloid on aqueous contact. In a double-blind comparative single-dose (120 mg) parallel PK study in 20 healthy adults, VESIsorb produced significantly higher Cmax"
    },
    {
      "name": "Eriocitrin Lemon Extract (Eriomin)",
      "pmid": "31183921",
      "rationale": "Standardized lemon flavonoid extract rich in eriocitrin. In a 12-week four-arm double-blind RCT in prediabetic adults (n=103), 200, 400, and 800 mg/day similarly lowered glucose (-5%), insulin resistance (-7%), hsCRP (-12%), lipid"
    },
    {
      "name": "Soluble Mango Leaf Extract (Zynamite S)",
      "pmid": "40284006",
      "rationale": "Solubility-enhanced Mangifera indica leaf extract standardized for mangiferin polyphenols. In a double-blind placebo-controlled crossover RCT (n=119 young adults), single 100 and 150 mg doses improved processing speed, cognitive"
    }
  ]
}
```