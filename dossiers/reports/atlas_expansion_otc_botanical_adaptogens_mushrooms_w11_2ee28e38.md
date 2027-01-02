<!-- task_key=atlas_expansion:otc:botanical_adaptogens_mushrooms:w11 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 11 Expansion Rationale (`botanical_adaptogens_mushrooms`)

All 12 candidates are single-species OTC medicinal mushroom preparations or standardized botanical adaptogens absent from the 40-item `existing_sample` and distinct from mainstream core staples. Candidates span seven aging-relevant physiological domains: innate immunity, hepatic resilience, neurocognition and stress adaptation, cardiometabolic body composition, female endocrine transition, locomotive function, and connective-tissue mobility.

### Live-Verified PubMed Human RCT Evidence

| Candidate | Domain | Trial Design & Population | PMID |
| :--- | :--- | :--- | :--- |
| Pleuran (*Pleurotus ostreatus* Beta-Glucan) | Immunity / URTI | 3-mo DB-RCT, n=50 athletes (Imunoglukan) | 21249381 |
| *Phellinus linteus* Extract | NK-cell immunity | 8-wk CONSORT DB-RCT, n=98, 1000 mg/day | 36042633 |
| *Antrodia cinnamomea* Mycelium Extract | Hepatic / inflammation | 6-mo DB-RCT, n=28 NASH, 3×420 mg caps/day | 32657670 |
| *Sideritis scardica* Extract (Greek Mountain Tea) | Cognition / anxiety / CBF | Acute + 28-d DB-RCT, N=155 (50–70 y), 475/950 mg | 30042362 |
| Green Oat Extract (*Avena sativa*, Cognitaven) | Working memory / stress | 29-d DB-RCT, N=132 (35–65 y), 430–1290 mg | 32485993 |
| *Alpinia galanga* Extract (E-AG-01) | Non-caffeine alertness | DB crossover RCT, n=59 (18–40 y) | 28910196 |
| *Kaempferia parviflora* Extract (SIRTMAX) | Body / visceral fat | 12-wk DB-RCT, n=108 screened (83 analyzed) | 40661686 |
| *Asparagus racemosus* Root Extract (Shatavari) | Perimenopause / stress | 8-wk DB-RCT, n=80 (73 completed), 300 mg/day | 41209045 |
| *Cistanche tubulosa* Extract | Locomotive / gait | 12-wk DB-RCT, n=26 analyzed (>60 y subgroup) | 33477648 |
| *Terminalia chebula* Fruit Extract (AyuFlex) | Joint mobility / walk | 84-d DB-RCT, n=105 (35–70 y), 250/500 mg BID | 28969626 |
| *Labisia pumila* Standardized Extract (SKF7) | Waist / adiposity | Phase 2 multicenter DB-RCT, N=133, 375–750 mg | 37551550 |
| *Angelica keiskei* Koidzumi Extract (Ashitaba) | Hepatic GGT | 12-wk multicenter DB-RCT, n=82 drinkers | 25531033 |

### Evidence Quality, Gaps & Safety Notes

- **Small or subgroup-driven RCTs:** *Antrodia cinnamomea* (n=28 NASH) and *Cistanche tubulosa* (n=26 analyzed) require larger confirmatory trials; *Angelica keiskei* GGT reduction reached significance specifically in the heavy-drinker subgroup (>35 units/week), with AST/ALT unchanged versus placebo.
- **Secondary endpoints & dose transparency:** For *Phellinus linteus*, NK-cell activity improved significantly while cytokine and immunoglobulin secondary outcomes did not. Abstracts for Pleuran, *A. galanga* (E-AG-01), *K. parviflora* (SIRTMAX), *C. tubulosa*, and *A. keiskei* omit exact milligram doses, and *L. pumila* (SKF7) omits trial duration in the abstract; verify full texts during monograph ingestion.
- **Safety signals:** Reported adverse events were absent or mild/comparable to placebo across included trials; however, *Asparagus racemosus* elevated serum estradiol, FSH, and T3 in perimenopausal women, warranting caution in hormone-sensitive conditions.
- **Novelty & duplication avoidance:** Excluded all sample overlaps (e.g., *Tremella fuciformis*, *EpiCor*, ginsenoside Compound K, lemon verbena, sage, spearmint, hop prenylflavanones, apple procyanidins, mango leaf, Siberian rhubarb, *Ecklonia cava*, French oak, *Fraxinus excelsior*) and multi-herb combination trials. All 12 PMIDs were confirmed live via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`).

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Pleuran (Pleurotus ostreatus Beta-Glucan)",
      "pmid": "21249381",
      "rationale": "In a 3-month double-blind RCT in 50 athletes (Eur J Appl Physiol, 2011), insoluble oyster-mushroom beta-(1,3/1,6)-glucan (Imunoglukan) significantly reduced upper respiratory tract infection symptom incidence, increased circulating NK cell"
    },
    {
      "name": "Phellinus linteus Extract",
      "pmid": "36042633",
      "rationale": "In an 8-week CONSORT double-blind RCT in 98 adults (Medicine, 2022), 1000 mg/day Phellinus linteus extract significantly increased NK cell cytotoxicity activity versus dextrin placebo (p < 0.05) with no liver or renal adverse outcomes"
    },
    {
      "name": "Antrodia cinnamomea Mycelium Extract",
      "pmid": "32657670",
      "rationale": "In a 6-month double-blind RCT in 28 NASH patients (J Am Coll Nutr, 2021), three 420 mg capsules daily improved SteatoTest (0.66 to 0.49) and ActiTest (0.46 to 0.30, both p < 0.029) and lowered TNF-alpha with zero reported adverse events."
    },
    {
      "name": "Sideritis scardica Extract (Greek Mountain Tea)",
      "pmid": "30042362",
      "rationale": "In an acute and 28-day double-blind RCT in 155 older adults aged 50-70 (Nutrients, 2018), 950 mg/day reduced RVIP false alarms and state anxiety at Day 28 versus placebo, while both 475 and 950 mg acutely increased prefrontal HbO and"
    },
    {
      "name": "Green Oat Extract (Avena sativa, Cognitaven)",
      "pmid": "32485993",
      "rationale": "In a 29-day dose-ranging double-blind RCT in 132 adults aged 35-65 (Nutrients, 2020), 430 mg and 1290 mg/day improved Corsi Blocks working memory and multitasking performance, and 1290 mg attenuated electrodermal stress response during a"
    },
    {
      "name": "Alpinia galanga Extract (E-AG-01)",
      "pmid": "28910196",
      "rationale": "In a double-blind, double-dummy crossover RCT in 59 adults aged 18-40 (J Am Coll Nutr, 2017), proprietary Alpinia galanga extract E-AG-01 raised mental alertness scores from baseline at 1, 3 (p = 0.042), and 5 hours versus placebo, and"
    },
    {
      "name": "Kaempferia parviflora Extract (SIRTMAX)",
      "pmid": "40661686",
      "rationale": "In a 12-week double-blind RCT screening 108 overweight adults with 83 analyzed (Front Nutr, 2025), SIRTMAX black ginger extract significantly reduced DEXA body fat, body weight, BMI, visceral and subcutaneous fat areas, and"
    },
    {
      "name": "Asparagus racemosus Root Extract (Shatavari)",
      "pmid": "41209045",
      "rationale": "In an 8-week double-blind RCT in 80 perimenopausal women with 73 completing (Int J Womens Health, 2025), 300 mg/day Shatavari root extract significantly improved MRS and PSS scores (p < 0.0001), hot flashes (p = 0.002), fatigue (p ="
    },
    {
      "name": "Cistanche tubulosa Extract",
      "pmid": "33477648",
      "rationale": "In a 12-week double-blind RCT analyzing 26 adults with pre-symptomatic or mild locomotive syndrome (Nutrients, 2021), Cistanche tubulosa extract improved two-step stride width and 5 m gait speed in patients over 60 versus placebo (p ="
    },
    {
      "name": "Terminalia chebula Fruit Extract (AyuFlex)",
      "pmid": "28969626",
      "rationale": "In an 84-day double-blind RCT in 105 overweight adults aged 35-70 (BMC Complement Altern Med, 2017; NCT02589249), AyuFlex (250 or 500 mg twice daily) significantly improved mKOOS global score (p = 0.023), activity-related knee discomfort"
    },
    {
      "name": "Labisia pumila Standardized Extract (SKF7)",
      "pmid": "37551550",
      "rationale": "In a multicenter phase 2 double-blind RCT in 133 adults with obesity (Diabetes Obes Metab, 2023), 750 mg/day SKF7 significantly reduced percent change in body weight (-2.915%), BMI (-2.921%), waist circumference (-2.187%), and"
    },
    {
      "name": "Angelica keiskei Koidzumi Extract (Ashitaba)",
      "pmid": "25531033",
      "rationale": "In a 12-week multicenter double-blind RCT in 82 habitual alcohol drinkers (J Med Food, 2015), Ashitaba extract significantly reduced gamma-glutamyl transferase among the 43 heavy drinkers (-21.16 ± 37.63, p = 0.016 within group"
    }
  ]
}
```