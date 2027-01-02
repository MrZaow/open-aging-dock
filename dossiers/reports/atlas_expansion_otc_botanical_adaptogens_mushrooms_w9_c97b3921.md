<!-- task_key=atlas_expansion:otc:botanical_adaptogens_mushrooms:w9 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 9 Expansion Scope

This wave adds **12 novel OTC candidates** aligned with `botanical_adaptogens_mushrooms`: **3 distinct medicinal fungus beta-glucan/mycelium extracts** (`Pleurotus ostreatus`, `Tremella fuciformis`, `Antrodia cinnamomea`) and **9 standardized botanical adaptogens / herbal RCT candidates** spanning neurocognition, stress reactivity, sleep architecture, visceral adiposity, glycemic control, hepatic steatosis, innate immunity, and late-life mobility.

All 12 candidate PMIDs were **live-verified via NCBI E-utilities** (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` full abstracts) with zero overlap against `existing_sample` (including avoiding *Terminalia chebula* due to *Terminalia bellerica* already appearing in the sample, and avoiding *Aureobasidium pullulans* Polycan, MGN-3, Ashitaba, *Alpinia galanga*, and *Aframomum melegueta*) or established core botanicals/mushrooms (ashwagandha, rhodiola, *Panax* ginseng, bacopa, ginkgo, lion's mane, reishi, cordyceps, chaga, turkey tail, maitake, AHCC, curcumin, boswellia, saffron, milk thistle).

## Evidence Clustering by Aging Domain

- **Medicinal Fungus Immunity, Metabolic & Hepatic Support:**
  - *Pleurotus ostreatus* insoluble β-(1,3/1,6)-D-glucan (Pleuran; PMID `21249381`, 2011) preserved phagocytosis, raised circulating NK cells, and reduced URTI symptom incidence over 3 months in athletes (n = 50); newer pediatric multicenter RCTs (PMIDs `40021713`, `41085920`) corroborate respiratory immunomodulation.
  - *Tremella fuciformis* β-glucan beverage (PMID `38439104`, 2024) reduced HbA1c (p = 0.047) and waist circumference (p = 0.022) in prediabetic adults over 12 weeks (n = 56). Note: reported p-values in the abstract compare baseline vs 12 weeks within the intervention arm, warranting larger between-group replication.
  - *Antrodia cinnamomea* mycelium (PMID `32657670`, 2021) significantly improved SteatoTest, ActiTest, and TNF-α over 6 months in NASH patients (n = 28) without adverse events.
- **Visceral Adiposity & Glycemic Aging:**
  - Purified *Kaempferia parviflora* polymethoxyflavones (12 mg/day; PMID `33475663`, 2021) reduced CT-quantified visceral and total fat area vs placebo over 12 weeks (n = 80), complementing earlier whole-extract visceral fat (PMID `30214264`) and elderly physical-fitness/oxidative-stress trials (PMID `22899957`).
  - *Fraxinus excelsior* seed extract (Glucevia, 1 g/day; PMID `24877717`, 2014) improved OGTT glucose AUC, 2 h glucose, fructosamine, glucagon, adiponectin:leptin ratio, and fat mass in adults aged 50–80 over a 3-week crossover trial (n = 22).
- **Cognition, Stress Reactivity & Sleep:**
  - *Sideritis scardica* (Greek Mountain Tea; PMID `30042362`, 2018) outperformed placebo and *Ginkgo biloba* on Day 28 state anxiety and RVIP false alarms while acutely boosting prefrontal HbO/oxygenation (N = 155 randomized, ages 50–70).
  - Dual-sage extract Cognivia (PMID `33466627`, 2021), *Polygala tenuifolia* BT-11 (PMID `19699261`, 2009), and rosmarinic-rich spearmint extract Neumentix (PMID `29314866`, 2018) each demonstrated RDBPC gains in working memory or CERAD cognitive scores across adult and older-adult cohorts.
  - *Sceletium tortuosum* Zembrin (PMID `23903032`, 2013) attenuated threat-related amygdala reactivity and amygdala-hypothalamus coupling via pharmaco-fMRI, with corroborating acute anxiety data in PMID `32761980` (2020).
  - *Aloysia citrodora* extract (PMID `38794761`, 2024) improved subjective sleep quality, actigraphy metrics, and nocturnal plasma melatonin over 90 days (n = 71).
- **Late-Life Mobility:**
  - *Cistanche tubulosa* 30% ethanolic extract (PMID `33477648`, 2021) improved two-step width and 5 m gait speed vs placebo over 12 weeks in adults >60 years with mild/pre-symptomatic locomotive syndrome (n = 26).

## Verification Notes & Limitations

- Sample sizes in several pilot RCTs (e.g., `23903032` n = 16, `24877717` n = 22, `33477648` n = 26, `32657670` n = 28) are modest; downstream grading should retain appropriate certainty downgrades for imprecision and single-center replication gaps.
- All botanical candidates represent standardized or purified single-plant/dual-species extracts; none of the selected primary trials are broad multi-herb mixtures.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Pleuran (Pleurotus ostreatus Beta-Glucan)",
      "pmid": "21249381",
      "rationale": "In a 3-month RDBPC trial in 50 athletes (Eur J Appl Physiol, 2011), insoluble beta-(1,3/1,6)-glucan from Pleurotus ostreatus (Imunoglukan) significantly reduced URTI symptom incidence, increased circulating NK cell counts, and prevented"
    },
    {
      "name": "Tremella fuciformis Beta-Glucan Extract",
      "pmid": "38439104",
      "rationale": "In a 12-week double-blind RCT in 56 overweight/obese prediabetic adults (BMC Nutr, 2024), a once-daily Tremella fuciformis (snow mushroom) beta-glucan beverage produced statistically significant within-group reductions in HbA1c (6.03% to"
    },
    {
      "name": "Antrodia cinnamomea Mycelium Extract",
      "pmid": "32657670",
      "rationale": "In a 6-month RDBPC trial in 28 NASH patients (J Am Coll Nutr, 2021), Antrodia cinnamomea mycelium (420 mg, three capsules/day vs starch placebo) reduced hepatic SteatoTest (0.66 to 0.49, p<0.029), ActiTest (0.46 to 0.30, p<0.029), and"
    },
    {
      "name": "Kaempferia parviflora Polymethoxyflavone",
      "pmid": "33475663",
      "rationale": "In a 12-week RDBPC trial in 80 overweight adults aged 20-64 (Food Funct, 2021), purified Kaempferia parviflora polymethoxyflavone (12 mg/day) significantly reduced CT-measured visceral fat area at 12 weeks and achieved lower visceral and"
    },
    {
      "name": "Sceletium tortuosum Extract (Zembrin)",
      "pmid": "23903032",
      "rationale": "In a double-blind, placebo-controlled crossover pharmaco-fMRI study in 16 healthy adults (Neuropsychopharmacology, 2013), a single 25 mg dose of standardized Sceletium tortuosum extract (dual 5-HT reuptake and PDE4 inhibitor) attenuated"
    },
    {
      "name": "Sideritis scardica Extract (Greek Mountain Tea)",
      "pmid": "30042362",
      "rationale": "In a 28-day parallel RDBPC trial randomizing 155 older adults aged 50-70 (Nutrients, 2018), 950 mg/day Greek mountain tea reduced RVIP false alarms and state anxiety vs placebo (and anxiety vs 240 mg Ginkgo biloba), while 475 and 950 mg"
    },
    {
      "name": "Dual-Sage Extract (Cognivia)",
      "pmid": "33466627",
      "rationale": "In a 29-day parallel RDBPC trial in 94 healthy adults aged 30-60 (Nutrients, 2021), 600 mg/day of combined Salvia officinalis polyphenols and Salvia lavandulaefolia terpenoids produced consistent acute and chronic improvements in working"
    },
    {
      "name": "Polygala tenuifolia Root Extract (BT-11)",
      "pmid": "19699261",
      "rationale": "In an RDBPC study in elderly humans (n=28 BT-11 vs n=25 placebo; Neurosci Lett, 2009), standardized Polygala tenuifolia root extract (BT-11) significantly increased total CERAD cognitive scores, notably improving word list recognition,"
    },
    {
      "name": "Spearmint Polyphenol Extract (Neumentix)",
      "pmid": "29314866",
      "rationale": "In a 90-day RDBPC trial in 90 adults with age-associated memory impairment (mean age 59.4 y; J Altern Complement Med, 2018), 900 mg/day rosmarinic-acid-rich Mentha spicata extract improved working memory quality (+15%, p=0.0469), spatial"
    },
    {
      "name": "Aloysia citrodora Extract (Lemon Verbena)",
      "pmid": "38794761",
      "rationale": "In a 90-day RDBPC trial in 71 healthy adults with sleep disturbances (Nutrients, 2024), Aloysia citrodora extract improved VAS sleep quality (p=0.021), PSQI total score (p=0.008), latency (p=0.027), efficiency (p=0.023), actigraphy sleep"
    },
    {
      "name": "Fraxinus excelsior Seed Extract (Glucevia)",
      "pmid": "24877717",
      "rationale": "In a 7-week crossover RDBPC trial in 22 overweight/obese adults aged 50-80 (Phytomedicine, 2014), 1 g/day standardized Fraxinus excelsior seed extract for 3 weeks alongside a -15% energy diet lowered OGTT glucose AUC (-28.2%, p<0.01) and 2"
    },
    {
      "name": "Cistanche tubulosa Extract",
      "pmid": "33477648",
      "rationale": "In a 12-week RDBPC trial in 26 adults over 60 years old with pre-symptomatic or mild locomotive syndrome (Nutrients, 2021), 30% ethanolic Cistanche tubulosa extract significantly improved step width (two-step test) and gait speed (5 m walk"
    }
  ]
}
```