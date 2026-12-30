<!-- task_key=atlas_expansion:otc:polyphenols_flavonoids:w2 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 2 Expansion Rationale (`polyphenols_flavonoids` / OTC)

This wave expands the OpenAgingLab OTC polyphenol catalog beyond core staples (resveratrol, quercetin, curcumin, EGCG, catechins) and wave-1/existing entries (such as baicalein, bergamot phytosome, dihydromyricetin, diosmin, eriocitrin, monoglucosyl hesperidin, naringin, and S-equol). All 12 candidates represent distinct botanical scaffolds or standardized bioavailable polyphenol forms with live-verified human PubMed randomized controlled trials (RCTs) or meta-analyses retrieved via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`).

### Subclass Coverage & Supporting Evidence

- **Plant stilbenes (2 candidates):** **Gnetin C** (`31234376`, *Nutrients* 2019, n=12, 14-day RCT) is a naturally occurring *Gnetum gnemon* resveratrol dimer that increased circulating NKG2D+/NKp46+ NK cells and cytotoxicity, with mixed lipid/adiponectin shifts in that small trial; companion melinjo seed extract data (`32152335`, *Sci Rep* 2020, n=42) showed increased HMW/total adiponectin ratio at 300 mg/day. **Piceatannol** (`29057795`, *Nutrients* 2017, n=39) is a hydroxylated resveratrol analog showing insulin-sensitivity, BP, and HR benefits specifically in overweight men (null in women and non-overweight men); a 2024 trial (`38792610`) also reported higher whole-blood SIRT1 mRNA after 100 mg/day for 2 weeks.
- **Prenylflavonoid & isoflavan (2 candidates):** **Xanthohumol** (`41834265`, *Mol Nutr Food Res* 2026, Phase 2 RCT, n=20 Crohn's patients) demonstrated safety/tolerability at 24 mg/day for 8 weeks alongside exploratory BMI and GGT improvements; earlier human crossover data (`35857130`, *Eur J Nutr* 2022) showed attenuated LTA-induced PBMC cytokine release. **Glabridin / Licorice Flavonoid Oil** (`32162239`, *Aging Clin Exp Res* 2021, n=73 older women) improved one-leg balance and body composition at 300 mg/day for 16 weeks, supported by earlier LFO RCTs on DXA/CT body and visceral fat (`24345587`, n=84), trunk muscle mass in older adults (`27643690`, n=50), and glabridin PK (`17634165`).
- **Polymethoxyflavones (2 candidates):** **Tangeretin** (`42841334`, *J Int Soc Sports Nutr* 2026, n=30 female combat athletes) lowered body fat and triglycerides while raising HDL-C, lower-limb torque, and VO2max at 400 mg/day for 30 days. **Kaempferia parviflora** (`33272042`, *J Diet Suppl* 2022, n=194 student-athletes) improved strength, VO2max, sprint time, and HRV indices at 360 mg/day for 12 weeks, complementing safety (`31517555`) and soccer fitness (`25957542`) RCTs.
- **Anthocyanidins (2 candidates):** **Maqui berry extract / Delphinol** (`24861886`, *Panminerva Med* 2014, ≥25% delphinidins) lowered postprandial glucose and insulin versus placebo via intestinal SGLT inhibition; additional RCTs reported baseline-relative reductions in Ox-LDL and F2-isoprostanes (`26400431`, n=42) and dry-eye/tear-cytokine improvements with maqui berry extract (`37026311`, n=20). **Moro blood orange extract** (`40956687`, *Nutr Health* 2026 meta-analysis, 3 RCTs, n=252) reduced body weight (-2.08 kg) and fat mass (-1.53 kg) with I²=0%, though waist-circumference estimates were highly heterogeneous (I²=99%).
- **Oligomerized flavanols, theaflavins, ellagitannins & lignans (4 candidates):** **Oligonol** (`40887285`, *J Nutr Sci Vitaminol* 2025, n=63 analyzed) reduced CT visceral fat area at 200 mg/day for 12 weeks, though a 24-week NAFLD trial (`36074799`, n=40) was null versus placebo on MRI-PDFF. **Theaflavins** (`25514559`, *Nutrients* 2014, n=24) acutely raised EndoPAT RHI at 300 mg purified theaflavins, building on multicenter LDL-C data with theaflavin-enriched tea extract (`12824094`, n=240). **French oak wood extract / Robuvit** (`32230721`, *Nutrients* 2020, ≥40% ellagitannins) improved SF-36 recovery and oxidative stress post-hysterectomy. **Secoisolariciresinol diglucoside** (`18053310`, *Br J Nutr* 2008, n=55) lowered LDL-C and fasting glucose dose-dependently at 600 mg/day for 8 weeks, corroborated by liver/lipid findings at 100 mg/day (`20797475`, n=30).

### Caveats for Dossier Curation

Most candidates rely on small-to-moderate, single-region, or population-specific RCTs (e.g., athletes, overweight men, older Japanese women, post-surgical recovery). Subsequent full evidence dossiers should evaluate replication, standardization assays (e.g., total PMFs, glabridin %, delphinidin %), drug-interaction risks (CYP3A4/P-gp modulation), and regulatory ceilings.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Gnetin C (Melinjo Seed Stilbene)",
      "pmid": "31234376",
      "rationale": "Resveratrol dimer from Gnetum gnemon seeds. In a 14-day double-blind RCT (n=12 healthy adults), pure gnetin C caused no reported side effects, increased NKG2D+/NKp46+ NK cells and K562 cytotoxicity, and decreased neutrophils, uric acid,"
    },
    {
      "name": "Piceatannol (Passion Fruit Seed Stilbene)",
      "pmid": "29057795",
      "rationale": "Hydroxylated plant stilbene analog of resveratrol abundant in Passiflora edulis seeds. An 8-week randomized placebo-controlled trial (n=39; 20 mg/day) reduced serum insulin, HOMA-IR, blood pressure, and heart rate in overweight men, with"
    },
    {
      "name": "Xanthohumol (Hops Prenylflavonoid)",
      "pmid": "41834265",
      "rationale": "Prenylated chalcone flavonoid derived from Humulus lupulus. In an 8-week triple-masked Phase 2 RCT (n=20 adults with Crohn's disease), 24 mg/day was safe and well tolerated (>95% adherence) and yielded modest between-group improvements in"
    },
    {
      "name": "Glabridin (Licorice Flavonoid Oil)",
      "pmid": "32162239",
      "rationale": "Isoflavan polyphenol-standardized licorice flavonoid oil (LFO). In a 16-week double-blind RCT in 73 exercising women aged 59-85, 300 mg/day LFO significantly prolonged one-leg standing balance (p=0.03) and lowered BMI (p=0.01) and body fat"
    },
    {
      "name": "Tangeretin (Citrus Polymethoxyflavone)",
      "pmid": "42841334",
      "rationale": "Citrus-peel pentamethoxyflavone targeting lipid metabolism and exercise adaptation. A 30-day paired double-blind RCT (n=30 female combat-sports athletes; 400 mg/day) lowered body-fat percentage and triglycerides (-25.0%, p=0.048), raised"
    },
    {
      "name": "Kaempferia parviflora Polymethoxyflavones",
      "pmid": "33272042",
      "rationale": "Black ginger rhizome extract rich in polymethoxyflavones. In a 12-week double-blind RCT (n=194 male student-athletes; 360 mg/day), supplementation improved grip and back-leg strength, VO2max, 50-m sprint time, and heart-rate variability"
    },
    {
      "name": "Maqui Berry Extract (Delphinol® Delphinidins)",
      "pmid": "24861886",
      "rationale": "Aristotelia chilensis extract standardized to >=25% delphinidins and >=35% total anthocyanins. A double-blind placebo-controlled crossover RCT (n=10 with moderate glucose intolerance) showed lower postprandial blood glucose and insulin"
    },
    {
      "name": "Moro Blood Orange Extract (Anthocyanins)",
      "pmid": "40956687",
      "rationale": "Anthocyanin-rich Citrus sinensis cultivar extract. A 2026 systematic review and meta-analysis of 3 RCTs (n=252 overweight/obese adults) found significant reductions in body weight (MD -2.08 kg, p<0.01) and fat mass (MD -1.53 kg, p=0.03)"
    },
    {
      "name": "Oligonol® (Oligomerized Lychee Polyphenols)",
      "pmid": "40887285",
      "rationale": "Bioavailable low-molecular-weight flavanol monomer/dimer oligomer processed from Litchi chinensis extract. A 12-week double-blind RCT (n=66 randomized, 63 analyzed; 200 mg/day) significantly reduced CT-quantified abdominal visceral fat"
    },
    {
      "name": "Theaflavins (Black Tea Polyphenols)",
      "pmid": "25514559",
      "rationale": "Benzotropolone polyphenols formed during black tea fermentation. A double-blind randomized crossover study (n=24 healthy adults) found a single 300 mg dose of purified theaflavins increased EndoPAT microvascular reactive hyperemia index"
    },
    {
      "name": "French Oak Wood Extract (Robuvit®)",
      "pmid": "32230721",
      "rationale": "Quercus robur wood extract standardized to >=40% ellagitannin polyphenols (roburins). In a 4-week double-blind placebo-controlled RCT (300 mg/day post-hysterectomy), supplementation significantly improved SF-36 general and mental health"
    },
    {
      "name": "Secoisolariciresinol Diglucoside (Flaxseed)",
      "pmid": "18053310",
      "rationale": "Major dietary flaxseed lignan polyphenol converted to enterodiol and enterolactone. In an 8-week double-blind RCT (n=55 hypercholesterolemic adults), 600 mg/day lowered total and LDL cholesterol by 22.0-24.38% (p<0.005 vs placebo) and"
    }
  ]
}
```