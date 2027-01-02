<!-- task_key=atlas_expansion:otc:polyphenols_flavonoids:w10 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 10 Discovery Summary — Dietary Polyphenols, Flavonoids, Anthocyanidins & Stilbenes

This expansion wave targets 12 structurally distinct, non-overlapping OTC dietary polyphenols and bioavailable polyphenol forms with live PubMed-verified human RCTs (all 12 PMIDs confirmed via NCBI E-utilities `esummary.fcgi` and `efetch.fcgi` abstract retrieval). None overlap with the 40-item `existing_sample` (e.g., excluding `Annurca Apple`, `Ashitaba`, `Cornelian Cherry`, `Ecklonia cava`, `Gnetin C`, `Jaboticaba`, `Lemon Balm Phytosome`, `Lemon Verbena`, `Mango Leaf / Zynamite`, `Micronized 2S-Hesperidin`, `Siberian Rhubarb`, and `Xanthohumol`) or core staples (e.g., resveratrol, quercetin, fisetin, curcumin, EGCG, pterostilbene, luteolin, rutin, hesperidin, grape seed, Pycnogenol, pomegranate/urolithin A, olive polyphenols, milk thistle).

#### Structural Subclass Coverage & Key Human RCT Evidence
- **Plant Stilbene**: **Piceatannol** (PMID `29057795`, *Nutrients* 2017; n=39, 20 mg/d × 8 wk) is a hydroxylated resveratrol analog from *Passiflora edulis* seeds that improved insulin sensitivity, serum insulin, blood pressure, and heart rate specifically in overweight men (no significant benefit in non-overweight men or women).
- **Citrus Flavanone & Polymethoxyflavone**: **Eriocitrin (Eriomin)** (PMID `35796695`, *J Med Food* 2022; n=30 crossover, 200 mg/d × 12 wk) lowered glycemia (-5%), HOMA-IR (-11%), glucagon (-13%), IL-6 (-14%), and TNF-α (-20%) while increasing GLP-1 (+17%). **Tangeretin** (PMID `42841334`, *J Int Soc Sports Nutr* 2026; n=30 athletes, 400 mg/d × 30 d) reduced body-fat percentage and regional fat mass, cut triglycerides (-25.00%, P=0.048), raised HDL-C (+8.86%, P=0.002), and improved lower-limb peak torque and VO2max.
- **Prenylated Isoflavan**: **Glabridin** as licorice flavonoid oil (PMID `27643690`, *J Sci Food Agric* 2017; n=50 aged 54–90 yr, 300 mg/d × 16 wk) increased trunk muscle mass (+0.38 kg, P=0.02; vs placebo P<0.01) and suppressed total and trunk body-fat percentages vs placebo.
- **Low-MW Flavan-3-ol Oligomers (Enhanced-Bioavailability Form)**: **Oligonol** (PMID `40887285`, *J Nutr Sci Vitaminol* 2025; n=66, 200 mg/d × 12 wk) significantly reduced CT-measured visceral fat area vs placebo without clinically relevant adverse events, complementing an older-adult muscle-function RCT (PMID `35985196`, *Arch Gerontol Geriatr* 2022; n=103).
- **Ellagitannin / Roburins**: **French Oak Wood Extract (Robuvit)** (PMID `32230721`, *Nutrients* 2020; 300 mg/d × 4 wk pilot RCT) improved SF-36 general/mental recovery scores and reduced oxidative stress and MMP-9 activity vs placebo post-hysterectomy.
- **Anthocyanidin-Rich Standardized Extracts**: **Maqui Berry Extract** (PMID `37026311`, *Indian J Ophthalmol* 2023; n=20, 2 mo; Delphinol OGTT dose-response trial also published under PMID `28025651`), **Black Soybean Seed Coat Extract** (PMID `27809637`, *J Med Food* 2016; n=63, 2.5 g/d × 8 wk), **Moro Blood Orange Extract** (PMID `35276783`, *Nutrients* 2022; 6-mo RCT), and **Black Raspberry Extract** (PMID `26891216`, *J Med Food* 2016; n=51, 750 mg/d × 12 wk) collectively cover ocular inflammation, atherogenic lipid ratios, visceral fat, arterial stiffness, circulating CD34/CD133(+) EPCs, adiponectin, IL-6, and TNF-α.
- **Benzotropolone Dimers & Phenolic Acid**: **Theaflavins** (PMID `27756182`, *Biosci Biotechnol Biochem* 2017; n=30, 50–100 mg/d × 10 wk) improved body-fat, subcutaneous fat, and skeletal muscle percentages vs placebo, while **Spearmint Polyphenol Extract** (PMID `30802720`, *Nutr Res* 2019; n=142, 900 mg/d × 90 d) improved sustained and complex attention vs placebo.

#### Verification & Limitations
Several trials are small pilot cohorts (n=20–51) or demographically narrow (e.g., overweight men, female combat-sports athletes, post-hysterectomy patients, older rehab patients), so independent multi-center replications are warranted during monograph evidence grading.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Piceatannol (Passion Fruit Seed Extract)",
      "pmid": "29057795",
      "rationale": "Plant stilbene (hydroxylated resveratrol analog) tested in a randomized, placebo-controlled trial (n=39; 20 mg/day for 8 weeks); reduced serum insulin, HOMA-IR, blood pressure, and heart rate specifically in overweight men, with no"
    },
    {
      "name": "Eriocitrin (Lemon Flavanone, Eriomin)",
      "pmid": "35796695",
      "rationale": "Standardized citrus flavanone evaluated in a double-blind, randomized, placebo-controlled crossover trial in hyperglycemic adults (n=30; 200 mg/day for 12 weeks); lowered blood glucose (-5%), HOMA-IR (-11%), glucagon (-13%), IL-6 (-14%),"
    },
    {
      "name": "Tangeretin (Citrus Polymethoxyflavone)",
      "pmid": "42841334",
      "rationale": "Citrus polymethoxyflavone tested in a paired, randomized, double-blind trial in female combat-sports athletes (n=30; 400 mg/day for 30 days); lowered body-fat percentage (23.92% to 22.92%) and regional fat mass, reduced triglycerides"
    },
    {
      "name": "Glabridin (Licorice Flavonoid Oil)",
      "pmid": "27643690",
      "rationale": "Prenylated isoflavan polyphenol preparation evaluated in a randomized, double-blind, placebo-controlled trial in adults aged 54-90 years (n=50; 300 mg/day LFO for 16 weeks); increased trunk muscle mass (+0.38 kg, P=0.02"
    },
    {
      "name": "Oligonol (Oligomerized Lychee Polyphenols)",
      "pmid": "40887285",
      "rationale": "Low-molecular-weight bioavailable flavan-3-ol monomer/dimer extract evaluated in a randomized, double-blind, placebo-controlled trial in overweight adults (n=66 randomized, 63 analyzed; 200 mg/day for 12 weeks)"
    },
    {
      "name": "French Oak Wood Extract (Robuvit)",
      "pmid": "32230721",
      "rationale": "Standardized Quercus robur extract (>=40% ellagitannin polyphenols) evaluated in a randomized, double-blind, placebo-controlled pilot trial in post-hysterectomy women (300 mg/day for 4 weeks)"
    },
    {
      "name": "Maqui Berry Extract (Aristotelia chilensis)",
      "pmid": "37026311",
      "rationale": "Delphinidin-rich anthocyanidin berry extract tested in a randomized, placebo-controlled trial in dry eye disease patients (n=20; 2 months); significantly improved OSDI symptom scores and Schirmer test 1 (P<0.05) and reduced tear IL-1beta,"
    },
    {
      "name": "Black Soybean Seed Coat Extract",
      "pmid": "27809637",
      "rationale": "Anthocyanin-rich Glycine max testa extract studied in an 8-week randomized, double-blind, placebo-controlled trial in overweight/obese adults (n=63; 2.5 g/day); significantly reduced waist and hip circumferences, triglycerides, LDL-C,"
    },
    {
      "name": "Moro Blood Orange Extract (Citrus sinensis)",
      "pmid": "35276783",
      "rationale": "Cyanidin-3-glucoside-rich Sicilian blood orange extract evaluated in a 6-month randomized, double-blind, placebo-controlled trial in overweight adults aged 20-65 years; significantly lowered body mass (4.2% vs 2.2%, P=0.015), waist (3.9 vs"
    },
    {
      "name": "Black Raspberry Extract (Rubus occidentalis)",
      "pmid": "26891216",
      "rationale": "Anthocyanin- and ellagitannin-rich berry extract tested in a 12-week randomized, placebo-controlled trial in metabolic syndrome patients (n=51; 750 mg/day); significantly lowered radial augmentation index (-5% vs +3%), increased"
    },
    {
      "name": "Theaflavins (Black Tea Polyphenols)",
      "pmid": "27756182",
      "rationale": "Oxidized black tea benzotropolone catechin dimers evaluated in a 10-week randomized, double-blind, placebo-controlled pilot trial in healthy adults (n=30; 50 or 100 mg/day vs catechin or placebo)"
    },
    {
      "name": "Spearmint Polyphenol Extract (Rosmarinic Acid)",
      "pmid": "30802720",
      "rationale": "Proprietary rosmarinic-acid-rich Mentha spicata extract tested in a 90-day randomized, double-blind, placebo-controlled parallel trial in healthy active adults (n=142; 900 mg/day)"
    }
  ]
}
```