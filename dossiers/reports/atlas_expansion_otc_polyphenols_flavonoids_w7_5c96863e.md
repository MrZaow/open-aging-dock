<!-- task_key=atlas_expansion:otc:polyphenols_flavonoids:w7 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 7 Discovery Overview (`otc` / `polyphenols_flavonoids`)

With 450 existing atlas entries, Wave 7 focuses on underrepresented polyphenol subclasses, distinct botanical species, and enhanced-bioavailability formulations not present in `existing_sample` (which already covers Longvida, Theracurmin, BCM-95, CurQfen, Wild Blueberry, Black Raspberry, Dried Plum, Rooibos, Yerba Mate, Flaxseed Lignan SDG, Mulberry Leaf, Propolis, Cistus incanus, Ascophyllum nodosum phlorotannin, and Whole Coffee Fruit) or core staples (Resveratrol, Quercetin, Curcumin, EGCG).

All 12 candidate PMIDs were queried and verified live via NCBI PubMed `esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` abstracts.

### Subclass Coverage & Key Clinical Nuances

- **Plant Stilbenes (Resveratrol Analogs & Dimers)**
  - **Gnetin-C** (`PMID 31234376`, *Nutrients* 2019, UMIN000030364, n=12, 14 days): small safety/immunomodulation pilot of pure Gnetin-C showing increased NK-cell activating receptors (NKG2D/NKp46), cytotoxicity, and lower uric acid and LDL-C, alongside reductions in HDL-C and adiponectin. Complemented by the larger melinjo seed extract RCT (`PMID 32152335`, *Sci Rep* 2020, n=42) reporting higher HMW/total adiponectin ratio at 300 mg/day.
  - **Piceatannol** (`PMID 29057795`, *Nutrients* 2017, n=39, 20 mg/day × 8 wk): metabolic benefits (lower serum insulin, HOMA-IR, BP, HR) were restricted to overweight men; women and non-overweight men showed no benefit. A separate passion fruit seed extract RCT (`PMID 29491276`, *J Nutr Sci Vitaminol* 2018, n=32) noted improved facial skin hydration at 5 mg/day piceatannol.
- **Bioavailable Modified & Oligomeric Flavonoids**
  - **Oligonol** (`PMID 40887285`, *J Nutr Sci Vitaminol* 2025, n=66 randomized / 63 analyzed): CT-measured abdominal visceral fat reduction at 200 mg/day × 12 wk. Important evidence balance: a 24-week NAFLD trial (`PMID 36074799`, *J Integr Complement Med* 2022, n=40) did not beat placebo on MRI-PDFF.
  - **Enzymatically Modified Isoquercitrin (EMIQ)** (`PMID 31500646`, *J Int Soc Sports Nutr* 2019, n=40 male athletes randomized / 39 analyzed): water-soluble glycosylated quercetin added to whey protein outperformed whey alone for lower-limb muscle/FFM gain and BAP/d-ROMs over 4 months.
  - **Monoglucosyl Hesperidin** (`PMID 42270667`, *Sci Rep* 2026, n=30 crossover): 300 mg/day had no overall cohort effect on thoracic duct diameter, with significant dilation observed only in the non-exercising subgroup.
- **Flavanones, Flavanonols & Polymethoxyflavones**
  - **Eriocitrin (Eriomin)** (`PMID 31183921`, *Phytother Res* 2019, n=103): flat dose response across 200–800 mg/day × 12 wk with prediabetes reversal in 24%, corroborated by a 30-subject crossover RCT (`PMID 35796695`, *J Med Food* 2022) showing +17% GLP-1 and -11% HOMA-IR at 200 mg/day.
  - **Kaempferia parviflora Polymethoxyflavones** (`PMID 33475663`, *Food Funct* 2021, n=80): 12 mg/day purified PMFs reduced CT-measured visceral fat area vs placebo at weeks 8 and 12.
  - **Dihydromyricetin** (`PMID 26032587`, *Pharmacol Res* 2015, n=60 NAFLD): two 150 mg capsules twice daily × 3 months improved liver enzymes, lipids, HOMA-IR, TNF-α, and adiponectin.
- **Isoflavan, Anthocyanins & Oat Diphenolic Acids**
  - **Licorice Flavonoid Oil (Glavonoid)** (`PMID 27643690`, *J Sci Food Agric* 2017, n=50, ages 54–90): 300 mg/day × 16 wk improved trunk muscle mass and suppressed trunk/total fat %; supported by a balance trial in 73 older women (`PMID 32162239`, *Aging Clin Exp Res* 2021).
  - **Maqui Berry Delphinidin Extract (Delphinol)** (`PMID 24861886`, *Panminerva Med* 2014, n=10 crossover): lowered postprandial glycemia and insulin vs placebo; a 4-week trial (`PMID 26400431`, *J Am Coll Nutr* 2015, n=42) reported lower Ox-LDL and F2-isoprostanes versus baseline.
  - **Moro Blood Orange Extract (Morosil)** (`PMID 35276783`, *Nutrients* 2022, 6 months): improved weight loss, waist/hip circumference, and visceral/subcutaneous fat vs placebo.
  - **Avenanthramides** (`PMID 32711519`, *J Int Soc Sports Nutr* 2020, n=24, NCT02584946): attenuated exercise-induced G-CSF, sVCAM-1, and MCP-1 and raised IL-1Ra vs control, though CK and soreness fell in both groups.

### Verified Reserve Options
Additional PubMed-verified RCT candidates excluded to cap the wave at 12: Sesamin (`PMID 31309643`), Mangiferin/Zynamite (`PMID 32473365`), Lemon Verbena phenylpropanoids (`PMID 35011093`), and Tangeretin (`PMID 42841334`).

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Gnetin-C (Melinjo Seed Resveratrol Dimer)",
      "pmid": "31234376",
      "rationale": "In a 14-day double-blind placebo-controlled pilot RCT in healthy adults (n=12; UMIN000030364), pure Gnetin-C caused no reported side effects, increased NKG2D/NKp46-expressing NK cells and cytotoxicity, and lowered uric acid and LDL-C,"
    },
    {
      "name": "Piceatannol (Passion Fruit Seed Stilbene)",
      "pmid": "29057795",
      "rationale": "In an 8-week randomized placebo-controlled trial (n=39), 20 mg/day piceatannol from Passiflora edulis seeds significantly reduced serum insulin, HOMA-IR, blood pressure, and heart rate in overweight men, with no benefit observed in"
    },
    {
      "name": "Oligonol (Oligomerized Lychee-Green Tea Flavanols)",
      "pmid": "40887285",
      "rationale": "In a 12-week double-blind placebo-controlled RCT in overweight Japanese adults (n=66 randomized, 63 analyzed), 200 mg/day Oligonol (40 mg flavanol monomers/dimers) significantly reduced CT-measured abdominal visceral fat area versus"
    },
    {
      "name": "Enzymatically Modified Isoquercitrin (EMIQ)",
      "pmid": "31500646",
      "rationale": "In a 4-month double-blind placebo-controlled RCT in male athletes (n=40 randomized, 39 analyzed), adding water-soluble EMIQ to whey protein significantly increased lower-limb fat-free mass, muscle mass, and the BAP/d-ROMs antioxidant index"
    },
    {
      "name": "Monoglucosyl Hesperidin (Alpha-Glucosyl Hesperidin)",
      "pmid": "42270667",
      "rationale": "In a double-blind placebo-controlled crossover RCT in healthy adults (n=30), 300 mg/day monoglucosyl hesperidin showed no full-cohort effect on thoracic duct diameter, but significantly increased central lymphatic diameter in the"
    },
    {
      "name": "Eriocitrin (Eriomin Lemon Flavanone Complex)",
      "pmid": "31183921",
      "rationale": "In a 12-week double-blind RCT in prediabetic adults (n=103), Eriomin at 200, 400, or 800 mg/day similarly reduced blood glucose (-5%), insulin resistance (-7%), and hsCRP (-12%), raised GLP-1 (+15%) and adiponectin (+19%), and reversed"
    },
    {
      "name": "Kaempferia parviflora Polymethoxyflavones",
      "pmid": "33475663",
      "rationale": "In a 12-week double-blind placebo-controlled RCT in overweight Japanese adults (n=80), 12 mg/day purified Kaempferia parviflora polymethoxyflavones significantly reduced CT-measured visceral fat area versus placebo at weeks 8 and 12"
    },
    {
      "name": "Licorice Flavonoid Oil (Glavonoid)",
      "pmid": "27643690",
      "rationale": "In a 16-week double-blind placebo-controlled RCT in older adults undergoing knee-osteoarthritis rehabilitation (n=50, ages 54–90), 300 mg/day licorice flavonoid oil significantly increased trunk muscle mass (+0.38 kg"
    },
    {
      "name": "Maqui Berry Delphinidin Extract (Delphinol)",
      "pmid": "24861886",
      "rationale": "In a double-blind placebo-controlled crossover RCT in volunteers with moderate glucose intolerance (n=10), Delphinol (standardized to >=25% delphinidins and >=35% anthocyanins) significantly reduced postprandial blood glucose and insulin"
    },
    {
      "name": "Moro Blood Orange Extract (Morosil)",
      "pmid": "35276783",
      "rationale": "In a 6-month double-blind placebo-controlled RCT in overweight adults (ages 20–65), standardized Moro blood orange extract outperformed placebo for body mass reduction (4.2% vs 2.2%, p=0.015), waist circumference (3.9 vs 1.7 cm, p=0.017),"
    },
    {
      "name": "Dihydromyricetin (Ampelopsin, Vine Tea)",
      "pmid": "26032587",
      "rationale": "In a 3-month double-blind placebo-controlled RCT in NAFLD adults (n=60), dihydromyricetin (two 150 mg capsules twice daily) significantly reduced ALT, AST, GGT, glucose, LDL-C, apoB, HOMA-IR, TNF-alpha, cytokeratin-18 fragment, and FGF-21"
    },
    {
      "name": "Avenanthramides (Oat Polyphenols)",
      "pmid": "32711519",
      "rationale": "In an 8-week double-blind RCT (n=24; NCT02584946), oat avenanthramide cookies attenuated downhill-running-induced G-CSF, sVCAM-1, and MCP-1 responses and elevated anti-inflammatory IL-1Ra versus control, while CK and muscle pain declined"
    }
  ]
}
```