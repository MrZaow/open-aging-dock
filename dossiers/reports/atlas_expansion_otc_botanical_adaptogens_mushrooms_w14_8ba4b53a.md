<!-- task_key=atlas_expansion:otc:botanical_adaptogens_mushrooms:w14 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 14 Expansion Analysis: Botanical Adaptogens & Medicinal Mushrooms (OTC)

This wave adds 12 genuinely novel, non-staple OTC candidates—4 medicinal mushroom β-glucans/extracts and 8 standardized botanical adaptogens or herbal RCT interventions—selected to avoid overlap with the 685-slug atlas, the provided 40-item `existing_sample`, and mainstream staples (e.g., ashwagandha, rhodiola, lion's mane, reishi, cordyceps, curcumin, berberine, boswellia). Every primary PMID was live-verified via NCBI E-utilities (`esummary.fcgi` + `efetch.fcgi` abstract audit) with zero retractions detected.

### Domain Coverage & Aging Relevance

- **Medicinal mushroom β-glucans & fungal extracts (4):**
  - *Pleuran* (`Pleurotus ostreatus` insoluble β-(1,3/1,6)-glucan, PMID 21249381) anchors innate immune resilience (NK cells, phagocytosis, URTI incidence), further reinforced by a 2025 multicenter RCT in perennial asthma (`pleuran` + vitamin C vs. vitamin C, PMID 40021713).
  - *Tremella fuciformis* (snow fungus β-glucan, PMID 38439104) provides a 2024 human RCT signal in prediabetes (HbA1c and waist circumference).
  - *Antrodia cinnamomea* mycelium (PMID 32657670) targets hepatic aging/steatohepatitis (6-month NASH RCT lowering TNF-α, SteatoTest, and ActiTest).
  - *Agaricus blazei* Murrill (`AndoSan`, PMID 26933886) covers mucosal inflammation, fatigue, and quality of life; complementary double-blind immunomodulation data exist in multiple myeloma (PMID 25664323).

- **Cognitive, stress, and sleep adaptogens (3):**
  - *Polygala tenuifolia* BT-11 (PMID 19699261) demonstrates CERAD memory gains specifically in older adults.
  - *Sideritis scardica* (Greek mountain tea, PMID 30042362) contributes the largest trial in this wave (N=155, ages 50–70, active *Ginkgo biloba* comparator) with acute prefrontal NIRS blood flow and 28-day attention/anxiety benefits; a 2024 `SidTea+` RCT (PMID 38474625) adds blood pressure and redox findings.
  - *Aloysia citrodora* (lemon verbena, PMID 38794761) shows 90-day objective actigraphy, PSQI, and nocturnal melatonin improvements; `Planox` lemon verbena (PMID 34104096) adds exercise oxidative stress/recovery evidence.

- **Immunosenescence, cardiometabolic, endocrine, and skeletal aging (5):**
  - *Scutellaria baicalensis* + *Acacia catechu* (`UP446`, PMID 36413261) is a triple-blind 2023 RCT in adults aged 40–80 showing enhanced influenza vaccine antibody response and GSH-Px.
  - *Angelica gigas* Nakai (`AGNE`, PMID 32023922) reduces fasting TG, VLDL-C, and TG/HDL-C in borderline hypertriglyceridemia.
  - *Cyclocarya paliurus* leaf extract (PMID 37293505) modulates gut microbiota (*Faecalibacterium*, *Akkermansia*, SCFAs) and beats glipizide on TG, HDL-C, and DBP in T2DM (open-label caveat noted).
  - *Asparagus racemosus* (Shatavari, PMID 41209045) delivers 2025 perimenopausal RCT evidence across MRS, PSS, fatigue, vigor, and hot flashes (with a three-arm 2025 follow-up in PMID 41394012).
  - *Cissus quadrangularis* (PMID 35523116) slows postmenopausal bone turnover (%P1NP) over 24 weeks, though BMD did not yet diverge vs. placebo.

### Methodological Notes & Screening Caveats

- Several trials are pilot-scale or open/single-blinded (PMID 26933886 single-blind; PMID 37293505 open-label; PMID 32657670 n=28); evidence grades should reflect these limitations during curation.
- *Grifola frondosa* strain Y10M (2026 cognition/NK RCT, PMID 42055721) was held back from the final 12 list only to prevent potential slug collision with generic maitake entries, and `Sparassis crispa` meta-analysis (PMID 29772715) was excluded due to mixed/unclear study selection in its abstract.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Pleuran (Pleurotus ostreatus β-Glucan)",
      "pmid": "21249381",
      "rationale": "In a 3-month double-blind, placebo-controlled RCT in 50 athletes, insoluble β-(1,3/1,6)-glucan from Pleurotus ostreatus (Imunoglukan) significantly reduced URTI symptom incidence, increased circulating NK cells, and prevented the"
    },
    {
      "name": "Tremella fuciformis (Snow Fungus β-Glucan)",
      "pmid": "38439104",
      "rationale": "In a 12-week double-blind RCT in 56 overweight or obese prediabetic adults, a daily Tremella fuciformis beverage improved HbA1c (6.03% to 5.96%, p=0.047, d=0.39) and waist circumference (95.2 to 93.46 cm, p=0.022, d=0.45) with no reported"
    },
    {
      "name": "Antrodia cinnamomea Mycelium Extract",
      "pmid": "32657670",
      "rationale": "In a 6-month double-blind, placebo-controlled RCT in 28 NASH patients, three capsules daily of Antrodia cinnamomea mycelium (420 mg) significantly lowered TNF-α, SteatoTest (0.66 to 0.49, p<0.029), and ActiTest (0.46 to 0.30, p<0.029) with"
    },
    {
      "name": "Agaricus blazei Murrill Extract (AndoSan)",
      "pmid": "26933886",
      "rationale": "In a 21-day randomized, single-blind, placebo-controlled study in 50 ulcerative colitis patients, oral AndoSan significantly improved symptom scores (5.88 to 4.50, p=0.001), total fatigue (16.6 to 15.1, p=0.023), and multiple HRQoL domains"
    },
    {
      "name": "Polygala tenuifolia Root Extract (BT-11)",
      "pmid": "19699261",
      "rationale": "In a double-blind, placebo-controlled RCT in older adults (n=28 BT-11 vs. n=25 placebo), BT-11 root extract significantly improved total CERAD cognitive scores, including word list recognition, constructional recall and praxis, and"
    },
    {
      "name": "Sideritis scardica Extract (Greek Mountain Tea)",
      "pmid": "30042362",
      "rationale": "In a double-blind, placebo-controlled RCT in 155 healthy adults aged 50-70 (475 or 950 mg vs. Ginkgo biloba 240 mg or placebo), 950 mg reduced RVIP false alarms and state anxiety at Day 28, while both doses acutely raised prefrontal HbO"
    },
    {
      "name": "Angelica gigas Nakai Extract (AGNE)",
      "pmid": "32023922",
      "rationale": "In a 12-week double-blind, placebo-controlled RCT in 100 adults with fasting triglycerides of 130-200 mg/dL, 1 g/day AGNE (200 mg/day extract) significantly lowered triglycerides, VLDL-C, and TG/HDL-C ratio versus placebo (p<0.05) without"
    },
    {
      "name": "Aloysia citrodora Extract (Lemon Verbena)",
      "pmid": "38794761",
      "rationale": "In a 90-day double-blind, placebo-controlled RCT in 71 healthy adults with sleep disturbances, Aloysia citrodora improved VAS sleep quality (6.5 vs. 5.5, p=0.021), overall PSQI (5.8, p=0.008), actigraphy sleep metrics (p=0.001), and"
    },
    {
      "name": "Asparagus racemosus Root Extract (Shatavari)",
      "pmid": "41209045",
      "rationale": "In an 8-week double-blind, placebo-controlled RCT in 80 perimenopausal women (73 completed), 300 mg/day Shatavari root extract significantly improved MRS and PSS scores (p<0.0001), hot flashes (p=0.002), fatigue (p=0.019), and vigor"
    },
    {
      "name": "Cyclocarya paliurus Leaf Extract",
      "pmid": "37293505",
      "rationale": "In an 84-day open-label RCT in 38 T2DM patients (2:1 vs. glipizide), Cyclocarya paliurus improved HbA1c and glycemic tolerance while outperforming glipizide on triglycerides, HDL-C, and diastolic blood pressure, enriching Faecalibacterium,"
    },
    {
      "name": "Scutellaria & Acacia Extract (UP446)",
      "pmid": "36413261",
      "rationale": "In a 56-day randomized, triple-blind, placebo-controlled trial in 50 adults aged 40-80 vaccinated against influenza on Day 28, UP446 raised post-vaccination total IgA/IgG (p<=0.026), influenza B-specific IgG (+19.4% from Day 28-56,"
    },
    {
      "name": "Cissus quadrangularis Extract",
      "pmid": "35523116",
      "rationale": "In a 24-week randomized, placebo-controlled trial in 134 postmenopausal women with osteopenia (108 completed), 1.2 and 1.6 g/day reduced %P1NP bone turnover marker versus placebo (-3.36% and -9.95%, p<0.01, exceeding LSC) with stable CTX"
    }
  ]
}
```