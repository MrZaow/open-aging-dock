<!-- task_key=atlas_expansion:otc:botanical_adaptogens_mushrooms:w10 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 10 Expansion Overview: Botanical Adaptogens & Medicinal Mushrooms

This Wave 10 discovery pass identifies **12 novel OTC candidates** (`target: "otc"`) across **4 distinct medicinal mushroom beta-glucan/polysaccharide extracts** and **8 standardized botanical adaptogen or herbal RCT candidates**, avoiding overlap with the provided 40-item `existing_sample` (e.g., *Terminalia bellerica*, *Melissa officinalis* phytosome, *Aloysia citriodora*, *Aureobasidium pullulans* Polycan, *Cissus quadrangularis* CQR-300, *ETAS*, *Relora*, *BT-11*, *Tremella fuciformis*, *Fermented Red Ginseng*, *Zynamite*, *ERr 731*) and core longevity staples.

### Evidence Profile by Sub-Cluster

#### 1. Medicinal Mushroom Beta-Glucans & Standardized Extracts (4 Candidates)
- **Sparassis crispa Beta-Glucan (Cauliflower Mushroom)** (`PMID:29772715`, *Int J Mol Sci* 2018): Highest-hierarchy fungal entry in this wave—a systematic review and meta-analysis of RCTs examining metabolic, oncologic, anti-inflammatory, and antioxidant applications.
- **Phellinus linteus Extract (Sanghuang)** (`PMID:36042633`, *Medicine* 2022): CONSORT-compliant double-blind, placebo-controlled RCT assessing immunity enhancement and NK cell activity, complemented by a companion pilot RCT (`PMID:36221338`, *Medicine* 2022).
- **Agaricus blazei Murill Extract (AndoSan)** (`PMID:25664323`, *Biomed Res Int* 2015): Double-blind immunomodulatory clinical study in multiple myeloma undergoing autologous stem cell transplantation; additionally studied in a randomized single-blind IBD trial showing lower IL-2 in Crohn's disease (`PMID:27588816`, *Scand J Immunol* 2016).
- **Pleuran (Pleurotus ostreatus Beta-Glucan)** (`PMID:41085920`, *Adv Ther* 2025): Multicenter RCT demonstrating fewer respiratory tract infections with a chewable oyster-mushroom beta-glucan supplement; companion multicenter asthma RCT (`PMID:40021713`, *Sci Rep* 2025). Direct older-adult immunosenescence trials remain a notable evidence gap.

#### 2. Standardized Botanical Adaptogens & Herbal RCT Extracts (8 Candidates)
- **Gynostemma pentaphyllum Extract (Jiaogulan)** (`PMID:38004115`, *Nutrients* 2023): Mechanistically compelling longevity candidate showing altered mitochondrial respiration, AMPK signaling, and improved exercise performance in healthy untrained males. Prior 12-week double-blind RCT evidence (`PMID:23804546`, *Obesity* 2014) evaluated the heat-processed extract Actiponin for body weight and fat loss.
- **Cistanche tubulosa Extract** (`PMID:33477648`, *Nutrients* 2021): Double-blind, placebo-controlled RCT directly targeting healthy-aging physical mobility (pre-symptomatic/mild locomotive syndrome), improving walking ability and gait speed without notable adverse events.
- **Sideritis scardica Extract (Greek Mountain Tea)** (`PMID:30042362`, *Nutrients* 2018): Parallel-groups double-blind RCT assessing acute and chronic cognitive function, mood, and cerebral blood flow; corroborated by a 4-week SidTea+™ RCT evaluating blood pressure, VO2max, liver enzymes, and redox biomarkers (`PMID:38474625`, *Molecules* 2024).
- **Aframomum melegueta Seed Extract (6-Paradol)** (`PMID:36329722`, *Drug Des Devel Ther* 2022): Double-blind RCT of standardized extract AfperFit showing increased energy expenditure and reduced body weight and visceral fat in overweight adults.
- **Sceletium tortuosum Extract (Zembrin)** (`PMID:23441963`, *J Altern Complement Med* 2013): Standardized mesembrine-alkaloid adaptogen evaluated for safety and tolerability in a parallel-group, double-blind, placebo-controlled adult trial.
- **Kaempferia parviflora Extract (Black Ginger)** (`PMID:33272042`, *J Diet Suppl* 2022): Double-blind RCT reporting improved physical fitness, muscle strength, and HRV parameters in adolescent student-athletes; adult tolerability studied separately (`PMID:31517555`, *J Med Food* 2019).
- **Alpinia galanga Extract (E-AG-01)** (`PMID:28910196`, *J Am Coll Nutr* 2017): Placebo-controlled RCT evaluating mental alertness, sustained attention, and reduced caffeine crash with or without caffeine.
- **Avena sativa Wild Green Oat Extract** (`PMID:21711204`, *J Altern Complement Med* 2011): Acute attention/Stroop RCT in older adults, backed by EEG modulation (`PMID:21563962`, 2011) and a 2024 wellness double-blind RCT (`PMID:38962436`, *Front Nutr*).

### Key Caveats for Downstream Grading
- All cited PMIDs were live-verified via NCBI PubMed `esummary.fcgi`; abstract-level endpoints were cross-checked on PubMed summaries only without extrapolating unverified doses or effect sizes.
- Several trials enroll pediatric, adolescent-athlete, overweight, or disease-specific cohorts (*Pleuran*, *Kaempferia parviflora*, *Agaricus blazei* AndoSan, *Aframomum melegueta*)—downstream scoring should weight generalizability to healthy older adults accordingly.
- Check exact slug uniqueness against the full 564-entry atlas before insertion, particularly for widely known adaptogens such as *Gynostemma pentaphyllum*, *Avena sativa*, or *Sceletium tortuosum*.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Sparassis crispa Beta-Glucan (Cauliflower Mushroom)",
      "pmid": "29772715",
      "rationale": "A 2018 systematic review and meta-analysis of randomized controlled trials (Int J Mol Sci) evaluated Sparassis crispa (cauliflower mushroom) extracts for metabolic, oncologic, anti-inflammatory, and antioxidant applications."
    },
    {
      "name": "Phellinus linteus Extract (Sanghuang)",
      "pmid": "36042633",
      "rationale": "A CONSORT-compliant randomized, double-blind, placebo-controlled trial (Medicine, 2022) evaluated Phellinus linteus (sanghuang) extract for immune function and natural killer cell activity in humans."
    },
    {
      "name": "Agaricus blazei Murill Extract (AndoSan)",
      "pmid": "25664323",
      "rationale": "A randomized, double-blind clinical study (Biomed Res Int, 2015) assessed the immunomodulatory effects of the Agaricus blazei Murill-based mushroom extract AndoSan in patients with multiple myeloma undergoing autologous stem cell"
    },
    {
      "name": "Pleuran (Pleurotus ostreatus Beta-Glucan)",
      "pmid": "41085920",
      "rationale": "A multicenter randomized controlled trial (Adv Ther, 2025) demonstrated that a chewable pleuran-based Pleurotus ostreatus (oyster mushroom) beta-glucan supplement decreased respiratory tract infections in children."
    },
    {
      "name": "Gynostemma pentaphyllum Extract (Jiaogulan)",
      "pmid": "38004115",
      "rationale": "A randomized controlled trial in healthy untrained young males (Nutrients, 2023) found that Gynostemma pentaphyllum extract improved exercise performance and altered mitochondrial respiration and AMPK signaling."
    },
    {
      "name": "Sceletium tortuosum Extract (Zembrin)",
      "pmid": "23441963",
      "rationale": "A randomized, double-blind, parallel-group, placebo-controlled trial (J Altern Complement Med, 2013) evaluated the safety and tolerability of the standardized Sceletium tortuosum extract Zembrin in healthy adults."
    },
    {
      "name": "Kaempferia parviflora Extract (Black Ginger)",
      "pmid": "33272042",
      "rationale": "A randomized, double-blind, placebo-controlled clinical study (J Diet Suppl, 2022) reported that standardized Kaempferia parviflora (black ginger) extract enhanced physical fitness, muscle strength, and heart rate variability parameters in"
    },
    {
      "name": "Alpinia galanga Extract (E-AG-01)",
      "pmid": "28910196",
      "rationale": "A randomized, placebo-controlled human study (J Am Coll Nutr, 2017) evaluated standardized Alpinia galanga rhizome extract (E-AG-01) for mental alertness and sustained attention with or without caffeine, noting reduced caffeine crash when"
    },
    {
      "name": "Avena sativa Wild Green Oat Extract",
      "pmid": "21711204",
      "rationale": "A randomized controlled trial (J Altern Complement Med, 2011) assessed the acute effects of wild green oat (Avena sativa) herb extract on attention and Stroop Color-Word test performance in older adults."
    },
    {
      "name": "Sideritis scardica Extract (Greek Mountain Tea)",
      "pmid": "30042362",
      "rationale": "A double-blind, randomized, placebo-controlled, parallel-groups trial (Nutrients, 2018) evaluated acute and chronic cognitive, mood, and cerebral blood flow effects of Sideritis scardica (Greek mountain tea) extract in healthy adults."
    },
    {
      "name": "Cistanche tubulosa Extract",
      "pmid": "33477648",
      "rationale": "A placebo-controlled, randomized, double-blind study (Nutrients, 2021) found that Cistanche tubulosa Wight extract improved walking ability and gait speed without notable adverse events in adults with pre-symptomatic or mild locomotive"
    },
    {
      "name": "Aframomum melegueta Seed Extract (6-Paradol)",
      "pmid": "36329722",
      "rationale": "A randomized, double-blind, placebo-controlled clinical study (Drug Des Devel Ther, 2022) showed that 6-paradol-standardized Aframomum melegueta (grains of paradise) seed extract (AfperFit) increased energy expenditure and significantly"
    }
  ]
}
```