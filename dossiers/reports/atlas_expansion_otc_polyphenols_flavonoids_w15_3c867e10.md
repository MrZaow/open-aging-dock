<!-- task_key=atlas_expansion:otc:polyphenols_flavonoids:w15 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 15 Expansion Overview (`polyphenols_flavonoids`, OTC)

This discovery batch identifies **12 novel OTC polyphenol candidates** covering every structural subclass in the theme—plant stilbenes, prenylated chalcones, dihydrochalcones, anthocyanidins, flavones, flavanones, bioavailable flavonols, and condensed tannins—while avoiding duplicates of the 685 existing atlas entries (including the wave-15 `existing_sample`) and common staples (e.g., resveratrol, quercetin, curcumin, EGCG, hesperidin). All 12 PMIDs were live-verified via NCBI PubMed `esearch.fcgi`, `efetch.fcgi`, and `esummary.fcgi` on 2027-01-02 (12/12 resolved, 0 missing).

### Coverage by Polyphenol Subclass

- **Plant stilbenes (3):** Melinjo seed resveratrol dimers rich in gnetin C (`32152335`), passion fruit seed piceatannol (`29057795`), and rhapontic rhubarb special extract ERr 731 (`16894335`). Each represents a chemically distinct non-monomeric or glycosylated/hydroxylated stilbene with human DB-PCT evidence spanning adiponectin multimerization, metabolic health in overweight men, and perimenopausal vasomotor symptoms.
- **Chalcones & dihydrochalcones (2):** *Boesenbergia pandurata* extract standardized to 8% panduratin A (`28421656`, distinct from Ashitaba and hop chalcones) and phlorizin-rich apple polyphenol extract (`32739411`) targeting early-phase postprandial glycemia.
- **Anthocyanidin- and polyphenol-rich fruits (3):** Cyanidin-3-O-glucoside-rich haskap berry extract (`30535796`, acute cognition and DBP in older adults aged 62–81), *Cornus mas* fruit extract (`31418933`, cardiometabolic and lipid endpoints in postmenopausal women), and sumac (*Rhus coriaria*, `41372916`, 2025 meta-analysis of 17 RCTs, n=1,170).
- **Flavones (1):** *Chrysanthemum morifolium* extract enriched to >30% cynaroside (luteolin-7-O-glucoside, `36677639`), evaluated in an acute high-fat meal RCT for postprandial glucose, lipemia, and oxidative status.
- **Bioavailable flavonol & flavanone forms (2):** Water-soluble enzymatically modified isoquercitrin (EMIQ, `31500646`) and water-soluble monoglucosyl hesperidin (`42270667`), extending the atlas precedent for distinct bioavailable polyphenol derivatives.
- **Proanthocyanidins / condensed tannins (1):** *Acacia mearnsii* bark proanthocyanidins (`30526388`), shown to reduce facial TEWL and skin discomfort over 8 weeks.

### Key Limitations & Evidence Notes

- **Subgroup/population specificity:** Piceatannol metabolic benefits (`29057795`) were limited to overweight men; monoglucosyl hesperidin (`42270667`) showed no effect in the full cohort, with thoracic duct diameter increases restricted to non-exercisers; *Cornus mas* (`31418933`) showed benefits in postmenopausal women, whereas a separate NAFLD trial (`35063242`, not selected) was null.
- **Short durations & geographic concentration:** Several trials are acute (`32739411`, `30535796`, `36677639`) or 14-day to 12-week pilot/small RCTs; the sumac meta-analysis (`41372916`) draws predominantly from Iranian cohorts with GRADE certainty ranging from very low to high and substantial heterogeneity across outcomes.
- **Indexing note:** PMID `30535796` is indexed as `Journal Article` without the `Randomized Controlled Trial` MeSH tag, though its abstract describes a double-blind, counterbalanced crossover study in 20 older adults.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Melinjo Seed Resveratrol Dimers (Gnetin C)",
      "pmid": "32152335",
      "rationale": "In a 14-day double-blind, placebo-controlled trial in 42 healthy young volunteers (Sci Rep 2020), 300 mg/day of melinjo seed extract rich in trans-resveratrol dimers including gnetin C increased the HMW/total adiponectin ratio, with"
    },
    {
      "name": "Piceatannol (Passion Fruit Seed Extract)",
      "pmid": "29057795",
      "rationale": "In an 8-week randomized, placebo-controlled trial of 39 adults (Nutrients 2017), 20 mg/day piceatannol—a hydroxylated plant stilbene—reduced serum insulin, HOMA-IR, blood pressure, and heart rate in overweight men, with no benefit observed"
    },
    {
      "name": "Rhapontic Rhubarb Extract (ERr 731)",
      "pmid": "16894335",
      "rationale": "In a 12-week multicenter Phase III double-blind, placebo-controlled trial in 109 perimenopausal women (Menopause 2006), ERr 731 stilbene glycoside extract significantly reduced MRS II scores (P < 0.0001) and hot flushes by week 4 (P <"
    },
    {
      "name": "Panduratin A (Fingerroot Extract)",
      "pmid": "28421656",
      "rationale": "In a 12-week double-blind, placebo-controlled trial in 92 subjects (J Cosmet Dermatol 2017), Boesenbergia pandurata ethanol extract standardized to 8% panduratin A (a prenylated chalcone) significantly increased skin hydration and gloss"
    },
    {
      "name": "Phlorizin-Rich Apple Polyphenol Extract",
      "pmid": "32739411",
      "rationale": "In an acute double-blind crossover RCT in healthy adults (J Nutr Biochem 2020), 0.9–1.8 g of phlorizin-rich apple dihydrochalcone extract before a 75 g starch/sucrose meal dose-dependently reduced early-phase 0–30 min plasma glucose iAUC"
    },
    {
      "name": "Haskap Berry Anthocyanins (Lonicera caerulea)",
      "pmid": "30535796",
      "rationale": "In a double-blind, counterbalanced crossover study of 20 older adults aged 62–81 (Eur J Nutr 2019), acute cyanidin-3-O-glucoside-rich haskap extract (200 and 400 mg anthocyanins) improved episodic memory word recall, while 400 mg also"
    },
    {
      "name": "Cornelian Cherry Extract (Cornus mas)",
      "pmid": "31418933",
      "rationale": "In an 8-week double-blind RCT of 84 postmenopausal women aged 45–60 (Phytother Res 2019), 900 mg/day Cornus mas extract significantly reduced weight, BMI, waist circumference, LDL/HDL and TC/HDL ratios, and fibrinogen while raising HDL and"
    },
    {
      "name": "Acacia mearnsii Bark Proanthocyanidin",
      "pmid": "30526388",
      "rationale": "In an 8-week double-blind, placebo-controlled trial of 66 healthy adults (Biosci Biotechnol Biochem 2019), Acacia mearnsii bark proanthocyanidin tablets reduced skin discomfort and desire to scratch at week 4 and lowered facial"
    },
    {
      "name": "Enzymatically Modified Isoquercitrin (EMIQ)",
      "pmid": "31500646",
      "rationale": "In a 4-month double-blind, placebo-controlled trial in 40 male American football athletes (J Int Soc Sports Nutr 2019), adding water-soluble EMIQ to whey protein significantly increased lower-limb fat-free mass (p = 0.031) and muscle mass"
    },
    {
      "name": "Monoglucosyl Hesperidin",
      "pmid": "42270667",
      "rationale": "In a double-blind, placebo-controlled crossover trial in 30 healthy adults (Sci Rep 2026), 300 mg/day water-soluble monoglucosyl hesperidin showed no full-cohort effect on thoracic duct diameter, but significantly increased maximum"
    },
    {
      "name": "Chrysanthemum morifolium Flower Extract",
      "pmid": "36677639",
      "rationale": "In a randomized acute high-fat meal trial in 37 healthy adults (Molecules 2023), flavonoid-enriched Chrysanthemum morifolium extract (>30% cynaroside flavone) lowered 1-hour postprandial glucose and improved serum T-AOC, SOD, GSH, and MDA"
    },
    {
      "name": "Sumac Extract (Rhus coriaria)",
      "pmid": "41372916",
      "rationale": "In a 2025 meta-analysis of 17 RCTs totaling 1,170 adults (BMC Complement Med Ther 2025), sumac supplementation significantly improved LDL-C (-9.62 mg/dL), total cholesterol (-9.47 mg/dL), triglycerides (-8.96 mg/dL), HDL-C (+2.95 mg/dL),"
    }
  ]
}
```