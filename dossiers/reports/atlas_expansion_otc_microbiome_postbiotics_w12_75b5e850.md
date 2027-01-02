<!-- task_key=atlas_expansion:otc:microbiome_postbiotics:w12 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 12 Expansion: Microbiome, Postbiotics, SCFA Esters & Prebiotics

Twelve novel OTC candidates were selected across all five pillars of `microbiome_postbiotics` — SCFA esters (2), precision prebiotic fibers (3), fermented-food bioactives (2), heat-killed postbiotics/paraprobiotics (3), and strain-specific probiotics (2) — avoiding core staples and all items in the provided `existing_sample` (including `JCM 5805`, `OLL2712`, `b240`, `HA4597`, `BGN4/BORI`, `PreforPro`, `D-Tagatose`, `IPP/VPP`, `Compound K`, and `SE5-OH`). Every PMID below was verified live via NCBI PubMed `esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` XML abstracts.

### Summary Table

| # | Candidate | Sub-Class | Key Aging / Health Signal | Verified PMID |
|---|-----------|-----------|---------------------------|---------------|
| 1 | Inulin-Propionate Ester | SCFA Ester | Lower weight gain, visceral/liver fat & preserved insulin sensitivity (24 wk) | 25500202 |
| 2 | Acetylated and Butyrylated High-Amylose Maize Starch | SCFA Ester | Higher fecal/serum SCFAs & lower exercise-induced gut barrier injury | 42581384 |
| 3 | Carrot Rhamnogalacturonan-I (cRG-I) | Prebiotic Fiber | Faster antiviral interferon response; -20% severity, -25% duration (RV16) | 34959949 |
| 4 | 1-Kestose | Prebiotic Fiber | Prevented vonoprazan-induced dysbiosis & alpha-diversity loss (8 wk) | 38149305 |
| 5 | Coffee Mannooligosaccharides (MOS) | Prebiotic Fiber | Greater weight & MRI visceral fat loss in overweight men (12 wk) | 21938072 |
| 6 | Fermented Rice Bran Arabinoxylan (MGN-3) | Fermented Bioactive | Lower influenza-like illness (5.0% vs 22.5%) & higher NK activity (>55 y) | 34836388 |
| 7 | Poly-Gamma-Glutamic Acid (γ-PGA) | Fermented Bioactive | Higher intestinal calcium absorption (39.1% vs 34.6%) in postmenopausal women | 18187428 |
| 8 | Heat-Killed *Lactiplantibacillus plantarum* L-137 | Postbiotic | Improved AST/ALT, PBMC proliferation, & transient lipids/leukocytes (12 wk) | 31620886 |
| 9 | Heat-Killed *Lacticaseibacillus paracasei* MCC1849 | Postbiotic | Higher pDC CD86 & TLR9-stimulated IFN-α/-β/-γ expression (4 wk) | 38257109 |
| 10 | *Bifidobacterium animalis* subsp. *lactis* CECT 8145 | Probiotic / Postbiotic | Lower waist, visceral fat, DBP & HOMA (heat-killed); higher *Akkermansia* | 30262813 |
| 11 | *Bifidobacterium breve* A1 (MCC1274) | Probiotic Strain | Improved ADAS-Jcog orientation & attenuated VSRAD brain atrophy in MCI | 35570493 |
| 12 | *Limosilactobacillus reuteri* NCIMB 30242 | Probiotic Strain | -11.64% LDL-C, -8.41% apoB-100, -1.05 mg/L hs-CRP & lower plant sterols | 22990854 |

### Key Evidence Nuances & Limitations

- **Targeted SCFA delivery** (`25500202`, `42581384`) bypasses proximal absorption of oral free SCFAs; notably, HAMS-A/B protected intestinal barrier integrity in healthy active men without sparing muscle glycogen or improving 5 km time-trial performance.
- **Subgroup and endpoint limits**: Coffee MOS (`21938072`) enhanced adipose loss in men only; CECT 8145 (`30262813`) adiposity changes remained significant only in women upon sex-stratified analysis; *B. breve* A1 (`35570493`) improved selected cognitive subscales rather than global scores; 1-kestose (`38149305`) preserved diversity without shifting fecal SCFAs.
- **Translation priority**: Highest direct aging relevance lies with *B. breve* A1 (MCI/brain atrophy), MGN-3 (older-adult innate immunity), γ-PGA (postmenopausal calcium absorption), Inulin-Propionate Ester (visceral/hepatic adiposity), and NCIMB 30242 (atherogenic lipids and hs-CRP).
- **No repository files were modified**; all citations come strictly from verified NCBI E-utilities responses.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Inulin-Propionate Ester",
      "pmid": "25500202",
      "rationale": "In a 24-week randomized controlled trial of 60 overweight adults, 10 g/day targeted colonic propionate delivery via inulin-propionate ester significantly reduced weight gain, intra-abdominal adipose tissue, and intrahepatocellular lipid"
    },
    {
      "name": "Acetylated and Butyrylated High-Amylose Maize Starch",
      "pmid": "42581384",
      "rationale": "In a double-blind crossover RCT in 12 active men, 7 days of colon-targeted SCFA esterified starch (HAMS-A/B) raised fecal and serum SCFAs and lowered multiple markers of intestinal barrier damage and permeability during 90 minutes of"
    },
    {
      "name": "Carrot Rhamnogalacturonan-I (cRG-I)",
      "pmid": "34959949",
      "rationale": "In an RCT of 177 healthy adults (18–65 y) undergoing rhinovirus strain 16 challenge, carrot-derived RG-I (0.3 or 1.5 g/day) accelerated local innate immune and antiviral responses."
    },
    {
      "name": "1-Kestose",
      "pmid": "38149305",
      "rationale": "In an 8-week double-blind placebo-controlled pilot RCT (40 enrolled, 16/group analyzed) of patients taking the acid blocker vonoprazan, 10 g/day of the short-chain prebiotic 1-kestose prevented the significant Simpson alpha-diversity drop"
    },
    {
      "name": "Coffee Mannooligosaccharides (MOS)",
      "pmid": "21938072",
      "rationale": "In a 12-week double-blind RCT of 60 overweight adults (54 completers) on a weight-loss diet, 4 g/day coffee-derived MOS produced greater weight loss (-6.0% vs -2.3%, p<0.05) and greater MRI-measured total, subcutaneous, and visceral"
    },
    {
      "name": "Fermented Rice Bran Arabinoxylan (MGN-3)",
      "pmid": "34836388",
      "rationale": "In a 3-month double-blind RCT of 80 healthy older adults over 55 years old, 500 mg/day Biobran/MGN-3 lowered influenza-like illness incidence to 5.0% (0.57/1,000 person-days) versus 22.5% (2.95/1,000 person-days) with placebo."
    },
    {
      "name": "Poly-Gamma-Glutamic Acid (γ-PGA)",
      "pmid": "18187428",
      "rationale": "In a randomized crossover double-stable-isotope study of 24 healthy postmenopausal women, a single 60 mg dose of the natto-associated biopolymer poly-gamma-glutamic acid alongside 200 mg calcium carbonate raised intestinal calcium"
    },
    {
      "name": "Heat-Killed Lactiplantibacillus plantarum L-137",
      "pmid": "31620886",
      "rationale": "In a 12-week double-blind RCT of 100 overweight healthy adults (BMI 23.0–29.9), 10 mg/day heat-killed L-137 enhanced PBMC proliferation and yielded larger AST and ALT decreases over time than placebo, along with lower total cholesterol,"
    },
    {
      "name": "Heat-Killed Lacticaseibacillus paracasei MCC1849",
      "pmid": "38257109",
      "rationale": "In a 4-week double-blind RCT of 100 healthy adults (96 per-protocol), daily intake of 5×10^10 heat-killed MCC1849 cells significantly increased plasmacytoid dendritic cell CD86 expression and TLR9-stimulated PBMC IFN-alpha, IFN-beta, and"
    },
    {
      "name": "Bifidobacterium animalis subsp. lactis CECT 8145",
      "pmid": "30262813",
      "rationale": "In a 3-month double-blind RCT of 135 abdominally obese adults, 10^10 CFU/day heat-killed CECT 8145 significantly reduced waist circumference, waist-to-height ratio, Conicity index, visceral fat area, diastolic blood pressure, and HOMA"
    },
    {
      "name": "Bifidobacterium breve A1 (MCC1274)",
      "pmid": "35570493",
      "rationale": "In a 24-week double-blind RCT of 130 older adults (65–88 y, 115 FAS) with suspected mild cognitive impairment, 2×10^10 CFU/day B. breve MCC1274 improved the ADAS-Jcog orientation subscale (plus MMSE orientation/writing in baseline MMSE"
    },
    {
      "name": "Limosilactobacillus reuteri NCIMB 30242",
      "pmid": "22990854",
      "rationale": "In a 9-week multicenter double-blind RCT of 127 hypercholesterolemic completers, bile salt hydrolase-active L. reuteri NCIMB 30242 reduced LDL-C by 11.64%, total cholesterol by 9.14%, non-HDL-C by 11.30%, apoB-100 by 8.41%, hs-CRP by 1.05"
    }
  ]
}
```