<!-- task_key=atlas_expansion:otc:microbiome_postbiotics:w18 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 18 OTC Expansion: Microbiome & Postbiotics

All 12 candidates below were selected to complement the existing 747-entry atlas (avoiding core staples and every `existing_sample` entry such as Sodium Propionate, *Bifidobacterium adolescentis* SBT2786, *Lactococcus lactis* H61, *Bifidobacterium animalis* CECT 8145, *Loigolactobacillus coryniformis* K8, Fermented Soybean DW2009, Fermented Red Ginseng, Pleuran, and *Tremella fuciformis*). Each candidate's PubMed identifier, study design, and outcomes were verified live via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`).

### Sub-Pillar Coverage

- **Targeted Colonic SCFA Esters (2):** *Inulin-Propionate Ester (IPE)* (PMID `30971437`, *Gut* 2019) delivers propionate to the colon and improved insulin resistance (HOMA2-IR) while reducing circulating IL-8 versus cellulose. *Butyrylated High-Amylose Maize Starch (HAMSB)* (PMID `40947861`, *Cancer Prev Res* 2025) delivers butyrate to the colon; its primary intention-to-treat polyp endpoint in familial adenomatous polyposis was null (0.9 FC, p=0.218), with only a non-significant per-protocol trend for fewer small polyps (0.79 FC, p=0.051), illustrating realistic effect boundaries.
- **Novel Prebiotic Fibers & Algal/Fungal Polysaccharides (3):** *Chitin-Glucan Fiber* (PMID `35614185`, *Sci Rep* 2022) improved postprandial glycemia/triglyceridemia in breath-H2-stratified cardiometabolic-risk adults and altered gut taxa (with a separate trial, PMID `22948945`, reporting reduced oxidized LDL at 4.5 g/day). *Arabinoxylan Oligosaccharides (AXOS)* (PMID `31983281`, *Gut Microbes* 2020) selectively increased fecal *Bifidobacterium* and softened stools in slow-transit adults without altering whole-gut transit time or systemic SCFAs. *Paramylon (Euglena gracilis EOD-1)* (PMID `33053626`, *Nutrients* 2020) is a linear algal beta-1,3-glucan that lowered fatigue sensations and raised work efficiency and serum biological antioxidant potential over 4 weeks.
- **Heat-Killed Postbiotics (2):** *Heat-Killed Lactiplantibacillus plantarum L-137* (PMID `31620886`, *Eur J Nutr* 2020) lowered AST, ALT, and selected lipid/leukocyte markers while increasing PBMC proliferation in overweight adults, most pronounced in higher-CRP individuals. *Heat-Treated Lactiplantibacillus plantarum OLL2712* (PMID `32023901`, *Nutrients* 2020) delivered in yogurt produced a greater HbA1c drop than control yogurt and prevented increases in HOMA-IR and chronic inflammation markers in prediabetic adults.
- **Distinct Precision & Aging-Relevant Probiotic Strains (3):** *Hafnia alvei HA4597* (PMID `34205871`, *Nutrients* 2021) produces the alpha-MSH-mimetic satiety peptide ClpB and improved >=3% weight loss, fullness, hip circumference, and fasting glycemia in overweight adults on a hypocaloric diet. *Bacillus subtilis CU1* (PMID `26640504`, *Immun Ageing* 2015) did not significantly cut total infectious-symptom days in seniors aged 60–74 (p=0.2015), but raised fecal and salivary secretory IgA in the biomarker subset. *Limosilactobacillus fermentum ME-3* (PMID `16080791`, *Nutr J* 2005) boosted total fecal lactobacilli and improved blood total antioxidative activity and status in healthy volunteers.
- **Fermented-Food Bioactives (2):** *Poly-Gamma-Glutamic Acid (Gamma-PGA)* (PMID `18187428`, *J Am Coll Nutr* 2007), a natto-derived biopolymer, increased acute isotopic calcium absorption in postmenopausal women (39.1% vs 34.6%, p<0.01). *Fermented Papaya Preparation (FPP)* (PMID `16804018`, *Ann N Y Acad Sci* 2006) enhanced antioxidant protection in GSTM1-null healthy elderly adults in a 3-month crossover trial.

### Curation Notes

No candidate relies on pre-clinical-only data or duplicate *Bifidobacterium* strains from `existing_sample`. Both positive and mixed/null primary trial endpoints (HAMSB, *B. subtilis* CU1, AXOS WGTT) are reported accurately to support unbiased evidence grading in downstream monographs.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Inulin-Propionate Ester (IPE)",
      "pmid": "30971437",
      "rationale": "Targeted colonic propionate-delivery conjugate; in a randomized, double-blind crossover trial of 12 overweight/obese non-diabetic adults (20 g/day for 42 days, Gut 2019), IPE improved HOMA2 insulin resistance (1.23 vs 1.59, p=0.001) and"
    },
    {
      "name": "Butyrylated High-Amylose Maize Starch (HAMSB)",
      "pmid": "40947861",
      "rationale": "Targeted colonic butyrate-delivery esterified starch; in a randomized, double-blind crossover trial in 72 familial adenomatous polyposis patients (40 g/day for 6 months, Cancer Prev Res 2025), the primary global polyp endpoint was null"
    },
    {
      "name": "Chitin-Glucan Fiber",
      "pmid": "35614185",
      "rationale": "Insoluble fungal cell-wall prebiotic fiber; in a double-blind crossover RCT of 15 adults at cardiometabolic risk (4.5 g/day for 3 weeks, Sci Rep 2022), it increased breath H2, modulated Ruminococcaceae/Eubacterium taxa, and attenuated"
    },
    {
      "name": "Arabinoxylan Oligosaccharides (AXOS)",
      "pmid": "31983281",
      "rationale": "Wheat-bran-derived prebiotic oligosaccharide; in a 12-week double-blind RCT of 48 healthy adults with slow gut transit (15 g/day, Gut Microbes 2020), AXOS increased fecal Bifidobacterium and softened stool consistency without significantly"
    },
    {
      "name": "Paramylon (Euglena gracilis EOD-1)",
      "pmid": "33053626",
      "rationale": "Microalgae-derived crystalline beta-1,3-glucan polysaccharide; in a 4-week double-blind RCT of 66 healthy adults (Nutrients 2020), paramylon supplementation significantly reduced physical and mental fatigue sensations while improving"
    },
    {
      "name": "Heat-Killed Lactiplantibacillus plantarum L-137",
      "pmid": "31620886",
      "rationale": "Immunomodulatory paraprobiotic (published as Lactobacillus plantarum L-137); in a 12-week double-blind RCT of 100 overweight healthy adults (10 mg/day, Eur J Nutr 2020), it increased ConA-stimulated PBMC proliferation and reduced AST, ALT,"
    },
    {
      "name": "Heat-Treated Lactiplantibacillus plantarum OLL2712",
      "pmid": "32023901",
      "rationale": "Anti-inflammatory postbiotic strain (published as Lactobacillus plantarum OLL2712); in a 12-week RCT of 130 prediabetic adults (>5e9 heat-treated cells/day in yogurt, Nutrients 2020), it yielded a greater HbA1c reduction than conventional"
    },
    {
      "name": "Hafnia alvei HA4597",
      "pmid": "34205871",
      "rationale": "Precision commensal probiotic producing the alpha-MSH-mimetic satiety peptide ClpB; in a 12-week multicenter double-blind RCT of 236 overweight adults on a hypocaloric diet (100B CFU/day, Nutrients 2021), more subjects achieved >=3% weight"
    },
    {
      "name": "Bacillus subtilis CU1",
      "pmid": "26640504",
      "rationale": "Spore-forming probiotic studied in older adults; in a 4-month double-blind RCT of 100 seniors aged 60-74 (2e9 spores/day intermittently, Immun Ageing 2015), total infectious-symptom days did not differ significantly (5.1 vs 6.6 d,"
    },
    {
      "name": "Limosilactobacillus fermentum ME-3",
      "pmid": "16080791",
      "rationale": "Glutathione-supporting antioxidative probiotic (published as Lactobacillus fermentum ME-3); across two 3-week healthy volunteer studies including a double-blind RCT (n=24 capsules"
    },
    {
      "name": "Poly-Gamma-Glutamic Acid (Gamma-PGA)",
      "pmid": "18187428",
      "rationale": "Fermented-soybean (natto) anionic biopolymer; in a randomized, single-blind crossover double-stable-isotope study of 24 postmenopausal women (J Am Coll Nutr 2007), a single 60 mg dose increased intestinal calcium absorption versus control"
    },
    {
      "name": "Fermented Papaya Preparation (FPP)",
      "pmid": "16804018",
      "rationale": "Standardized yeast/fermented Carica papaya nutraceutical; in a 3-month randomized placebo-controlled crossover trial of 54 healthy elderly adults (9 g/day, Ann N Y Acad Sci 2006), FPP significantly enhanced antioxidant protection in the"
    }
  ]
}
```