<!-- task_key=atlas_expansion:otc:polyphenols_flavonoids:w13 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 13 Polyphenols & Flavonoids Expansion (`otc`)

Twelve distinct dietary polyphenols, bioavailable modified glycosides, phlorotannins, ellagitannins, prenylflavanones, isoflavans, and rare botanical anthocyanins were selected to expand the OpenAgingLab OTC atlas (633 existing slugs) without duplicating `existing_sample` entries (e.g., eriocitrin, bergamot phytosome, maqui berry, Moro blood orange, black raspberry, piceatannol, S-equol, spearmint rosmarinic acid, black ginger PMFs, rosehip tiliroside, SDG) or core staples (resveratrol, quercetin, curcumin, EGCG).

Every PMID below was retrieved and inspected live via NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`).

| Candidate | Subclass | PMID | Journal (Year) | Design & Key Human Finding |
| :--- | :--- | :--- | :--- | :--- |
| Gnetin C (Melinjo Seed Stilbene) | Stilbene (*Gnetum gnemon*) | 31234376 | *Nutrients* (2019) | 14-day DB-PC RCT (n=12): higher NKG2D+/NKp46+ NK cells & cytotoxicity; no side effects. |
| Enzymatically Modified Isoquercitrin (EMIQ) | Bioavailable flavonol glycoside | 31870463 | *Br J Nutr* (2020) | Crossover RCT (n=25, CVD risk): FMD +1.80% (95% CI 0.23–3.37%, p=0.025) vs placebo at 1.5 h. |
| Monoglucosyl Hesperidin | Soluble flavanone glycoside | 42270667 | *Sci Rep* (2026) | DB-PC crossover RCT (n=30, 300 mg/d): null overall; sedentary subgroup thoracic duct diameter max variation increased (p<0.01). |
| *Ecklonia cava* Polyphenol Extract | Marine phlorotannins | 36789057 | *Food Sci Nutr* (2023) | DB RCT (n=20, prediabetes, 600 mg acute): lower PPBG at 90 min (p=0.032) & 120 min (p=0.024); 30/60 min NS. |
| Oligonol (Oligomerized Lychee Polyphenol) | Low-MW flavanol oligomers | 40887285 | *J Nutr Sci Vitaminol* (2025) | 12-wk DB-PC RCT (n=63 analyzed, 200 mg/d): reduced CT-measured visceral fat area vs placebo. |
| French Oak Wood Extract (Robuvit) | Ellagitannins (*Quercus robur*) | 32230721 | *Nutrients* (2020) | 4-wk DB-PC pilot RCT (300 mg/d): better SF-36 recovery, lower oxidative stress & MMP-9 vs placebo. |
| Licorice Flavonoid Oil (Glabridin-Rich) | Flavonoid / isoflavan fraction | 32162239 | *Aging Clin Exp Res* (2021) | 16-wk DB-PC RCT (n=73 older women, 300 mg/d): longer one-leg stand (p=0.03), lower BMI & body fat %; walk speed NS. |
| 8-Prenylnaringenin Hop Extract | Prenylflavanone | 37375599 | *Nutrients* (2023) | 48-wk DB-PC RCT (n=100 osteopenia, +CaD): OR 2.41 for >=1% BMD gain (p<0.05); total BMD +1.0% vs placebo (p=0.08). |
| *Pueraria thomsonii* Flower Extract | Kudzu flower isoflavones | 22878195 | *Biosci Biotechnol Biochem* (2012) | 12-wk RCT (n=81 obese adults, 200/300 mg/d): lower BMI via reduced visceral fat area; subcutaneous fat unchanged. |
| Jaboticaba Peel and Seed Powder | Ellagitannin/anthocyanin berry | 41794475 | *Food Res Int* (2026) | 3-wk crossover RCT (n=59 adults): higher total urolithin excretion in normoweight (not overweight/obese); metabotype unchanged. |
| Butterfly Pea Flower Extract (*Clitoria ternatea*) | Anthocyanin flower extract | 29310631 | *BMC Complement Altern Med* (2018) | Crossover RCT (n=15 men, 1–2 g): blunted 30-min sucrose glucose/insulin spikes & raised antioxidant capacity (FRAP/ORAC/TEAC). |
| Queen Garnet Plum Anthocyanins | High-anthocyanin plum | 33071012 | *Clin Nutr* (2021) | DB crossover RCT (n=16 older adults, HFHE meal): 2-h FMD +1.14% (p=0.019), PORH +0.10 PU/mmHg (p=0.049), lower 4-h CRP. |

### Evidence Caveats & Prioritization
Several included trials are acute, pilot, or modest in sample size (`31234376` n=12, `29310631` n=15, `33071012` n=16, `36789057` n=20), and null/subgroup boundaries are preserved explicitly (e.g., `42270667` lymphatic signal restricted to the non-exercising subgroup; `37375599` between-group total BMD p=0.08; `41794475` urolithin rise limited to normoweight participants). Multi-botanical blends encountered during screening (e.g., AKB berry blend PMID 41901190) were excluded to keep each candidate scoped to a single ingredient or standardized form.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Gnetin C (Melinjo Seed Stilbene)",
      "pmid": "31234376",
      "rationale": "In a 14-day double-blind, placebo-controlled RCT in 12 healthy adults (Nutrients, 2019), pure Gnetin C from Gnetum gnemon seeds significantly increased circulating NKG2D+/NKp46+ NK cells and cytotoxicity against K562 target cells while"
    },
    {
      "name": "Enzymatically Modified Isoquercitrin (EMIQ)",
      "pmid": "31870463",
      "rationale": "A randomized controlled crossover trial in 25 adults with at least one CVD risk factor (Br J Nutr, 2020) found acute ingestion of EMIQ (2 mg aglycone eq/kg BW, reported with 17-fold higher bioavailability than quercetin aglycone) improved"
    },
    {
      "name": "Monoglucosyl Hesperidin",
      "pmid": "42270667",
      "rationale": "In a double-blind, placebo-controlled crossover RCT in 30 healthy adults (Sci Rep, 2026), 300 mg/day monoglucosyl hesperidin showed no effect in the full cohort, but in the non-exercising subgroup significantly increased maximum variation"
    },
    {
      "name": "Ecklonia cava Polyphenol Extract",
      "pmid": "36789057",
      "rationale": "In a double-blind RCT in 20 prediabetic patients (Food Sci Nutr, 2023), a single 600 mg dose of polyphenolic-rich Ecklonia cava seaweed extract lowered postprandial blood glucose versus placebo at 90 min (p=0.032) and 120 min (p=0.024)"
    },
    {
      "name": "Oligonol (Oligomerized Lychee Polyphenol)",
      "pmid": "40887285",
      "rationale": "In a 12-week double-blind, placebo-controlled parallel RCT in overweight Japanese adults (n=63 analyzed, BMI 25 to <30 kg/m²; J Nutr Sci Vitaminol, 2025), 200 mg/day Oligonol (40 mg flavanol monomers/dimers) significantly reduced"
    },
    {
      "name": "French Oak Wood Extract (Robuvit)",
      "pmid": "32230721",
      "rationale": "A double-blind, placebo-controlled pilot RCT in women recovering from hysterectomy (Nutrients, 2020) showed 300 mg/day Robuvit (Quercus robur extract standardized to ≥40% ellagitannins) for 4 weeks significantly improved SF-36 general and"
    },
    {
      "name": "Licorice Flavonoid Oil (Glabridin-Rich)",
      "pmid": "32162239",
      "rationale": "In a 16-week double-blind, placebo-controlled RCT in 73 Japanese women aged 59–85 years performing exercise (Aging Clin Exp Res, 2021), 300 mg/day licorice flavonoid oil prolonged one-leg standing time (73.9 to 93.5 s vs 82.8 to 87.1 s,"
    },
    {
      "name": "8-Prenylnaringenin Hop Extract",
      "pmid": "37375599",
      "rationale": "In a 48-week double-blind, placebo-controlled RCT in 100 postmenopausal osteopenic women receiving calcium and vitamin D3 (Nutrients, 2023), a hop extract standardized in 8-prenylnaringenin raised odds of ≥1% total-body BMD gain (OR 2.41,"
    },
    {
      "name": "Pueraria thomsonii Flower Extract",
      "pmid": "22878195",
      "rationale": "In a 12-week RCT in 81 obese adults (BMI ≥25 kg/m²; Biosci Biotechnol Biochem, 2012), daily consumption of 200 mg or 300 mg Pueraria thomsonii (kudzu) flower extract versus placebo reduced BMI via a decrease in visceral fat area without"
    },
    {
      "name": "Jaboticaba Peel and Seed Powder",
      "pmid": "41794475",
      "rationale": "In a 3-week randomized crossover trial in 59 Brazilian adults (Food Res Int, 2026), jaboticaba peel and seed powder significantly increased total urinary urolithin excretion versus placebo in normoweight participants (though not in"
    },
    {
      "name": "Butterfly Pea Flower Extract (Clitoria ternatea)",
      "pmid": "29310631",
      "rationale": "In a randomized crossover trial in 15 healthy men (BMC Complement Altern Med, 2018), 1 g and 2 g of anthocyanin-containing Clitoria ternatea flower extract suppressed 30-min postprandial glucose and insulin after a 50 g sucrose load"
    },
    {
      "name": "Queen Garnet Plum Anthocyanins",
      "pmid": "33071012",
      "rationale": "In a double-blind randomized crossover trial in 16 overweight older adults (mean age 65.9 y; Clin Nutr, 2021), 250 mL anthocyanin-rich Queen Garnet plum juice consumed with a high-fat high-energy meal improved 2-h FMD (+1.14%, p=0.019) and"
    }
  ]
}
```