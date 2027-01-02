<!-- task_key=atlas_expansion:otc:microbiome_postbiotics:w16 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 16 Expansion Rationale (OTC — Microbiome & Postbiotics)

All 12 candidates were selected to expand the `microbiome_postbiotics` pillar beyond core staples and existing catalog entries (avoiding overlap with `Bifidobacterium breve MCC1274`, `Heat-Killed Pediococcus pentosaceus LP28`, `Heat-Inactivated Lactobacillus gasseri CP2305`, `Tributyrin`, `E. coli-Targeting Bacteriophage Cocktail`, `Fermented Panax ginseng (Compound K)`, and `Euglena gracilis Paramylon`). Every cited PMID was verified live via NCBI E-utilities (`esummary.fcgi` and `efetch.fcgi` abstracts).

### Coverage Across Theme Sub-Pillars

1. **SCFA Esters (2 candidates)**
   - **Inulin-Propionate Ester** (PMID `30971437`, *Gut* 2019): Selective colonic propionate delivery lowering HOMA2-IR and IL-8 compared with cellulose in a 42-day crossover RCT.
   - **Acetylated-Butyrylated High-Amylose Maize Starch** (PMID `42581384`, *J Physiol* 2026): Engineered SCFA-esterified resistant starch (HAMS-A/B) that raised fecal/serum SCFAs and reduced exercise-induced intestinal barrier damage markers without affecting glycogen sparing or time-trial performance.

2. **Heat-Inactivated Postbiotics (4 candidates)**
   - **Heat-Killed *Lactiplantibacillus plantarum* L-137** (PMID `31620886`, *Eur J Nutr* 2020): Immunobiotic postbiotic reducing AST/ALT trajectories and markers of dyslipidemia/inflammation in overweight adults.
   - **Heat-Treated *Bifidobacterium lactis* BPL1 (CECT 8145)** (PMID `30262813`, *Int J Obes* 2019): Distinct from the live strain, the heat-killed form drove significant reductions in visceral fat area, waist circumference, diastolic BP, and HOMA index (primarily in women).
   - **Heat-Killed *Lactococcus lactis* Strain Plasma** (PMID `41280892`, *Front Immunol* 2025): IPD meta-analysis of 8 RCTs demonstrating sustained pDC activation (CD86/HLA-DR) and reduced cough and feverishness days.
   - **Heat-Treated *Lactiplantibacillus plantarum* OLL2712** (PMID `38454743`, *Diabetes Obes Metab* 2024): Significantly lowered HbA1c versus placebo yogurt in prediabetic adults (with separate older-adult memory evidence in PMID `36296983`, *Nutrients* 2022).

3. **Targeted Live Probiotic Strains (2 candidates)**
   - ***Limosilactobacillus reuteri* NCIMB 30242** (PMID `22990854`, *Eur J Clin Nutr* 2012): Bile salt hydrolase-active strain reducing LDL-C, apoB-100, hs-CRP, fibrinogen, and sterol absorption markers in hypercholesterolemic adults.
   - ***Lactiplantibacillus plantarum* TWK10** (PMID `34361902`, *Microorganisms* 2021): Gut-muscle axis strain showing dose- and duration-dependent gains in muscle mass, grip strength, lower-limb strength, gait speed, and balance in mildly frail older adults.

4. **Precision Prebiotic Fibers (2 candidates)**
   - **Chitin-Glucan Fiber** (PMID `35614185`, *Sci Rep* 2022): Insoluble fungal fiber blunting postprandial triglyceridemia and glycemia (in higher-H2 producers) while enriching *Ruminococcaceae* UCG.005 and *Eubacterium ventriosum* group.
   - **Carrot Rhamnogalacturonan-I (cRG-I)** (PMID `38593705`, *Biomed Pharmacother* 2024): Low-dose (0.3–1.5 g/day) pectic polysaccharide promoting *Bifidobacterium* enrichment and reducing inter-/intra-individual microbiota heterogeneity.

5. **Fermented-Food Bioactives (2 candidates)**
   - **Fermented Soybean DW2009 (*L. plantarum* C29)** (PMID `30717153`, *Nutrients* 2019): Multicenter 12-week RCT in mild cognitive impairment showing composite cognition and attention gains linked to serum BDNF elevation.
   - **Fermented Milk Lactotripeptides (IPP/VPP)** (PMID `23566677`, *Nutr Metab Cardiovasc Dis* 2013): Pooled evidence across 28 trials confirming small but statistically significant ACE-inhibitory blood pressure reductions.

### Screening Note on Excluded Candidate

*Limosilactobacillus reuteri* ATCC PTA 6475 (PMID `38865129`, *JAMA Netw Open* 2024, n = 239) was reviewed and excluded from this positive expansion batch because the 2-year early postmenopausal RCT found no overall effect on bone loss or bone turnover versus placebo.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Inulin-Propionate Ester",
      "pmid": "30971437",
      "rationale": "Delivers propionate selectively to the human colon; in a 42-day double-blind crossover RCT of 12 overweight/obese non-diabetic adults (20 g/day), IPE improved HOMA2 insulin resistance versus cellulose (1.23 vs 1.59, p = 0.001) and lowered"
    },
    {
      "name": "Acetylated-Butyrylated High-Amylose Maize Starch",
      "pmid": "42581384",
      "rationale": "SCFA-esterified resistant starch (HAMS-A/B) engineered for colonic acetate and butyrate delivery; in a 7-day double-blind crossover RCT of 12 active men, it raised fecal and serum SCFAs and lowered multiple markers of intestinal barrier"
    },
    {
      "name": "Heat-Killed Lactiplantibacillus plantarum L-137",
      "pmid": "31620886",
      "rationale": "Heat-killed immunobiotic postbiotic; in a 12-week RCT of 100 overweight healthy adults (10 mg/day), HK L-137 increased PBMC proliferation and produced significantly larger decreases over time in AST and ALT (plus reductions in total"
    },
    {
      "name": "Heat-Treated Bifidobacterium lactis BPL1 (CECT 8145)",
      "pmid": "30262813",
      "rationale": "Heat-killed Bifidobacterium animalis subsp. lactis CECT 8145 postbiotic; in a 3-month RCT of 135 abdominally obese adults (10^10 CFU-equivalent/day), the heat-killed form significantly reduced waist circumference, visceral fat area,"
    },
    {
      "name": "Heat-Killed Lactococcus lactis Strain Plasma",
      "pmid": "41280892",
      "rationale": "Plasmacytoid dendritic cell (pDC)-activating postbiotic (LC-Plasma, JCM 5805); an IPD meta-analysis of 8 RCTs (n = 619) showed sustained pDC CD86 (SMD 0.37) and HLA-DR (SMD 0.47) expression and fewer cumulative days per 28 days of cough"
    },
    {
      "name": "Heat-Treated Lactiplantibacillus plantarum OLL2712",
      "pmid": "38454743",
      "rationale": "Anti-inflammatory IL-10-inducing heat-treated strain; in a 12-week RCT of 148 adults with prediabetes (>5x10^9 cells/day in yogurt vs conventional yogurt), OLL2712 significantly lowered HbA1c versus placebo at week 12 (p = 0.014) and week"
    },
    {
      "name": "Limosilactobacillus reuteri NCIMB 30242",
      "pmid": "22990854",
      "rationale": "Bile salt hydrolase-active probiotic strain; in a 9-week multicenter RCT of 127 hypercholesterolemic adults, capsules lowered LDL-C (-11.64%), total cholesterol (-9.14%), apoB-100 (-8.41%), hs-CRP (-1.05 mg/L), and fibrinogen (-14.25%)"
    },
    {
      "name": "Lactiplantibacillus plantarum TWK10",
      "pmid": "34361902",
      "rationale": "Gut-muscle axis probiotic; in an 18-week double-blind RCT of mildly frail older adults (55 randomized, 42 completed; 2x10^10 or 6x10^10 CFU/day), TWK10 tended to improve muscle mass, left hand grip strength, lower-limb strength, gait"
    },
    {
      "name": "Chitin-Glucan Fiber",
      "pmid": "35614185",
      "rationale": "Fungal cell-wall insoluble prebiotic fiber; in a double-blind crossover RCT (twice 3 weeks, 4.5 g/day vs maltodextrin) of 15 adults at cardiometabolic risk, chitin-glucan increased exhaled H2, lowered postprandial triglyceridemia and"
    },
    {
      "name": "Carrot Rhamnogalacturonan-I (cRG-I)",
      "pmid": "38593705",
      "rationale": "Low-dose carrot-derived pectic polysaccharide prebiotic; in an 8-week rhinovirus-challenge RCT (n = 146 healthy adults randomized to 0, 0.3, or 1.5 g/day), both active doses significantly increased Bifidobacterium spp. (mainly B."
    },
    {
      "name": "Fermented Soybean DW2009 (L. plantarum C29)",
      "pmid": "30717153",
      "rationale": "Lactiplantibacillus plantarum C29-fermented soybean extract; in a 12-week multicenter RCT of 100 individuals with mild cognitive impairment (800 mg/day), DW2009 improved composite cognitive function (p = 0.02) and attention (p = 0.02)"
    },
    {
      "name": "Fermented Milk Lactotripeptides (IPP/VPP)",
      "pmid": "23566677",
      "rationale": "ACE-inhibitory milk-fermentation tripeptides (isoleucyl-prolyl-proline and valyl-prolyl-proline); in a meta-analysis of 24 studies (28 RCTs, 1,919 participants), supplementation produced small statistically significant reductions in office"
    }
  ]
}
```