<!-- task_key=atlas_expansion:otc:marine_lipids_micronutrients:w9 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 9 Expansion Scope (`marine_lipids_micronutrients`, OTC)

All 12 candidates were selected to extend the catalog beyond core staples and wave-8 entries (`Cetoleic Acid-Rich Marine Oil`, `Herring Roe Phospholipid Oil`, `MAG-EPA/DHA`, `Scallop-Derived Plasmalogen`, `Se-Methylselenocysteine`, `Self-Emulsifying Tocotrienols`, `SPM-Enriched Marine Lipid Concentrate`, `Sucrosomial Magnesium`, `Selenium-Enriched Yeast`). Selenium, tocotrienol, roe-oil, plasmalogen, and Sucrosomial forms were intentionally avoided to maximize novelty.

Every primary and supporting PMID was verified live via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and full-abstract `efetch.fcgi`), confirming human-only MeSH indexing (`Humans=True`, `Animals=False`).

#### 1. Specialized Marine & Omega-3 Lipid Fractions (4)
- **AquaCelle Self-Emulsifying Omega-3** (`PMID 31637467`, *Eur J Nutr* 2020, DB RCT): SEDDS-formulated omega-3 ethyl esters (680 mg oil; 272 mg EPA EE + 204 mg DHA EE) improved total EPA+DHA Cmax 3.7-fold and AUC0–24h 7.1-fold under low-fat conditions vs unformulated ethyl esters.
- **Ahiflower Oil (Stearidonic Acid-Rich)** (`PMID 28287415`, *Nutrients* 2017, DB RCT, n=88): *Buglossoides arvensis* seed oil (20% SDA) dose-dependently raised plasma and mononuclear-cell EPA, ETA, and n-3 DPA over 28 days (not DHA) and increased LPS-stimulated IL-10 at the 100% dose.
- **Omega-3 Phosphatidylserine (PS-DHA)** (`PMID 20523044`, *Dement Geriatr Cogn Disord* 2010, DB RCT, n=157): 15 weeks of PS-DHA improved verbal immediate recall in non-demented older adults with memory complaints (exploratory post-hoc gains strongest with higher baseline cognition).
- **ALA-Enriched Diacylglycerol Oil** (`PMID 28202845`, *J Nutr Sci Vitaminol* 2016, crossover DB RCT, n=38): Single 2.50 g dose reduced postprandial serum triglycerides vs rapeseed triacylglycerol control, with larger effects in adults with BMI ≥25 kg/m² or fasting insulin >10 μU/mL.

#### 2. Fat-Soluble Vitamins & Carotenoid Isomers (3)
- **Phytoene and Phytofluene** (`PMID 30836363`, *Skin Pharmacol Physiol* 2019, multicenter DB RCT, n=149): Colorless C40 carotenoids (5.8 mg/day inside a tomato nutrient complex) reduced UVB-induced erythema (Δa*) and IL-6/TNF-α upregulation over 12 weeks; visual MED did not differ.
- **Meso-Zeaxanthin** (`PMID 38890092`, *Nutr Metab Cardiovasc Dis* 2024, DB RCT): Co-formulated with lutein (10 mg) and zeaxanthin (2 mg) for 6 months (10 mg MZ), lowered serum IL-1β, TNF-α, and OxLDL; meta-analytic data (`PMID 27420092`, 20 RCTs) showed greater MPOD gains when MZ was included.
- **Calcifediol (25-Hydroxyvitamin D3)** (`PMID 39385006`, *Eur J Clin Nutr* 2025, meta-analysis, 17 studies, n=1,575): Raised serum 25(OH)D more efficaciously than cholecalciferol; a 2022 meta-analysis (`PMID 35565827`, 7 RCTs) found improvements in handgrip strength and leg extension. Note: OTC availability varies by dose/jurisdiction.

#### 3. Trace Mineral Complexes & Bioavailable Forms (4)
- **Aquamin (Lithothamnion Minerals)** (`PMID 41359652`, *PLoS One* 2025, RCT, n=28): 180-day red-algae mineral supplementation improved cumulative UC inflammatory/mucosal biomarkers (−24% vs +38% placebo) and hip strength index (+7.3%), complementing a 90-day healthy-adult colonic proteomic RCT (`PMID 33799486`).
- **Calcium Fructoborate** (`PMID 24940052`, *Clin Interv Aging* 2014, DB RCT, n=60): 110 mg twice daily for 14 days reduced MPQ (−8.9) and WOMAC (−13.73) knee discomfort scores; a 30-day RCT (`PMID 25433580`) noted −31.3% CRP and −29.2% IL-1β vs baseline.
- **Chromium Histidinate** (`PMID 15564651`, *Biol Trace Elem Res* 2004, human PK, n=6): Demonstrated >2-year stability and higher 48-hour urinary Cr excretion than Cr picolinate (3,670±338 vs 2,082±201 ng/day); larger endpoint RCTs are still warranted.
- **Emulsified Ferric Pyrophosphate** (`PMID 41224959`, *Sci Rep* 2025, RCT): SunActive Fe (27 mg elemental Fe) matched 100 mg ferrous ascorbate on Hb and ferritin over 4 weeks in pregnancy IDA with 0% vs 11.1% adverse events.

#### 4. Dietary Sterol-Like Triterpene Esters (1)
- **Shea Triterpene Esters (SheaFlex70)** (`PMID 20013816`, *Phytother Res* 2010, DB RCT, n=89): Reduced cartilage breakdown marker CTX-II over 15 weeks (−10.6% vs +11.6% placebo, p=0.016) and TNF-α in upper-quartile biomarker OA patients (−23.9% vs −6%, p=0.041).

#### Key Caveats
- `Phytoene and Phytofluene` and `Meso-Zeaxanthin` trials used co-formulated carotenoid complexes rather than isolated single molecules.
- `Chromium Histidinate` relies on a small acute PK absorption study (n=6); `ALA-Enriched Diacylglycerol Oil` reflects single-meal postprandial kinetics.
- Dedup check against the full 524-slug backlog should be run by the orchestrator prior to ingestion (especially for `Calcifediol` and `Meso-Zeaxanthin`).

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "AquaCelle Self-Emulsifying Omega-3",
      "pmid": "31637467",
      "rationale": "In a double-blind RCT in healthy adults under low-fat conditions (680 mg oil; 272 mg EPA EE and 204 mg DHA EE), AquaCelle self-emulsifying omega-3 ethyl esters increased total EPA+DHA Cmax 3.7-fold and AUC0–24h 7.1-fold versus unformulated"
    },
    {
      "name": "Ahiflower Oil (Stearidonic Acid-Rich)",
      "pmid": "28287415",
      "rationale": "Buglossoides arvensis seed oil (~20% stearidonic acid, 18:4 n-3) bypasses rate-limiting delta-6 desaturase conversion. In a 28-day randomized double-blind placebo-controlled trial (n=88 healthy adults, 9.7 mL/day at 30%–100%), it"
    },
    {
      "name": "Omega-3 Phosphatidylserine (PS-DHA)",
      "pmid": "20523044",
      "rationale": "Conjugating long-chain omega-3 fatty acids directly to a phosphatidylserine backbone yields a distinct marine phospholipid fraction. In a 15-week double-blind placebo-controlled trial in 157 non-demented older adults with memory complaints"
    },
    {
      "name": "ALA-Enriched Diacylglycerol Oil",
      "pmid": "28202845",
      "rationale": "Diacylglycerol enriched with alpha-linolenic acid is a structured omega-3 lipid fraction less readily re-esterified into triglycerides in the intestinal mucosa. In a randomized double-blind crossover study (n=38 adults), a single 2.50 g"
    },
    {
      "name": "Phytoene and Phytofluene",
      "pmid": "30836363",
      "rationale": "Phytoene and phytofluene are colorless, UV-absorbing C40 fat-soluble carotenoids distinct from pigmented xanthophylls and carotenes. In a 12-week multicenter double-blind RCT (n=149 healthy volunteers), a tomato nutrient complex supplying"
    },
    {
      "name": "Meso-Zeaxanthin",
      "pmid": "38890092",
      "rationale": "Meso-zeaxanthin is the central foveal stereoisomer of the macular xanthophyll family distinct from dietary lutein and zeaxanthin alone. In a 6-month double-blind RCT co-formulated with lutein (10 mg), meso-zeaxanthin (10 mg), and"
    },
    {
      "name": "Calcifediol (25-Hydroxyvitamin D3)",
      "pmid": "39385006",
      "rationale": "Calcifediol is the direct 25-hydroxylated vitamin D3 metabolite, offering a distinct bioavailable fat-soluble form that bypasses hepatic 25-hydroxylation. A 2025 systematic review and meta-analysis of 17 comparative human studies (n=1,575)"
    },
    {
      "name": "Aquamin (Lithothamnion Minerals)",
      "pmid": "41359652",
      "rationale": "Aquamin is a calcified red-algae (Lithothamnion calcareum) marine multi-mineral complex supplying calcium, magnesium, and trace elements. In a 2025 180-day randomized crossover biomarker trial (n=28 mild/remission ulcerative colitis"
    },
    {
      "name": "Calcium Fructoborate",
      "pmid": "24940052",
      "rationale": "Calcium fructoborate is a nature-identical boron–fructose–calcium trace mineral complex distinct from inorganic borate salts. In a 14-day double-blind RCT (n=60 adults with knee discomfort), 110 mg twice daily lowered MPQ (−8.9) and WOMAC"
    },
    {
      "name": "Chromium Histidinate",
      "pmid": "15564651",
      "rationale": "Chromium histidinate is a shelf-stable (>2 years) histidine-chelated Cr(III) trace mineral form distinct from standard chromium picolinate. In a human bioavailability study (n=6 healthy adults, 200 μg elemental Cr), 48-hour urinary"
    },
    {
      "name": "Emulsified Ferric Pyrophosphate",
      "pmid": "41224959",
      "rationale": "Emulsified microsomal ferric pyrophosphate (SunActive Fe) is a lipid-dispersed, non-ionic oral iron form engineered for superior GI tolerability over ferrous salts. In a 2025 4-week randomized comparative trial in second-trimester pregnant"
    },
    {
      "name": "Shea Triterpene Esters (SheaFlex70)",
      "pmid": "20013816",
      "rationale": "SheaFlex70 is a standardized dietary triterpene-ester fraction extracted from Vitellaria paradoxa (shea) seeds, structurally related to plant sterols and triterpene alcohols."
    }
  ]
}
```