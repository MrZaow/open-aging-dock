<!-- task_key=atlas_expansion:otc:polyphenols_flavonoids:w17 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Expansion Rationale (Wave 17 — `polyphenols_flavonoids`)

With 730 existing atlas entries, Wave 17 prioritizes underrepresented dietary polyphenol classes and distinct bioavailable enzymatic derivatives rather than well-covered staples (e.g., resveratrol, quercetin, EGCG, curcumin, bilberry, tart cherry, or sampled entries such as ERr 731, Robuvit, UP446, phlorizin apple extract, glabridin, sumac, sorghum bicolor, and panduratin A). All 12 candidates and their PubMed IDs were retrieved and cross-checked live via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` full abstracts).

### Class Coverage

- **Plant stilbenoids (2):** Melinjo Seed Extract (*Gnetum gnemon* resveratrol dimers, notably gnetin C) and Piceatannol (hydroxylated stilbene from *Passiflora edulis* seeds).
- **Prenylated chalcones (1):** Ashitaba Chalcones (*Angelica keiskei*, standardized for 4-hydroxyderricin and xanthoangelol).
- **Bioavailable glycosylated flavanones & flavonols (2):** Alpha-Glucosyl Hesperidin (water-soluble transglycosylated hesperidin) and Enzymatically Modified Isoquercitrin (EMIQ, α-oligoglucosyl quercetin conjugate).
- **Polymethoxyflavone (1):** Sudachitin (*Citrus sudachi* peel extract).
- **Anthocyanin- & ellagitannin-rich berries/fruits (4):** Haskap Berry (*Lonicera caerulea*), Jaboticaba Peel (*Plinia cauliflora*), Boysenberry (*Rubus ursinus × idaeus*), and Cornelian Cherry (*Cornus mas*).
- **Low-MW flavanol oligomers (1):** Oligomerized Lychee Polyphenols (Oligonol).
- **Phenolic amides (1):** Avenanthramides (*Avena sativa* di-phenolic acids).

### Key Supporting Evidence & Secondary Trials

- **Muscle & healthy aging:** In a 120-enrolled (103-analyzed) DB-RCT in adults aged 64.0 ± 8.2 years (PMID 35985196), Oligonol (200 mg/day) improved 6-m walking speed in both sexes, reduced hip circumference in women, and preserved mid-thigh cross-muscle area while improving handgrip strength and 6-min walk distance in men.
- **Cellular longevity & skin aging:** Beyond its 2026 skin-aging RCT (PMID 42131241; n=82 analyzed, 10 mg/day for 8 weeks), piceatannol (100 mg/day for 2 weeks) upregulated *SIRT1* mRNA in human whole blood in an earlier trial (PMID 38792610).
- **Stilbenoid nuance:** While Melinjo seed extract (300 mg/day, n=42) increased the HMW/total adiponectin ratio via *DsbA-L* (PMID 32152335), a small pure Gnetin-C pilot (PMID 31234376; n=12) enhanced NKG2D+/NKp46+ NK cells and lowered uric acid and LDL-C, but also decreased HDL-C and adiponectin—highlighting the need for larger follow-up trials.
- **Visceral adiposity & metabolism:** Ashitaba chalcones (16 mg/day, n=42, PMID 38557440) reduced CT-measured visceral fat area and waist circumference over 12 weeks, and sudachitin (4.9 mg/day, n=38 completed, PMID 34401059) lowered the visceral-to-subcutaneous fat ratio.
- **Cognition & vascular tone:** Acute haskap berry anthocyanins (200–400 mg, n=20 older adults aged 62–81, PMID 30535796) improved episodic word recall; the 400 mg dose also improved word recognition and lowered diastolic BP and heart rate.
- **Microbiome/urolithin, substrate use & inflammation:** Jaboticaba peel/seed powder raised total urinary urolithin excretion in normoweight—but not overweight/obese—adults (PMID 41794475). Boysenberry increased postprandial fat oxidation without altering diet-induced thermogenesis (PMID 40844985). Cornelian cherry prevented adiponectin decline only in women with MASLD without changing glycemic indices (PMID 41484805). Oat avenanthramides selectively blunted post-downhill-running G-CSF, sVCAM-1, and MCP-1 while elevating IL-1Ra (PMID 32711519).
- **Bioavailable conjugates:** Pure EMIQ reduced pollinosis ocular scores, oxidized LDL, and TARC (PMID 19295240), with a separate athlete trial (PMID 31500646) showing greater lower-limb muscle gain and BAP/d-ROMs ratio alongside whey protein.

### Limitations & Curation Notes

Several candidates rely on small or short-duration Japanese/Brazilian/Iranian RCTs (n=20–59) or pilot crossover designs requiring independent replication. Alpha-glucosyl hesperidin's cited monotherapy RCT (PMID 42463117) is open-label and restricted to primary biliary cholangitis patients on maintenance therapy. Null primary or secondary endpoints (e.g., DIT in boysenberry, glycemia in *Cornus mas*, CK/soreness specificity in avenanthramides) should be preserved in full evidence profiles.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Melinjo Seed Extract (Gnetin C)",
      "pmid": "32152335",
      "rationale": "In a 14-day double-blind RCT in 42 healthy young adults, melinjo seed extract (300 mg/day; rich in trans-resveratrol dimers including gnetin C) increased the high-molecular-weight-to-total adiponectin ratio in association with DsbA-L,"
    },
    {
      "name": "Piceatannol (Passion Fruit Seed Extract)",
      "pmid": "42131241",
      "rationale": "In an 8-week double-blind RCT in healthy women aged 30–59 years (n=86 enrolled, 82 analyzed; UMIN000056580), daily passion fruit seed–derived piceatannol (10 mg/day) significantly increased facial stratum corneum hydration and improved"
    },
    {
      "name": "Ashitaba Chalcones (Angelica keiskei)",
      "pmid": "38557440",
      "rationale": "In a 12-week double-blind RCT of 42 overweight adults (BMI 25 to <30), 16 mg/day of Ashitaba chalcones (10.1 mg 4-hydroxyderricin and 5.9 mg xanthoangelol) significantly reduced CT-measured abdominal visceral fat area (p<0.05) and waist"
    },
    {
      "name": "Alpha-Glucosyl Hesperidin",
      "pmid": "42463117",
      "rationale": "In a 24-week multicenter, open-label RCT of 71 patients on maintenance therapy for primary biliary cholangitis, high-dose water-soluble glucosyl hesperidin (1,000 mg/day, vs 500 mg/day) significantly lowered gamma-glutamyl transferase by"
    },
    {
      "name": "Enzymatically Modified Isoquercitrin (EMIQ)",
      "pmid": "19295240",
      "rationale": "In an 8-week double-blind RCT of 20 adults with Japanese cedar pollinosis, EMIQ (200 mg/day), a water-soluble α-oligoglucosyl quercetin derivative, significantly lowered total ocular and ocular itching scores (p<0.05) and reduced serum"
    },
    {
      "name": "Sudachitin (Citrus sudachi Peel Extract)",
      "pmid": "34401059",
      "rationale": "In a 12-week double-blind RCT (n=41 randomized, 38 completed; aged 30–65 years, BMI 23–30 kg/m²), Citrus sudachi peel extract providing 4.9 mg/day of the polymethoxyflavone sudachitin significantly reduced the visceral-to-subcutaneous fat"
    },
    {
      "name": "Haskap Berry Anthocyanins (Lonicera caerulea)",
      "pmid": "30535796",
      "rationale": "In a double-blind, counterbalanced acute crossover study in 20 older adults (62–81 years), cyanidin-3-O-glucoside-rich haskap berry extract improved episodic word recall at 200 and 400 mg anthocyanins, while 400 mg also improved word"
    },
    {
      "name": "Jaboticaba Peel Polyphenols (Plinia cauliflora)",
      "pmid": "41794475",
      "rationale": "In a 3-week crossover RCT of 59 Brazilian adults, anthocyanin- and ellagitannin-rich jaboticaba peel and seed powder significantly increased total urinary urolithin excretion in normoweight participants (though not in overweight/obese"
    },
    {
      "name": "Boysenberry Polyphenols (Rubus ursinus x idaeus)",
      "pmid": "40844985",
      "rationale": "In a 4-week pilot double-blind crossover RCT (n=22 enrolled, 19 analyzed; UMIN000047413), daily boysenberry beverage providing 61.0 mg anthocyanins did not alter diet-induced thermogenesis or BAT-region skin temperature, but significantly"
    },
    {
      "name": "Cornelian Cherry Extract (Cornus mas)",
      "pmid": "41484805",
      "rationale": "In a 12-week double-blind RCT in MASLD patients (n=50 enrolled, 40 completed; IRCT20180419039359N1), Cornus mas extract (32 mg/day total anthocyanins) attenuated adiponectin decline in women versus placebo (p=0.01, ITT), while showing no"
    },
    {
      "name": "Oligomerized Lychee Polyphenols (Oligonol)",
      "pmid": "35985196",
      "rationale": "In a double-blind RCT of middle-aged and older adults (n=120 enrolled, 103 analyzed; mean age 64.0 ± 8.2 years), 200 mg/day Oligonol reduced hip circumference and increased 6-m walking speed in women, and improved walking speed, 6-min walk"
    },
    {
      "name": "Avenanthramides (Avena sativa)",
      "pmid": "32711519",
      "rationale": "In an 8-week double-blind RCT of 24 young men and women (NCT02584946), oat cookies enriched with 206 mg/kg avenanthramides attenuated post-downhill-running G-CSF and sVCAM-1 (p<0.05), kept MCP-1 below baseline at 24–72 h, and elevated"
    }
  ]
}
```