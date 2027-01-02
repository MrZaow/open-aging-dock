<!-- task_key=atlas_expansion:otc:botanical_adaptogens_mushrooms:w7 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 7 Discovery Summary (`botanical_adaptogens_mushrooms`)

With 450 existing atlas slugs, Wave 7 deliberately bypasses core staples (e.g., Ashwagandha, Rhodiola, Lion's Mane, Reishi, Cordyceps, Curcumin, Bacopa, Ginkgo) and all `existing_sample` entries to surface 12 distinct OTC standardized botanical adaptogens, rare fungal/mushroom beta-glucans, and bioavailable phytosome/chalcone extracts backed by live-verified, non-retracted human PubMed clinical trials.

| Domain | Candidate | Verified PMID | Design & Key Human Finding |
| :--- | :--- | :--- | :--- |
| Rare fungal beta-glucans | Aureobasidium pullulans Beta-Glucan (Polycan) | `37350091` | 12-wk DB-RCT (`n=80`, age >=50 y, low lean mass); improved knee flexion strength vs placebo with resistance training. |
| Rare fungal beta-glucans | Pleuran (Pleurotus ostreatus Beta-Glucan) | `21249381` | 3-mo DB-RCT (`n=50` athletes); reduced URTI symptoms, raised circulating NK cells, and preserved phagocytosis. |
| Rare fungal extracts | Agaricus blazei Murill Extract (AndoSan) | `26933886` | 21-d SB-RCT (`n=50` symptomatic UC); improved symptom, fatigue, and HRQoL scores vs baseline and placebo. |
| Rare fungal extracts | Antrodia cinnamomea Mycelium Extract | `32657670` | 6-mo DB-RCT (`n=28` NASH); lowered TNF-alpha, SteatoTest (`p<0.029`), and ActiTest (`p<0.029`) with no adverse events. |
| Adaptogens & nootropics | Alpinia galanga Rhizome Extract (E-AG-01) | `28910196` | Crossover DB-RCT (`n=59`); boosted mental alertness at 1, 3 (`p=0.042`), and 5 h without caffeine jitters. |
| Adaptogens & nootropics | Sideritis scardica Extract (Greek Mountain Tea) | `30042362` | 28-d DB-RCT (`n=155`, age 50-70 y); 950 mg reduced RVIP false alarms and state anxiety vs placebo and Ginkgo. |
| Bioavailable phytosome | Melissa officinalis Phytosome | `39683592` | Crossover DB-RCT; phospholipid-carrier lemon balm cut ISI by 2.9 points (`p=0.003`) and raised SWS by 15%. |
| Geroprotective adaptogen | Cistanche tubulosa Extract | `33477648` | 12-wk DB-RCT (`n=26` analyzed); improved gait speed and step width in adults >60 y (`p=0.046`). |
| Metabolic & AMPK herbs | Gynostemma pentaphyllum Extract (Actiponin) | `23804546` | 12-wk DB-RCT (`n=80` obese adults); 450 mg/d cut abdominal fat area (`p=0.044`), body fat mass, and BMI. |
| Metabolic chalcone | Angelica keiskei Chalcone Extract (Ashitaba) | `38557440` | 12-wk DB-RCT (`n=42` overweight); 16 mg/d chalcone reduced CT visceral fat area (`p<0.05`) and waist size (`p<0.01`). |
| Thermogenic extract | Aframomum melegueta Seed Extract (AfperFit) | `36329722` | 12-wk DB-RCT (`n=70` overweight); 250 mg BID increased energy expenditure (`p<0.01`) and reduced visceral fat (`p<0.001`). |
| Renal / uric acid herb | Terminalia bellerica Aqueous Extract | `32933504` | 24-wk DB dose-response RCT (`n=59`, 55 completed, CKD hyperuricemia); lowered uric acid 19.8%-33.9% vs baseline. |

### Evidence Screening & Quality Controls
- **Live PubMed Verification:** Every cited PMID was fetched via NCBI `efetch.fcgi` XML to verify exact titles, journal years, publication types, outcomes, and non-retracted status.
- **Additional Supporting Human Trials Verified:** *Sideritis scardica* `SidTea+` (`38474625`, *Molecules* 2024, BP/VO2max/redox); *Pleuran* + vitamin C multicenter trial (`40021713`, *Sci Rep* 2025); *Agaricus blazei* AndoSan DB-RCT in multiple myeloma (`25664323`, *Biomed Res Int* 2015).
- **Methodological Caveats Noted:** AndoSan trial `26933886` is single-blinded (rather than double-blinded). *Terminalia bellerica* trial `32933504` uses a febuxostat positive control without a placebo arm in CKD hyperuricemia.
- **Screened Out:** Shatavari PMID `40434025` was flagged as a `Retracted Publication` by PubMed and excluded. *Sparassis crispa* meta-analysis `29772715` pooled heterogeneous preclinical/cellular endpoints and was excluded to keep all 12 candidates grounded in direct human trials.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Aureobasidium pullulans Beta-Glucan (Polycan)",
      "pmid": "37350091",
      "rationale": "In a 12-week double-blind RCT of 80 adults aged 50 years or older with relatively low skeletal muscle mass, 1,000 mg/day Aureobasidium pullulans beta-glucan combined with resistance training improved right knee flexion strength by 4.49 Nm"
    },
    {
      "name": "Pleuran (Pleurotus ostreatus Beta-Glucan)",
      "pmid": "21249381",
      "rationale": "In a 3-month double-blind placebo-controlled RCT in 50 athletes, insoluble beta-(1,3/1,6)-glucan from Pleurotus ostreatus (pleuran) significantly reduced upper respiratory tract infection symptom incidence, increased circulating NK cell"
    },
    {
      "name": "Agaricus blazei Murill Extract (AndoSan)",
      "pmid": "26933886",
      "rationale": "In a 21-day randomized single-blinded placebo-controlled trial of 50 symptomatic ulcerative colitis patients, daily oral AndoSan improved symptom scores (p = 0.001), total fatigue (p = 0.023), and multiple HRQoL domains versus baseline,"
    },
    {
      "name": "Antrodia cinnamomea Mycelium Extract",
      "pmid": "32657670",
      "rationale": "In a 6-month double-blind placebo-controlled RCT of 28 patients with nonalcoholic steatohepatitis, Antrodia cinnamomea mycelium capsules significantly reduced TNF-alpha, SteatoTest (0.66 to 0.49, p < 0.029), and ActiTest (0.46 to 0.30, p <"
    },
    {
      "name": "Alpinia galanga Rhizome Extract (E-AG-01)",
      "pmid": "28910196",
      "rationale": "In a double-blind, double-dummy placebo-controlled crossover RCT in 59 healthy adults aged 18-40 years, proprietary Alpinia galanga extract E-AG-01 increased Attention Network Test mental alertness scores from baseline at 1, 3 (p = 0.042),"
    },
    {
      "name": "Sideritis scardica Extract (Greek Mountain Tea)",
      "pmid": "30042362",
      "rationale": "In a 28-day double-blind parallel-group RCT in 155 adults aged 50-70 years, 950 mg/day Sideritis scardica extract significantly reduced RVIP false alarms and state anxiety versus placebo (and anxiety vs 240 mg Ginkgo biloba) while"
    },
    {
      "name": "Melissa officinalis Phytosome",
      "pmid": "39683592",
      "rationale": "In a prospective double-blind placebo-controlled crossover RCT, phospholipid-carrier Melissa officinalis Phytosome lowered Insomnia Severity Index scores by 2.9 points vs placebo (6.8 vs 9.7, p = 0.003), increased slow-wave sleep duration"
    },
    {
      "name": "Cistanche tubulosa Extract",
      "pmid": "33477648",
      "rationale": "In a 12-week double-blind placebo-controlled RCT (26 analyzed subjects with pre-symptomatic or mild locomotive syndrome), 30% ethanolic Cistanche tubulosa extract improved step width (two-step test) and gait speed (5 m walking test) in"
    },
    {
      "name": "Gynostemma pentaphyllum Extract (Actiponin)",
      "pmid": "23804546",
      "rationale": "In a 12-week double-blind placebo-controlled RCT of 80 obese Korean adults, 450 mg/day heat-processed Gynostemma pentaphyllum extract (Actiponin) significantly reduced total abdominal fat area (p = 0.044), body weight (p < 0.05), body fat"
    },
    {
      "name": "Angelica keiskei Chalcone Extract (Ashitaba)",
      "pmid": "38557440",
      "rationale": "In a 12-week double-blind parallel-group RCT in 42 overweight adults (BMI 25 to <30), 16 mg/day encapsulated Ashitaba chalcone (10.1 mg 4-hydroxyderricin and 5.9 mg xanthoangelol) significantly reduced CT-measured abdominal visceral fat"
    },
    {
      "name": "Aframomum melegueta Seed Extract (AfperFit)",
      "pmid": "36329722",
      "rationale": "In a 12-week double-blind placebo-controlled RCT in 70 overweight adults, 250 mg twice daily 6-paradol-standardized Aframomum melegueta seed extract (AfperFit) significantly increased energy expenditure (p < 0.01) and reduced visceral fat"
    },
    {
      "name": "Terminalia bellerica Aqueous Extract",
      "pmid": "32933504",
      "rationale": "In a 24-week double-blind positive-controlled dose-response RCT in 59 chronic kidney disease subjects with hyperuricemia (55 completed), aqueous Terminalia bellerica extract at 500 mg and 1,000 mg twice daily reduced serum uric acid by"
    }
  ]
}
```