<!-- task_key=atlas_expansion:otc:botanical_adaptogens_mushrooms:w13 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 13 Expansion Summary: Botanical Adaptogens, Medicinal Mushrooms & Herbal RCTs

Twelve novel, standalone OTC candidates (4 fungal/mushroom beta-glucans and extracts, 8 standardized botanical adaptogens and herbal extracts) were selected to expand the OpenAgingLab atlas beyond the 657 existing entries and core staples. Every candidate was verified directly against live NCBI PubMed records (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` full abstracts) with zero overlap against `existing_sample`, even at the genus level.

### Medicinal Mushroom Beta-Glucans & Fungal Extracts (4)
- **Aureobasidium pullulans Beta-Glucan (Polycan)** (`PMID:37350091`): Black yeast beta-glucan distinct from *Saccharomyces* preparations. In adults aged 50+ with relatively low lean mass performing resistance training, 1,000 mg/day for 12 weeks improved knee flexion torque, per-protocol handgrip strength, and 400 m walk performance with no adverse events.
- **Phellinus linteus Extract (Sanghuang)** (`PMID:36042633`): In a CONSORT-reported 8-week DB-RCT (n=98), 1,000 mg/day enhanced NK cell cytotoxicity versus dextrin placebo with no hepatic or renal safety signals.
- **Antrodia cinnamomea Mycelium Extract** (`PMID:32657670`): Taiwanese medicinal fungus studied in a 6-month DB-RCT in NASH (n=28), reducing TNF-alpha and improving FibroMax SteatoTest and ActiTest scores. *Caveat:* small sample; a separate 12-week trial in subhealth Japanese adults (`PMID:36476310`) showed null primary PP outcomes with subgroup benefit only in regular drinkers.
- **Pleuran (Pleurotus ostreatus Beta-Glucan)** (`PMID:21249381`): Insoluble beta-(1,3/1,6)-glucan from oyster mushroom tested in a 3-month DB-RCT in athletes (n=50), reducing URTI symptom incidence while increasing NK cell count and preserving phagocytosis. *Caveat:* milligram dose is not stated in the abstract.

### Standardized Botanical Adaptogens & Herbal RCT Candidates (8)
- **Red Platycodon grandiflorus Root Extract** (`PMID:34735908`): Steamed (red) balloon flower root extract (1,500 mg/day, 8 weeks, n=100 enrolled/87 completed) improved NK cell activity and IFN-gamma versus placebo.
- **Perilla frutescens Leaf Extract** (`PMID:41901135`): Standardized purple perilla ethanol extract (500 mg/day, 12 weeks, n=100) outperformed placebo on K-MMSE-2 and ADAS-Cog total scores in cognitive impairment without plasma A-beta or BDNF separation.
- **Polygala tenuifolia Root Extract (BT-11)** (`PMID:19699261`): Standardized root extract improving total CERAD scores in elderly adults (n=53). *Caveat:* older trial with dose and duration omitted from the abstract; confirmatory modern RCTs are needed.
- **Scutellaria lateriflora Extract** (`PMID:40362800`): Chemically characterized extract (400 mg/day, 56-day crossover, n=66) improved PSQI and sleep-wake parameters in mild-to-moderate primary insomnia with zero reported adverse effects.
- **Sideritis scardica Extract** (`PMID:30042362`): Greek mountain tea extract (950 mg/day, 28 days, n=155 older adults) lowered RVIP false alarms and state anxiety versus placebo and Ginkgo biloba, with acute Day-1 prefrontal CBF increases on NIRS.
- **Salacia reticulata Standardized Extract** (`PMID:42663504`): Alpha-glucosidase-modulating botanical (500 mg/day, 12 weeks, n=100 prediabetes) attenuated fasting and OGTT postprandial glucose exposure, HbA1c, and triglycerides with total GLP-1 modulation.
- **Eucommia ulmoides Bark Extract (8% PG)** (`PMID:22214253`): Aqueous bark extract standardized to pinoresinol di-beta-D-glucoside lowered 24-h ABPM by 7.5/3.9 mmHg at 1 g TID (n=30, 2 weeks), while 500 mg TID (n=24, 8 weeks) was null.
- **Portulaca oleracea Extract (Purslane)** (`PMID:39135554`): At 700 mg/day alongside caloric restriction in NAFLD (n=70, 8 weeks), reduced elastography liver stiffness, steatosis index, ALT/AST/GGT, glycemia, lipids, and systolic BP.

### Quality Screening Exclusions
- **Sparassis crispa** (`PMID:29772715`) was excluded after abstract review revealed a heterogeneous meta-analysis mixing preclinical/tumor experiments with clinical outcomes.
- **Angelica gigas Nakai** (`PMID:32023922`) was held back to avoid genus-level confusion with *Angelica keiskei* (Ashitaba) already present in `existing_sample`.
- **Note on evidence certainty:** Several candidates rely on single-center or regional RCTs (n=28–155) and should be tagged as emerging or preliminary evidence inside the atlas pending independent replication and standardized regulatory review.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Aureobasidium pullulans Beta-Glucan (Polycan)",
      "pmid": "37350091",
      "rationale": "In a 12-week double-blind RCT (Food Funct, 2023; n=80 adults aged >=50 years with low lean mass), 1,000 mg/day of black yeast beta-glucan (APbetaG) plus resistance training improved right knee flexion strength by 4.49 Nm vs placebo (ITT,"
    },
    {
      "name": "Phellinus linteus Extract (Sanghuang)",
      "pmid": "36042633",
      "rationale": "In a CONSORT-randomized, double-blind, placebo-controlled trial (Medicine, 2022; n=98 adults), 1,000 mg/day of Phellinus linteus extract for 8 weeks significantly increased natural killer cell activity versus dextrin placebo (p<0.05) via"
    },
    {
      "name": "Antrodia cinnamomea Mycelium Extract",
      "pmid": "32657670",
      "rationale": "In a 6-month double-blind RCT in patients with nonalcoholic steatohepatitis (J Am Coll Nutr, 2021; n=28), Antrodia cinnamomea mycelium capsules (three capsules/day; 420 mg ACM vs starch placebo) lowered TNF-alpha and improved SteatoTest"
    },
    {
      "name": "Pleuran (Pleurotus ostreatus Beta-Glucan)",
      "pmid": "21249381",
      "rationale": "In a 3-month double-blind, placebo-controlled RCT (Eur J Appl Physiol, 2011; n=50 athletes), pleuran—an insoluble beta-(1,3/1,6)-glucan from Pleurotus ostreatus—significantly reduced upper respiratory tract infection symptom incidence and"
    },
    {
      "name": "Red Platycodon grandiflorus Root Extract",
      "pmid": "34735908",
      "rationale": "In an 8-week double-blind RCT (Phytomedicine, 2021; n=100 enrolled, 87 completed, ages 20-75), steamed red Platycodon grandiflorus root extract (1,500 mg/day; 750 mg twice daily) yielded significantly higher NK cell activity (p=0.005) and"
    },
    {
      "name": "Perilla frutescens Leaf Extract",
      "pmid": "41901135",
      "rationale": "In a 12-week double-blind RCT in adults with cognitive impairment (Nutrients, 2026; n=100), 500 mg/day of standardized purple Perilla frutescens leaf ethanol extract produced significantly greater improvements in K-MMSE-2 and ADAS-Cog"
    },
    {
      "name": "Polygala tenuifolia Root Extract (BT-11)",
      "pmid": "19699261",
      "rationale": "In a double-blind, placebo-controlled RCT in elderly humans (Neurosci Lett, 2009; n=53: 28 BT-11, 25 placebo), the standardized Polygala tenuifolia root extract BT-11 significantly improved total CERAD cognitive scores compared with"
    },
    {
      "name": "Scutellaria lateriflora Extract",
      "pmid": "40362800",
      "rationale": "In a randomized, double-blind, placebo-controlled crossover trial in mild-to-moderate primary insomnia (Nutrients, 2025; n=66, ages 18-70), 400 mg/day of chemically characterized Scutellaria lateriflora extract for 56 days (28-day washout)"
    },
    {
      "name": "Sideritis scardica Extract",
      "pmid": "30042362",
      "rationale": "In a double-blind, parallel-group RCT in older adults aged 50-70 (Nutrients, 2018; n=155 randomized), 950 mg/day of Sideritis scardica extract for 28 days reduced RVIP false alarms versus placebo and lowered state anxiety versus both"
    },
    {
      "name": "Salacia reticulata Standardized Extract",
      "pmid": "42663504",
      "rationale": "In a 12-week double-blind RCT in adults with prediabetes (J Med Food, 2026; n=100), 500 mg/day of standardized Salacia reticulata extract significantly reduced fasting glucose, 90/120-min postprandial glucose, OGTT glucose AUCs (0-120"
    },
    {
      "name": "Eucommia ulmoides Bark Extract (8% PG)",
      "pmid": "22214253",
      "rationale": "In a placebo-controlled clinical trial of aqueous Eucommia ulmoides bark extract standardized to 8% pinoresinol di-beta-D-glucoside (Altern Med Rev, 2011), 1 g three times daily for 2 weeks (n=30, BP 120-160/80-100 mmHg) reduced 24-hour"
    },
    {
      "name": "Portulaca oleracea Extract (Purslane)",
      "pmid": "39135554",
      "rationale": "In an 8-week double-blind RCT in NAFLD patients on a calorie-restricted diet (Front Nutr, 2024; n=70), 700 mg/day of Portulaca oleracea supplement significantly improved elastography-measured liver stiffness and hepatorenal ultrasound"
    }
  ]
}
```