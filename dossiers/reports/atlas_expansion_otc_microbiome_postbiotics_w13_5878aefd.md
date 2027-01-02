<!-- task_key=atlas_expansion:otc:microbiome_postbiotics:w13 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 13 Expansion Overview — Microbiome & Postbiotics (OTC)

This wave proposes **12 novel, PubMed-verified OTC candidates** within `microbiome_postbiotics`, intentionally avoiding items in `existing_sample` (e.g., *Hafnia alvei* HA4597, heat-killed *L. pentosus* b240, inactivated *L. reuteri* DSM 17648, *B. bifidum* BGN4 / *B. longum* BORI, PreforPro, D-tagatose, 6'-SL, yeast mannan, lactotripeptides) and common core staples. All cited PMIDs were verified live against NCBI PubMed `esummary.fcgi` and `efetch.fcgi` abstracts.

### Coverage by Sub-Class

1. **SCFA-Esterified Conjugates & Resistant Starches (2)**
   - **Inulin-Propionate Ester (PMID 30971437)**: Selective colonic propionate delivery (20 g/day, 42-day crossover, n = 12) improved HOMA2 insulin resistance versus cellulose (p = 0.001) and lowered circulating IL-8, distinguishing its anti-inflammatory and metabolomic footprint from native inulin.
   - **Butyrylated High-Amylose Maize Starch / HAMSB (PMID 26084032)**: Delivers bound butyrate to the distal colon. At 40 g/day (4-week crossover, n = 23), HAMSB prevented a 21% red-meat-induced increase in rectal O6MeG DNA adducts and raised stool SCFA excretion by over 20%. A later 2025 familial adenomatous polyposis crossover trial (PMID 40947861, n = 72 randomized) did not meet its primary ITT endpoint on global polyp counts (p = 0.218), noting a per-protocol trend for fewer small polyps (p = 0.051); evidence is strongest for DNA-adduct and SCFA biomarkers.

2. **Precision Prebiotic Fibers & Oligosaccharides (3)**
   - **1-Kestose (PMID 34578862)**: Shortest-chain fructooligosaccharide trisaccharide; 10 g/day for 12 weeks lowered fasting insulin (6.5 to 5.3 µU/mL) and expanded fecal *Bifidobacterium* relative abundance in obesity-prone adults.
   - **Chitin-Glucan (PMID 35614185)**: Insoluble fungal cell-wall fiber; 4.5 g/day for 3 weeks (n = 15 crossover) attenuated postprandial triglyceridemia and glycemia (in high-H2 producers) and shifted gut taxa, complementing earlier oxidized LDL trial evidence (PMID 22948945).
   - **Carrot Rhamnogalacturonan-I / cRG-I (PMID 38593705)**: Low-dose pectic polysaccharide (0.3–1.5 g/day, N = 146 randomized) expanded *B. adolescentis* and *B. longum* and reduced microbiota heterogeneity before rhinovirus challenge, building on prior antiviral innate immunity RCT data (PMID 34959949).

3. **Targeted Live Probiotic Strains (3)**
   - **Bifidobacterium breve MCC1274 (PMID 35570493)**: Aging-brain focus; 24-week RCT in 130 older adults (65–88 y) with suspected MCI improved ADAS-Jcog orientation and helped suppress VSRAD MRI brain atrophy progression, consistent with an earlier MCI RCT (PMID 32623402).
   - **Bacillus subtilis C-3102 (PMID 30370192)**: Spore-forming strain targeting postmenopausal bone loss; 24 weeks in 76 women raised total hip BMD (+2.53% vs +0.83%, p = 0.043) and lowered urinary NTx resorption marker at week 12.
   - **Limosilactobacillus reuteri NCIMB 30242 (PMID 22990854)**: Distinct bile-salt-hydrolase-active strain (unrelated to inactivated DSM 17648); 9-week multicenter RCT (n = 127) reduced LDL-C (−11.64%), apoB-100 (−8.41%), hs-CRP (−1.05 mg/L), and plant sterol absorption while raising deconjugated bile acids.

4. **Heat-Treated / Heat-Killed Postbiotics (3)**
   - **Heat-Treated Lactiplantibacillus plantarum OLL2712 (PMID 36296983)**: Powdered postbiotic tested in older adults >65 y (n = 78 completers) improved composite and visual memory and reduced inflammatory-associated genera; corroborated by a 2024 prediabetes yogurt RCT lowering HbA1c versus control yogurt (PMID 38454743, n = 148).
   - **Heat-Treated Bifidobacterium longum CECT 7347 (PMID 38630015)**: Three-arm IBS-D RCT (n = 200) showed comparable large symptom reductions for heat-treated HT-ES1 and live ES1 versus placebo (p < 0.0001), alongside quality-of-life and anxiety improvements.
   - **Heat-Killed Pediococcus pentosaceus LP28 (PMID 26956126)**: 12-week RCT (n = 62 overweight adults) demonstrated significant reductions in BMI, body fat percentage, body fat mass, and waist circumference with the heat-killed postbiotic versus placebo.

5. **Fermented-Food Bioactive (1)**
   - **Fermented Papaya Preparation (PMID 22330753)**: 14-week RCT (6 g/day) in neo-diabetic adults lowered CRP, LDL/HDL ratio, and uric acid; supported by a small elderly trial (PMID 16706649, n = 12, 9 g/day for 4 weeks) showing protection against erythrocyte oxidative damage.

### Evidence Caveats & Prioritization
Several trials are modest in sample size (n = 12–23 crossovers for IPE, HAMSB, and chitin-glucan) or population-specific (Japanese cohorts for MCC1274, C-3102, OLL2712, LP28; neo-diabetic cohort for FPP). Prioritize MCC1274, C-3102, NCIMB 30242, OLL2712, and CECT 7347 for immediate atlas curation given larger RCT samples and direct aging endpoints.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Inulin-Propionate Ester",
      "pmid": "30971437",
      "rationale": "In a 42-day double-blind randomized crossover trial in 12 overweight or obese non-diabetic adults, 20 g/day of inulin-propionate ester improved HOMA2 insulin resistance compared with cellulose (1.23 ± 0.17 vs 1.59 ± 0.17, p = 0.001)."
    },
    {
      "name": "Butyrylated High-Amylose Maize Starch (HAMSB)",
      "pmid": "26084032",
      "rationale": "In a 4-week randomized crossover trial in 23 healthy adults, adding 40 g/day of butyrylated high-amylose maize starch to a high-red-meat diet prevented the 21% rise in rectal O6-methyl-2-deoxyguanosine DNA adducts and reduced epithelial"
    },
    {
      "name": "1-Kestose",
      "pmid": "34578862",
      "rationale": "In a 12-week randomized clinical intervention in obesity-prone adults, 10 g/day of the short-chain prebiotic trisaccharide 1-kestose significantly reduced fasting serum insulin from 6.5 to 5.3 µU/mL while placebo showed no change."
    },
    {
      "name": "Chitin-Glucan",
      "pmid": "35614185",
      "rationale": "In a double-blind randomized crossover trial of 15 adults at cardiometabolic risk, 4.5 g/day of insoluble fungal chitin-glucan for 3 weeks raised exhaled hydrogen and lowered postprandial triglyceridemia and glycemia (with glycemic"
    },
    {
      "name": "Carrot Rhamnogalacturonan-I (cRG-I)",
      "pmid": "38593705",
      "rationale": "In a randomized double-blind placebo-controlled trial in healthy adults (placebo n = 46, 0.3 g/day n = 49, 1.5 g/day n = 51 for 8 weeks), carrot-derived rhamnogalacturonan-I significantly increased Bifidobacterium spp. (mainly B."
    },
    {
      "name": "Bifidobacterium breve MCC1274",
      "pmid": "35570493",
      "rationale": "In a 24-week double-blind RCT of 130 older adults (65–88 years) with suspected mild cognitive impairment (115 analyzed), 2 × 10^10 CFU/day of B. breve MCC1274 improved the ADAS-Jcog orientation subscale versus placebo."
    },
    {
      "name": "Bacillus subtilis C-3102",
      "pmid": "30370192",
      "rationale": "In a 24-week double-blind placebo-controlled trial in 76 healthy postmenopausal Japanese women, spore-forming B. subtilis C-3102 significantly increased total hip bone mineral density versus placebo (2.53 ± 0.52% vs 0.83 ± 0.63%, p ="
    },
    {
      "name": "Limosilactobacillus reuteri NCIMB 30242",
      "pmid": "22990854",
      "rationale": "In a 9-week multicenter double-blind RCT of 127 hypercholesterolemic adults, bile salt hydrolase-active L. reuteri NCIMB 30242 capsules lowered LDL-C by 11.64% (p < 0.001), apoB-100 by 8.41% (p = 0.002), and hs-CRP by 1.05 mg/L (p = 0.005)"
    },
    {
      "name": "Heat-Treated Lactiplantibacillus plantarum OLL2712",
      "pmid": "36296983",
      "rationale": "In a 12-week double-blind placebo-controlled trial in older adults over 65 years with declining memory (78 completers), powder containing heat-treated OLL2712 cells significantly improved composite memory (p = 0.044) and visual memory (p ="
    },
    {
      "name": "Heat-Treated Bifidobacterium longum CECT 7347",
      "pmid": "38630015",
      "rationale": "In a 12-week randomized double-blind placebo-controlled trial of 200 adults with diarrhea-predominant IBS, heat-treated postbiotic HT-ES1 reduced IBS-SSS severity by −177.60 (±79.32) versus −60.44 (±65.5) for placebo (p < 0.0001), matching"
    },
    {
      "name": "Heat-Killed Pediococcus pentosaceus LP28",
      "pmid": "26956126",
      "rationale": "In a 12-week three-arm double-blind RCT of 62 overweight adults (20–70 years, BMI 25–30 kg/m²), heat-killed LP28 significantly reduced BMI by 0.45 kg/m² (p = 0.035), body fat percentage by 1.11% (p = 0.002), body fat mass by 1.17 kg (p ="
    },
    {
      "name": "Fermented Papaya Preparation",
      "pmid": "22330753",
      "rationale": "In a 14-week randomized controlled trial in a multi-ethnic neo-diabetic population, 6 g/day of fermented papaya preparation significantly lowered C-reactive protein (p = 0.018), improved LDL/HDL ratio (p = 0.042), and improved uric acid"
    }
  ]
}
```