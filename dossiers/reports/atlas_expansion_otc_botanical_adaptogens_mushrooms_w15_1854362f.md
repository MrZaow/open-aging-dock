<!-- task_key=atlas_expansion:otc:botanical_adaptogens_mushrooms:w15 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 15 Discovery Summary (`botanical_adaptogens_mushrooms`, OTC)

All 12 candidates were selected to complement a mature 747-slug atlas by avoiding classic staples (e.g., Ashwagandha, Rhodiola, Ginseng, Lion's Mane, Reishi, Cordyceps) and every entry in `existing_sample` (including `Pleuran`, `Tremella fuciformis`, `Fermented Red Ginseng`, `UP446`, `ERr 731`, `Panduratin A`, `Oligonol`, `Reducose`, and `Gnetin C`). Every PMID, design detail, dose, sample size, and outcome below was verified live via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`).

### Selected Candidates (12)

| # | Candidate | Category | PMID | Evidence & Aging/Health Domain |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Antrodia cinnamomea Mycelium Extract | Mushroom | 32657670 | 2021 RCT (*J Am Coll Nutr*, n=28, 6 mo): SteatoTest & ActiTest improved (p<0.029), lower TNF-α |
| 2 | Lignosus rhinocerus Extract (TM02®) | Mushroom | 42793253 | 2026 RCT (*Curr Issues Mol Biol*, 108 randomized; mPP n=25 vs 31): AR symptom control & IL-5 link |
| 3 | Phellinus linteus Extract (Sanghuang) | Mushroom | 36042633 | 2022 RCT (*Medicine*, n=98, 1000 mg/d × 8 wk): NK cell activity increased vs placebo (p<0.05) |
| 4 | Sparassis crispa Extract (Hanabiratake) | Mushroom | 24018675 | 2013 RCT (*Biosci Biotechnol Biochem*): lower cheek transepidermal water loss at 4 wk |
| 5 | Green Oat Herb Extract (Avena sativa, Cognitaven®) | Adaptogen/Herb | 32485993 | 2020 RCT (*Nutrients*, n=132, 430–1290 mg/d × 29 d): working memory, multitasking & stress response |
| 6 | Lemon Verbena Extract (Aloysia citrodora) | Adaptogen/Herb | 38794761 | 2024 RCT (*Nutrients*, n=71, 90 d): VAS, PSQI, actigraphy sleep & nocturnal melatonin improved |
| 7 | Greek Mountain Tea Extract (Sideritis scardica) | Adaptogen/Herb | 30042362 | 2018 RCT (*Nutrients*, n=155, 50–70 y, 28 d): RVIP, state anxiety & cerebral HbO/Ox% vs placebo/Ginkgo |
| 8 | Ashitaba Chalcone Extract (Angelica keiskei) | Herb Extract | 38557440 | 2024 RCT (*Int J Food Sci Nutr*, n=42, 16 mg/d × 12 wk): CT visceral fat area (p<0.05) & waist (p<0.01) |
| 9 | Polygala tenuifolia Root Extract (BT-11) | Adaptogen/Herb | 19699261 | 2009 RCT (*Neurosci Lett*, elderly n=28 vs 25): total CERAD & memory subscales improved |
| 10 | Purple Perilla Leaf Extract (Perilla frutescens) | Herb Extract | 41901135 | 2026 RCT (*Nutrients*, n=100, 500 mg/d × 12 wk): K-MMSE-2 & ADAS-Cog improved in cognitive impairment |
| 11 | Labisia pumila Standardized Extract (SKF7®) | Adaptogen/Herb | 37551550 | 2023 Phase 2 RCT (*Diabetes Obes Metab*, n=133): 750 mg/d cut BW, BMI, WC & WHtR (p<0.01) |
| 12 | Total Glucosides of Peony (Paeonia lactiflora) | Herb Extract | 40046738 | 2025 Meta-analysis (*Front Pharmacol*, 36 RCTs, n=3,140): PASI 60 RR 1.32 & PASI 50 RR 1.44 |

### Methodological Notes & Screened Deferrals

- **Caveats to preserve in downstream scoring:** `32657670` is small (n=28); `42793253` reported significant efficacy in the modified per-protocol set (n=25 vs 31 of 108 randomized); `24018675` omits exact sample size and dose in its PubMed abstract; `32485993` found cognitive/physiological stress benefits without mood changes; `41901135` improved cognitive scores without altering plasma Aβ or BDNF; `40046738` evaluates adjunctive use with conventional psoriasis therapy rather than monotherapy.
- **Screened and deferred:** `Pistacia lentiscus` HYPER-MASTIC (`42885189`, null primary 24-h BP endpoint), `Eucommia ulmoides` Quanduzhong (`41132538`, null overall SD/CV), `Pleurotus eryngii` (`34798266`, whole-mushroom meal and same genus as existing `Pleuran`), `Agaricus blazei` AndoSan™ (`31581605`, blended mushroom extract), and `Uncaria tomentosa` C-Med-100 (`11515717`, small 2001 trial n=12).
- **Evidence hygiene:** No repository files were modified, no git or Supabase operations were executed, and zero unverified claims were added beyond the fetched NCBI PubMed abstracts.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Antrodia cinnamomea Mycelium Extract",
      "pmid": "32657670",
      "rationale": "In a 6-month randomized, double-blind, placebo-controlled trial in 28 adults with nonalcoholic steatohepatitis taking three capsules daily (420 mg mycelium vs. starch placebo), Antrodia cinnamomea lowered TNF-α and improved SteatoTest"
    },
    {
      "name": "Lignosus rhinocerus Extract (TM02®)",
      "pmid": "42793253",
      "rationale": "Cultivated Tiger Milk mushroom sclerotium extract (TM02®) was tested in a 30-day double-blind randomized trial (108 allergic rhinitis patients randomized; mPP n=25 vs. 31 placebo), significantly improving TNSS12hrs (β=-3.70, p<0.001),"
    },
    {
      "name": "Phellinus linteus Extract (Sanghuang)",
      "pmid": "36042633",
      "rationale": "In an 8-week CONSORT randomized, double-blind, placebo-controlled trial in 98 adults receiving 1,000 mg/day Phellinus linteus extract versus dextrin placebo, natural killer cell activity increased significantly compared with placebo"
    },
    {
      "name": "Sparassis crispa Extract (Hanabiratake)",
      "pmid": "24018675",
      "rationale": "Oral intake of the edible cauliflower mushroom Sparassis crispa lowered cheek transepidermal water loss versus control after 4 weeks in a randomized, double-blind, placebo-controlled human study, aligning with increased stratum corneum"
    },
    {
      "name": "Green Oat Herb Extract (Avena sativa, Cognitaven®)",
      "pmid": "32485993",
      "rationale": "A 29-day dose-ranging double-blind RCT in 132 healthy adults aged 35–65 (430, 860, or 1,290 mg/day vs. placebo) found that acute 1,290 mg and chronic 430 mg and 1,290 mg doses significantly improved Corsi Blocks working memory and"
    },
    {
      "name": "Lemon Verbena Extract (Aloysia citrodora)",
      "pmid": "38794761",
      "rationale": "In a 90-day randomized, double-blind, placebo-controlled trial in 71 healthy adults with sleep disturbances (n=33 extract vs. n=38 placebo), Aloysia citrodora improved VAS sleep quality (p=0.021), PSQI total (p=0.008), sleep latency"
    },
    {
      "name": "Greek Mountain Tea Extract (Sideritis scardica)",
      "pmid": "30042362",
      "rationale": "A 28-day double-blind parallel RCT randomizing 155 adults aged 50–70 to 475 or 950 mg Sideritis scardica, 240 mg Ginkgo biloba, or placebo found that 950 mg reduced RVIP false alarms versus placebo and lowered state anxiety versus both"
    },
    {
      "name": "Ashitaba Chalcone Extract (Angelica keiskei)",
      "pmid": "38557440",
      "rationale": "A 12-week double-blind, parallel-group RCT in 42 overweight adults (17 men, 25 women; BMI 25 to <30) showed that 16 mg/day standardized Ashitaba chalcone (10.1 mg 4-hydroxyderricin and 5.9 mg xanthoangelol) significantly reduced"
    },
    {
      "name": "Polygala tenuifolia Root Extract (BT-11)",
      "pmid": "19699261",
      "rationale": "In a randomized, double-blind, placebo-controlled trial in elderly adults (n=28 BT-11 vs. n=25 placebo), standardized Polygala tenuifolia root extract (BT-11) produced significantly greater total CERAD cognitive score gains than placebo."
    },
    {
      "name": "Purple Perilla Leaf Extract (Perilla frutescens)",
      "pmid": "41901135",
      "rationale": "A 2026 randomized, double-blind, placebo-controlled 12-week trial in 100 adults with cognitive impairment (50 vs. 50) evaluated 500 mg/day standardized ethanol extract of Perilla frutescens leaves and found significantly greater"
    },
    {
      "name": "Labisia pumila Standardized Extract (SKF7®)",
      "pmid": "37551550",
      "rationale": "In a multicenter, double-blind, placebo-controlled Phase 2 dose-ranging RCT in 133 adults with obesity, 750 mg/day SKF7® significantly reduced percentage body weight (-2.915%), BMI (-2.921%), waist circumference (-2.187%), and"
    },
    {
      "name": "Total Glucosides of Peony (Paeonia lactiflora)",
      "pmid": "40046738",
      "rationale": "A 2025 systematic review and meta-analysis of 36 RCTs (3,140 participants) found that adding standardized Paeonia lactiflora root extract (total glucosides of paeony) to conventional psoriasis therapy outperformed conventional therapy"
    }
  ]
}
```