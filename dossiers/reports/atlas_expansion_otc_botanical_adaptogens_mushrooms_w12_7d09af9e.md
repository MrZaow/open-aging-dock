<!-- task_key=atlas_expansion:otc:botanical_adaptogens_mushrooms:w12 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 12 Discovery Rationale

To complement the 633 existing OpenAgingLab slugs (including prior fungal and branded botanical entries such as `Phellinus linteus`, `Sparassis crispa`, `Delphinol`, `Eriomin`, `Reducose`, and `Black Ginger Polymethoxyflavones`), this batch prioritizes **12 distinct genera and standardized preparations** with verified human clinical trials retrieved live via NCBI PubMed `esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`.

### Portfolio Coverage

1. **Medicinal Mushroom Extracts & Beta-Glucans (3 candidates)**
   - **Antrodia cinnamomea Mycelium Extract** (`PMID 32657670`, 2021): 6-month DB-PC RCT (*n* = 28 NASH patients) showing lower SteatoTest (0.66 → 0.49, *p* < 0.029), ActiTest (0.46 → 0.30, *p* < 0.029), and TNF-α with no reported adverse events; pilot sample warrants replication.
   - **Pleuran (*Pleurotus ostreatus* Beta-Glucan)** (`PMID 21249381`, 2011): 3-month DB-PC RCT (*n* = 50 athletes) reporting fewer URTI symptoms, higher circulating NK cells, and preserved phagocytosis; further supported by a 2025 multicenter pediatric RTI RCT (`PMID 41085920`, *n* = 249 enrolled, chewable pleuran + vitamin D/zinc vs vitamin D/zinc).
   - **Agaricus blazei Murill Extract (AndoSan)** (`PMID 26933886`, 2016): 21-day single-blinded PC RCT (*n* = 50 symptomatic UC; NCT01496053) improving symptom scores, total fatigue, and HRQoL domains with no harms reported, though fecal calprotectin did not change. Corroborated for immune cell/cytokine modulation by DB-PC RCT `PMID 25664323` (2015, multiple myeloma adjuvant setting).

2. **Cognitive, Stress & Neurotrophic Botanicals (5 candidates)**
   - **Sideritis scardica Extract (Greek Mountain Tea)** (`PMID 30042362`, 2018): 28-day DB-PC and *Ginkgo biloba*-controlled trial (*N* = 155, ages 50–70 y) showing fewer RVIP false alarms, lower state anxiety (950 mg), and acute prefrontal NIRS oxygenation gains.
   - **Dual Sage Extract (Cognivia)** (`PMID 33466627`, 2021): 29-day DB-PC RCT (*n* = 94, ages 30–60 y, 600 mg/day) combining *Salvia officinalis* polyphenols and *Salvia lavandulaefolia* terpenoids, yielding acute and chronic working memory and accuracy benefits.
   - **Oroxylum indicum Extract (Sabroxy)** (`PMID 34531736`, 2021): 12-week DB-PC RCT (*n* = 82 older adults, 500 mg BID) improving episodic memory, immediate word recall, and numeric working memory; MoCA total and between-group BDNF did not differ.
   - **Gastrodia elata Standardized Extract** (`PMID 42943254`, 2026): 12-week DB-PC RCT (*n* = 80, 76 FAS) in subjective memory complaints showing modest MoCA-K total change (+0.72 vs +0.13, *p* = 0.034) and exploratory delayed-recall/BDNF differences; trial was retrospectively registered (KCT0011966).
   - **Alpinia galanga Extract (EnXtra)** (`PMID 32412358`, 2021): 12-week randomized PC trial reporting higher Bond & Lader alertness and calmness (*p* < 0.001) without ECG QT, BP, heart rate, or sleep disruption.

3. **Metabolic, AMPK & Musculoskeletal Herbal RCTs (4 candidates)**
   - **Gynostemma pentaphyllum Extract (Actiponin)** (`PMID 23804546`, 2014): 12-week DB-PC RCT (*n* = 80, 450 mg/day) reducing abdominal fat area (*p* = 0.044), body fat mass (*p* < 0.0001), percent body fat (*p* < 0.0001), weight, and BMI. Mechanistic human link in 4-week crossover RCT `PMID 38004115` (2023, *n* = 16 males): elevated post-exercise muscle AMPK Thr172 phosphorylation and mitochondrial O2 flux.
   - **Labisia pumila Standardized Extract (SKF7)** (`PMID 37551550`, 2023): Multicenter Phase II DB-PC dose-ranging RCT (*N* = 133); 750 mg/day reduced percent weight (-2.92%), BMI (-2.92%), waist circumference (-2.19%), and WHtR (-2.29%) vs placebo (*p* < 0.01).
   - **Terminalia chebula Extract (AyuFlex)** (`PMID 28969626`, 2017): 84-day DB-PC RCT (*n* = 105, NCT02589249) showing better mKOOS global score (*p* = 0.023), activity-related knee discomfort (*p* = 0.001), and 6-minute walk distance (*p* = 0.047) at 250–500 mg BID.
   - **Salacia reticulata Standardized Extract** (`PMID 42663504`, 2026): 12-week DB-PC RCT (*n* = 100 prediabetes, 500 mg/day) attenuating FPG, 90/120-min PPG, OGTT AUCs, HbA1c, and triglycerides vs placebo (*p* < 0.05), while increasing 1,5-AG and altering total GLP-1.

### Deferred Verified Backups
Additional verified human RCT candidates held in reserve for future waves include *Andrographis paniculata* ParActin (`30968986`), *Eucommia ulmoides* Quanduzhong (`36703729`), *Asparagus racemosus* Shatavari (`41209045`), *Sceletium tortuosum* Zembrin (`32761980` / `23441963`), and *Avena sativa* Neuravena (`34658781`).

### Key Evidence Caveats
- *Agaricus blazei* (`26933886`) is single-blinded and short-term (21 days).
- *Antrodia cinnamomea* (`32657670`) is a small pilot (*n* = 28), and abstract dosing wording warrants full-text verification before listing a monograph dose.
- *Gastrodia elata* (`42943254`) was retrospectively registered and showed a small primary effect size.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Antrodia cinnamomea Mycelium Extract",
      "pmid": "32657670",
      "rationale": "6-month double-blind placebo-controlled RCT (n=28) in nonalcoholic steatohepatitis reported reduced SteatoTest (0.66 to 0.49, p<0.029), ActiTest (0.46 to 0.30, p<0.029), and TNF-alpha with no adverse events"
    },
    {
      "name": "Pleuran (Pleurotus ostreatus Beta-Glucan)",
      "pmid": "21249381",
      "rationale": "3-month double-blind placebo-controlled RCT in 50 athletes showed insoluble Pleurotus ostreatus beta-(1,3/1,6)-glucan reduced upper respiratory tract infection symptoms, increased circulating NK cells, and maintained phagocytosis during"
    },
    {
      "name": "Agaricus blazei Murill Extract (AndoSan)",
      "pmid": "26933886",
      "rationale": "21-day single-blinded placebo-controlled RCT (n=50 symptomatic ulcerative colitis, NCT01496053) improved symptom scores, total fatigue, and HRQoL domains without reported harms"
    },
    {
      "name": "Sideritis scardica Extract (Greek Mountain Tea)",
      "pmid": "30042362",
      "rationale": "28-day double-blind placebo- and Ginkgo-controlled RCT (N=155, ages 50-70) showed 950 mg/day reduced RVIP false alarms and state anxiety versus placebo, while both 475 and 950 mg acutely increased prefrontal cerebral oxygenation on NIRS."
    },
    {
      "name": "Dual Sage Extract (Cognivia)",
      "pmid": "33466627",
      "rationale": "29-day double-blind placebo-controlled RCT (n=94, ages 30-60) evaluating 600 mg/day of combined Salvia officinalis polyphenols and Salvia lavandulaefolia terpenoids demonstrated consistent acute and chronic improvements in working memory"
    },
    {
      "name": "Oroxylum indicum Extract (Sabroxy)",
      "pmid": "34531736",
      "rationale": "12-week double-blind placebo-controlled RCT (n=82 older adults with self-reported cognitive complaints, 500 mg twice daily) improved episodic memory, immediate word recall, numeric working memory, and learning rate"
    },
    {
      "name": "Gastrodia elata Standardized Extract",
      "pmid": "42943254",
      "rationale": "12-week double-blind placebo-controlled RCT (n=80, 76 FAS) in adults with subjective memory complaints showed modest MoCA-K total improvement (+0.72 vs +0.13, p=0.034) and exploratory delayed-recall and BDNF differences"
    },
    {
      "name": "Alpinia galanga Extract (EnXtra)",
      "pmid": "32412358",
      "rationale": "12-week randomized placebo-controlled trial in healthy adults (with or without caffeine) found increased Bond and Lader alertness and calmness scores (p<0.001) versus placebo without disrupting sleep quality, ECG QT interval, blood"
    },
    {
      "name": "Gynostemma pentaphyllum Extract (Actiponin)",
      "pmid": "23804546",
      "rationale": "12-week double-blind placebo-controlled RCT (n=80 adults with BMI >=25 kg/m2, 450 mg/day) significantly lowered abdominal fat area (p=0.044), body fat mass (p<0.0001), percent body fat (p<0.0001), weight, and BMI without clinically"
    },
    {
      "name": "Labisia pumila Standardized Extract (SKF7)",
      "pmid": "37551550",
      "rationale": "Multicenter Phase II double-blind placebo-controlled dose-ranging RCT (N=133 adults with obesity) showed 750 mg/day significantly reduced percent body weight (-2.92%), BMI (-2.92%), waist circumference (-2.19%), and waist-to-height ratio"
    },
    {
      "name": "Terminalia chebula Extract (AyuFlex)",
      "pmid": "28969626",
      "rationale": "84-day double-blind placebo-controlled RCT (n=105 healthy overweight adults aged 35-70, NCT02589249) improved mKOOS global score (p=0.023), activity-induced knee discomfort (p=0.001), and 6-minute walk distance (p=0.047) with comparable"
    },
    {
      "name": "Salacia reticulata Standardized Extract",
      "pmid": "42663504",
      "rationale": "12-week double-blind placebo-controlled RCT (n=100 adults with prediabetes, 500 mg/day) reduced fasting plasma glucose, 90/120-minute postprandial glucose, OGTT AUCs, HbA1c, and triglycerides versus placebo (p<0.05), while raising"
    }
  ]
}
```