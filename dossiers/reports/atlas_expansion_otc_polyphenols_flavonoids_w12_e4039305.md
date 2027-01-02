<!-- task_key=atlas_expansion:otc:polyphenols_flavonoids:w12 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 12 Expansion Rationale — Dietary Polyphenols, Flavones, Flavanones, Anthocyanidins & Plant Stilbenes

This wave adds 12 genuinely novel OTC polyphenol ingredients and bioavailable delivery forms spanning underrepresented chemical subclasses, with every primary PMID live-verified via NCBI PubMed `esummary.fcgi` and `efetch.fcgi` abstracts. None duplicate the `existing_sample` (e.g., G-Hesperidin, 8-Prenylnaringenin, Gnetin C, Piceatannol, Rhaponticin, Applephenon, Robuvit, Moro Blood Orange, Maqui, Black Raspberry, Eriocitrin, Benifuuki, Ecklonia cava, Black Soybean C3G) or core staples (resveratrol, quercetin, EGCG, curcumin, berberine).

#### Chemical & Mechanistic Coverage
- **Chalcones & Prenylchalcones:** Ashitaba Chalcone (`Angelica keiskei`, 4-hydroxyderricin and xanthoangelol) and Xanthohumol (`Humulus lupulus`, structurally distinct from the flavanone 8-prenylnaringenin). Supporting evidence for xanthohumol also includes an acute crossover trial showing 0.125 mg attenuated lipoteichoic acid-induced IL-1β, IL-6, and sCD14 release in human PBMCs (PMID 35857130).
- **Isoflavan:** Glabridin-standardized Licorice Flavonoid Oil, targeting DXA total body fat and CT visceral fat in overweight adults.
- **Polymethoxyflavones (PMFs):** `Kaempferia parviflora` purified PMFs and standalone citrus Tangeretin. Related `Citrus depressa` PMF combinations (nobiletin plus tangeretin) have also shown reduced nocturia voids in older adults (PMID 37109094), though standalone tangeretin provides cleaner single-compound attribution.
- **Bioavailable Flavonol & Flavan-3-ol Forms:** Enzymatically Modified Isoquercitrin (EMIQ, alpha-oligoglucosylated quercetin with 17-fold higher bioavailability than quercetin aglycone) and Oligonol (low-molecular-weight oligomerized lychee and tea polyphenols). Oligonol is further supported by a 12-week RCT in older adults (n=103 analyzed, mean age 64 yr) showing improved walking speed and preserved mid-thigh cross-muscle area in men (PMID 35985196).
- **Flavanone Glycoside:** Narirutin-standardized unripe Green Mandarin (`Citrus unshiu`) extract for periorbital skin aging, distinct from hesperidin, eriocitrin, and bergamot entries.
- **Anthocyanin & Ellagic-Acid Botanicals:** Jaboticaba Peel (`Plinia jaboticaba`), Cornelian Cherry (`Cornus mas`), and acylated anthocyanins from Purple Sweet Potato (`Ipomoea batatas`). Jaboticaba peel also has a 5-week parallel RCT in 49 adults with metabolic syndrome showing improved glucose AUC (p=0.025) and IL-6 (p=0.045; PMID 38493538).
- **Bioavailable Plant Stilbene Form:** Liquid micellar grapevine-shoot extract (`Vineatrol30`), demonstrating a 5.0-fold AUC and 10.6-fold Cmax increase for *trans*-resveratrol versus native powder.

#### Key Evidence Limitations & Notes
- **Bioavailability nuance:** In the `Vineatrol30` PK trial (PMID 29534330), *trans*-ε-viniferin was undetectable in plasma and urine despite micellar solubilization, so systemic exposure reflects *trans*-resveratrol gains rather than dimer absorption.
- **Acute vs chronic endpoints:** EMIQ's primary endothelial trial (PMID 31870463) tested acute post-meal FMD (1.5 h); long-term vascular trials remain needed. Similarly, several visceral-fat trials (Ashitaba, `K. parviflora`, Oligonol, Glabridin) ran 8–12 weeks in predominantly East Asian overweight cohorts.
- **Publication-type note:** 11 of 12 primary PMIDs carry the MeSH `Randomized Controlled Trial` tag; Glabridin (PMID 24345587) is indexed as `Journal Article` in PubMed though its title and abstract explicitly report a randomized, double-blind, placebo-controlled design.
- **Disease context:** Xanthohumol's Phase 2 RCT (PMID 41834265) focused on safety/tolerability in active Crohn's disease (n=20); metabolic and hepatic markers (BMI, GGT) were secondary between-group differences.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Ashitaba Chalcone (Angelica keiskei)",
      "pmid": "38557440",
      "rationale": "In a 12-week double-blind RCT of 42 overweight adults (BMI 25 to <30), 16 mg/day of Ashitaba chalcone (10.1 mg 4-hydroxyderricin and 5.9 mg xanthoangelol) significantly reduced CT-measured abdominal visceral fat area (p<0.05) and waist"
    },
    {
      "name": "Xanthohumol (Hop Prenylchalcone)",
      "pmid": "41834265",
      "rationale": "In an 8-week triple-masked, placebo-controlled Phase 2 RCT in 20 adults with unremitted Crohn's disease, 24 mg/day of xanthohumol was well tolerated (>95% adherence, no attributable serious adverse events) and showed between-group"
    },
    {
      "name": "Glabridin (Licorice Flavonoid Oil)",
      "pmid": "24345587",
      "rationale": "In an 8-week randomized, double-blind, placebo-controlled study of 84 moderately overweight adults (BMI 24–30), licorice flavonoid oil at 300, 600, or 900 mg/day significantly reduced DXA total body fat mass, while 900 mg/day also lowered"
    },
    {
      "name": "Kaempferia parviflora Polymethoxyflavones",
      "pmid": "33475663",
      "rationale": "In a 12-week double-blind RCT of 80 overweight Japanese adults (BMI 23.0 to <30), 12 mg/day of purified Kaempferia parviflora polymethoxyflavone significantly reduced CT visceral fat area and total fat area versus placebo at weeks 8 and 12"
    },
    {
      "name": "Tangeretin (Citrus Polymethoxyflavone)",
      "pmid": "42841334",
      "rationale": "In a 30-day paired double-blind RCT of 30 female combat-sports athletes, 400 mg/day of standalone tangeretin increased HDL-C by 8.86% (p=0.002), lowered triglycerides by 25.00% (p=0.048), reduced body-fat percentage (23.92% to 22.92%), and"
    },
    {
      "name": "Enzymatically Modified Isoquercitrin (EMIQ)",
      "pmid": "31870463",
      "rationale": "In a randomized controlled crossover trial of 25 adults with at least one CVD risk factor, acute EMIQ (2 mg aglycone eq/kg; 17-fold higher bioavailability than quercetin aglycone) elevated plasma quercetin metabolites (p<0.001) and"
    },
    {
      "name": "Oligonol (Oligomerized Lychee Polyphenols)",
      "pmid": "40887285",
      "rationale": "In a 12-week double-blind RCT of 66 overweight Japanese adults (63 analyzed, BMI 25 to <30), 200 mg/day of Oligonol (40 mg flavanol monomers and dimers from lychee and tea) significantly reduced CT-quantified abdominal visceral fat area"
    },
    {
      "name": "Jaboticaba Peel Extract (Plinia jaboticaba)",
      "pmid": "41215004",
      "rationale": "In a 4-week randomized crossover trial of 19 healthy adults, 7 g/day of jaboticaba peel powder (225 mg total polyphenols including 78 mg cyanidin-3-O-glucoside and 50 mg ellagic acid) lowered fasting and postprandial IL-6 by 30–40%"
    },
    {
      "name": "Cornelian Cherry Extract (Cornus mas)",
      "pmid": "31418933",
      "rationale": "In an 8-week double-blind RCT of 84 postmenopausal women (45–60 yr), 900 mg/day (3×300 mg) of Cornus mas fruit extract significantly reduced body weight, BMI, waist circumference, LDL/HDL ratio, total cholesterol/HDL ratio, and fibrinogen"
    },
    {
      "name": "Green Mandarin Narirutin Extract",
      "pmid": "35405965",
      "rationale": "In a 12-week double-blind, placebo-controlled RCT in adults with periorbital wrinkles, 300 mg/day of narirutin-standardized unripe Citrus unshiu (green mandarin) extract significantly improved periorbital wrinkle depth (p=0.011), volume"
    },
    {
      "name": "Purple Sweet Potato Anthocyanins",
      "pmid": "27530473",
      "rationale": "In an 8-week double-blind, placebo-controlled pilot RCT of 40 Caucasians (41–69 yr, 39 completed) with borderline hepatitis, purple-fleshed sweet potato beverage (3×177 mg = 531 mg/day anthocyanins) lowered serum GGT (day 43 p=0.038), AST"
    },
    {
      "name": "Micellar Grapevine-Shoot Stilbenes",
      "pmid": "29534330",
      "rationale": "In a randomized crossover PK trial of 12 healthy adults, a single 500 mg dose of grapevine-shoot extract (Vineatrol30; 30 mg trans-resveratrol, 75 mg trans-ε-viniferin) in liquid micelles increased trans-resveratrol AUC 5.0-fold and Cmax"
    }
  ]
}
```