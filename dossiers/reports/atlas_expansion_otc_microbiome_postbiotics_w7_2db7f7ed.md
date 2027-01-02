<!-- task_key=atlas_expansion:otc:microbiome_postbiotics:w7 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Portfolio Overview (`atlas_expansion:otc:microbiome_postbiotics:w7`)

Twelve genuinely novel OTC aging and health candidates were selected to expand `microbiome_postbiotics` beyond existing atlas staples (e.g., `Polydextrose (Litesse)`, `Kimchi`, `BB-12`, `HN001`, `NCFM`, `R0052 + R0175`, `S. boulardii CNCM I-745`). All 12 PMIDs were live-verified via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and full XML abstracts via `efetch.fcgi`).

### Coverage by Sub-Category

- **Colon-Targeted SCFA Esters (2):** `Inulin-Propionate Ester` (PMID 30971437, *Gut* 2019) selectively delivers propionate to the colon and improved HOMA2 insulin resistance and IL-8 over 42 days. `Acetylated and Butyrylated High-Amylose Maize Starch` (PMID 42581384, *J Physiol* 2026) elevated fecal/serum SCFAs and attenuated exercise-induced intestinal barrier injury.
- **Prebiotic Fibers (2):** `Soluble Corn Fiber` (PMID 41825740, *J Nutr* 2026) improved attentional inhibition reaction times and enriched *Parabacteroides* (~4-fold) in adults aged 45–75. `Chitin-Glucan` (PMID 22948945, *Eur J Clin Nutr* 2013) lowered oxidized LDL at 4.5 g/day in 130 adults with elevated LDL-C.
- **Postbiotics / Heat-Killed Paraprobiotics (2):** `Heat-Killed Bifidobacterium lactis CECT 8145` (PMID 30262813, *Int J Obes* 2019) outperformed placebo on waist circumference, visceral fat area, diastolic BP, and HOMA index (n=135). `Heat-Killed Lacticaseibacillus paracasei MCC1849` (PMID 38257109, *Nutrients* 2024) upregulated pDC CD86 and TLR9-induced IFN-alpha/beta/gamma expression (n=100).
- **Specific Probiotic Strains (3):** `Bifidobacterium breve A1 (MCC1274)` (PMID 35570493, *J Alzheimers Dis* 2022) improved orientation subscales and tended to slow MRI brain atrophy in older adults with suspected MCI. `Limosilactobacillus reuteri NCIMB 30242` (PMID 23609838, *J Clin Endocrinol Metab* 2013) raised serum 25(OH)D in hypercholesterolemic adults. `Clostridium butyricum CBM 588` (PMID 41425719, *Oncol Res* 2025) lowered colorectal adenoma recurrence in per-protocol analysis of a 2-year crossover trial (n=398).
- **Fermented-Food Bioactives (3):** `Lactotripeptides (IPP and VPP)` (PMID 26536628, *PLoS One* 2015) lowered systolic BP by -5.63 mmHg across 18 RCTs (n=1,194). `Poly-gamma-glutamic Acid (Gamma-PGA)` (PMID 32784412, *Nutrients* 2020) blunted early postprandial glucose and insulin spikes in natto crossover testing. `Rice Bran Arabinoxylan Compound (MGN-3)` (PMID 34836388, *Nutrients* 2021) reduced influenza-like illness incidence and enhanced NK activity in adults >55 years.

### Key Methodological Caveats & Exclusions

- Several candidates carry important evidentiary limits: PMID 23609838 is a post hoc biomarker analysis; PMID 41425719 was single-blind with non-significant ITT results (p=0.26) despite significant per-protocol effects (p<0.05); PMID 42581384 preserved gut barrier integrity in young men without sparing muscle glycogen or aiding aerobic performance; PMID 30971437 showed no HOMA2 difference between IPE and inulin (p=0.272); PMID 34836388 assessed NK activity in a small subset (n=6/arm).
- Candidates excluded after abstract inspection include `Alpha-Cyclodextrin` (null 6-month cholesterol RCT in *JAMA Netw Open*, PMID 33201232) and `Fermented Papaya Preparation` (null inflammatory effects in older adults, PMID 29741201). Additional verified reserves retained outside this 12-item wave include `Arabinoxylan-Oligosaccharides` (PMID 31983281), `Resistant Dextrin (Nutriose)` (PMID 40167751), and `Heat-Killed Lactococcus lactis JCM 5805` (PMID 37049594).

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Inulin-Propionate Ester",
      "pmid": "30971437",
      "rationale": "Colon-targeted SCFA ester delivering propionate; in a 42-day double-blind crossover RCT (n=12 adults with overweight/obesity, 20 g/day), it improved HOMA2 insulin resistance (1.23 vs 1.59, p=0.001) and lowered IL-8 versus cellulose, though"
    },
    {
      "name": "Acetylated and Butyrylated High-Amylose Maize Starch",
      "pmid": "42581384",
      "rationale": "SCFA-esterified resistant starch (HAMS-A/B) engineered for colonic acetate and butyrate delivery; in a 7-day crossover RCT (n=12 active men), it increased fecal and serum SCFAs and lowered markers of intestinal barrier damage/permeability"
    },
    {
      "name": "Soluble Corn Fiber",
      "pmid": "41825740",
      "rationale": "Prebiotic resistant oligosaccharide fiber; in a 4-week crossover RCT (n=42 healthy adults aged 45–75 y, 18 g/day), it improved flanker attentional-inhibition reaction times (congruent FDR P=0.01"
    },
    {
      "name": "Chitin-Glucan",
      "pmid": "22948945",
      "rationale": "Insoluble fungal cell-wall prebiotic fiber derived from Aspergillus niger; in a 6-week multicenter RCT (n=130 adults with borderline-to-high LDL-C), 4.5 g/day significantly reduced oxidized LDL versus placebo (P=0.035), while 1.5 g/day"
    },
    {
      "name": "Heat-Killed Bifidobacterium lactis CECT 8145",
      "pmid": "30262813",
      "rationale": "Postbiotic (HT-BPL1) form of B. animalis subsp. lactis CECT 8145; in a 3-month RCT (n=135 abdominally obese adults, 10^10 CFU/day), heat-killed cells significantly reduced waist circumference, visceral fat area, diastolic BP, and HOMA"
    },
    {
      "name": "Heat-Killed Lacticaseibacillus paracasei MCC1849",
      "pmid": "38257109",
      "rationale": "Non-viable paraprobiotic strain (LAC-Shield); in a 4-week double-blind RCT (n=100 healthy adults; per-protocol n=96, 5x10^10 cells/day), it significantly elevated CD86 expression on plasmacytoid dendritic cells and TLR9-stimulated"
    },
    {
      "name": "Bifidobacterium breve A1 (MCC1274)",
      "pmid": "35570493",
      "rationale": "Specific probiotic strain targeting cognitive aging; in a 24-week double-blind RCT (n=130 adults aged 65–88 y with suspected MCI, 2x10^10 CFU/day), it improved ADAS-Jcog orientation versus placebo and tended to suppress VSRAD MRI brain"
    },
    {
      "name": "Limosilactobacillus reuteri NCIMB 30242",
      "pmid": "23609838",
      "rationale": "Bile salt hydrolase-active probiotic strain; in a post hoc analysis of a 9-week multicenter double-blind RCT (n=127 hypercholesterolemic adults), it raised serum 25-hydroxyvitamin D by 14.9 nmol/L (+25.5%"
    },
    {
      "name": "Clostridium butyricum CBM 588",
      "pmid": "41425719",
      "rationale": "Butyrate-producing probiotic sporeformer; in a 2-year single-blind crossover RCT (n=398 adults with prior colorectal adenomatous polyps), first-year ITT differences were non-significant (p=0.26), whereas per-protocol analysis showed"
    },
    {
      "name": "Lactotripeptides (IPP and VPP)",
      "pmid": "26536628",
      "rationale": "Fermented-milk casein-derived tripeptides (isoleucine-proline-proline and valine-proline-proline); in a meta-analysis of 18 RCTs (n=1,194 Japanese subjects), IPP/VPP reduced office systolic BP by -5.63 mmHg (95% CI -6.87 to -4.39,"
    },
    {
      "name": "Poly-gamma-glutamic Acid (Gamma-PGA)",
      "pmid": "32784412",
      "rationale": "Fermented-soybean (natto) biopolymer; in a randomized crossover meal-loading trial (n=36 adults, 29 men and 7 postmenopausal women), high gamma-PGA natto (439.6 mg vs 57.6 mg) suppressed early postprandial blood glucose IAUC (0–30 min"
    },
    {
      "name": "Rice Bran Arabinoxylan Compound (MGN-3)",
      "pmid": "34836388",
      "rationale": "Shiitake-enzyme-modified rice bran arabinoxylan bioactive (BioBran); in a 3-month pilot RCT (n=80 adults >55 y, 500 mg/day), WHO-defined influenza-like illness incidence fell to 5.0% versus 22.5% on placebo (0.57 vs 2.95 per 1,000"
    }
  ]
}
```