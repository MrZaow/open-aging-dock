<!-- task_key=atlas_expansion:otc:microbiome_postbiotics:w11 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Overview — Wave 11 (`microbiome_postbiotics`, OTC)

This expansion batch adds **12 novel, non-overlapping OTC candidates** spanning four sub-classes of the `microbiome_postbiotics` theme: **SCFA esters** (2), **heat-inactivated postbiotic strains** (5), **prebiotic fibers and sialylated HMOs** (4), and **fermented-food bioactives** (1). Every primary PMID below was retrieved and verified live via NCBI PubMed `esummary.fcgi` and `efetch.fcgi` as a human randomized controlled trial (RCT).

### Candidate Matrix

| Candidate | Sub-Class | Primary PMID | Design & Key Verified Human Signal |
| :--- | :--- | :--- | :--- |
| Butyrylated High-Amylose Maize Starch (HAMSB) | SCFA ester | 26084032 | Crossover RCT (n=23, 40 g/d, 4 wk); prevented +21% rectal O6MeG DNA adduct rise from high red meat and raised stool SCFA >20% |
| Inulin-Propionate Ester (IPE) | SCFA ester | 30098126 | Parallel RCT (n=18 NAFLD, 20 g/d, 42 d); IHCL did not differ vs inulin (P=0.082), though rose within inulin control only (P=0.012) |
| Heat-Inactivated Bifidobacterium bifidum MIMBb75 | Postbiotic | 32277872 | Multicenter RCT (n=443 IBS, 1×10^9 cells/d, 8 wk); composite endpoint 34% vs 19% (RR 1.7, p=0.0007) |
| Heat-Treated Bifidobacterium longum CECT 7347 (HT-ES1) | Postbiotic | 38630015 | 3-arm RCT (n=200 IBS-D, 12 wk); IBS-SSS change -177.60 vs -60.44 placebo (p<0.0001), matching live ES1 |
| Inactivated Limosilactobacillus reuteri DSM 17648 | Postbiotic | 39023173 | Multicenter RCT (H. pylori + FD, 200 mg bid); eradication 96.7% vs 86.0% (P=0.039) with fewer digestive adverse effects |
| Heat-Killed Lactiplantibacillus pentosus b240 | Postbiotic | 22947249 | 3-arm RCT (n=300 elderly, 280 completed, 20 wk); cold incidence 47.3%, 34.8%, 29.0% (P trend=0.012) |
| Heat-Killed Lactiplantibacillus plantarum TWK10 | Postbiotic | 37816697 | RCT (n=30 males, 6 wk); higher endurance time (p=0.0028), grip strength, and muscle weight (p=0.0275) |
| Chitin-Glucan (Aspergillus niger Fiber) | Prebiotic fiber | 22948945 | 4-arm RCT (n=130 borderline-high LDL-C, 6 wk); 4.5 g/d lowered oxidized LDL vs placebo (P=0.035) |
| 1-Kestose | Prebiotic trisaccharide | 36644995 | Pilot RCT (n=40 mild-to-moderate UC, 8 wk); clinical activity index 3.8 vs 5.6 (p=0.026); remission 55% vs 20% (p=0.048) |
| Yeast Mannan (Saccharomyces cerevisiae) | Prebiotic fiber | 38201970 | RCT (n=40 adults, 1.1 g/d, 4 wk); improved bowel habits and EEG non-REM stage 3 deep sleep duration |
| 6'-Sialyllactose (6'-SL) | Sialylated HMO | 34958861 | Triple-blind safety RCT (healthy adults, 6 g/d, 12 wk); no serious AEs or hepatic/renal lab shifts vs placebo |
| Fermented Papaya Preparation (FPP) | Fermented bioactive | 22330753 | RCT (neo-diabetic adults, 6 g/d, 14 wk); lower CRP (P=0.018), improved LDL/HDL (P=0.042) and uric acid (P=0.001) |

### Novelty & Non-Overlap Notes

- **Inulin-Propionate Ester (IPE)** is a covalent ester conjugate designed for targeted colonic propionate delivery, chemically and pharmacokinetically distinct from oral propionic acid salts (`Propionic Acid (Oral Propionate)`).
- **Yeast Mannan** is purified soluble cell-wall mannan evaluated for prebiotic *Bacteroides* modulation and EEG sleep architecture, distinct from dried whole-cell yeast fermentate (`EpiCor`).
- All five postbiotic strains are strain-specific non-viable preparations distinct from `JCM 5805` and `OLL2712` in the existing sample, and none duplicate core staples.

### Evidence Caveats for Downstream Grading

- **Neutral/early signals retained transparently**: IPE (`30098126`) missed between-group significance for liver fat change (P=0.082); HAMSB showed null polyp reduction in FAP in a newer crossover RCT (`40947861`, 40 g/d × 6 mo); 6'-SL human evidence is strongest for safety (`34958861`) while exercise performance RCT data (`42280386`, n=19) remain exploratory; FPP showed safety/feasibility but no inflammatory or metabolic shifts in healthy older adults aged ≥70 y (`29741201`, n=29 completers).
- **Secondary supporting RCTs verified**: Chitin-glucan microbiota/postprandial glycemia crossover (`35614185`, n=15) and 1-kestose prevention of vonoprazan-induced dysbiosis (`38149305`, n=32 analyzed) provide mechanistic corroboration for follow-up curation.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Butyrylated High-Amylose Maize Starch (HAMSB)",
      "pmid": "26084032",
      "rationale": "Colon-targeted butyrate-esterified resistant starch prevented a 21% red-meat-induced increase in rectal O6-methyl-2-deoxyguanosine DNA adducts (P<0.01) and lowered epithelial proliferation vs red meat alone (P<0.05) in a 4-week randomized"
    },
    {
      "name": "Inulin-Propionate Ester (IPE)",
      "pmid": "30098126",
      "rationale": "Covalent inulin-propionate ester conjugate engineered for targeted colonic propionate delivery, tested at 20 g/day vs inulin control for 42 days in an 18-adult NAFLD RCT."
    },
    {
      "name": "Heat-Inactivated Bifidobacterium bifidum MIMBb75",
      "pmid": "32277872",
      "rationale": "Non-viable heat-inactivated postbiotic strain (SYN-HI-001) tested at 1×10^9 cells/day for 8 weeks in a 20-center German double-blind placebo-controlled RCT (n=443 IBS patients)."
    },
    {
      "name": "Heat-Treated Bifidobacterium longum CECT 7347 (HT-ES1)",
      "pmid": "38630015",
      "rationale": "Whole-cell heat-treated postbiotic evaluated alongside live ES1 and placebo in a 12-week, 3-arm double-blind RCT (n=200 adults with IBS-D). Mean IBS-SSS declined by -177.60 (±79.32) with HT-ES1 vs -60.44 (±65.5) with placebo (p<0.0001),"
    },
    {
      "name": "Inactivated Limosilactobacillus reuteri DSM 17648",
      "pmid": "39023173",
      "rationale": "Non-viable postbiotic strain (Pylopass, 200 mg twice daily for 28 days) evaluated as an adjunct to 14-day triple eradication therapy in a multicenter double-blind placebo-controlled RCT in H."
    },
    {
      "name": "Heat-Killed Lactiplantibacillus pentosus b240",
      "pmid": "22947249",
      "rationale": "Immunoprotective heat-killed postbiotic evaluated in a 20-week, 3-arm double-blind placebo-controlled RCT in elderly adults (n=300 randomized, 280 completed; 2×10^9 or 2×10^10 cells/day)."
    },
    {
      "name": "Heat-Killed Lactiplantibacillus plantarum TWK10",
      "pmid": "37816697",
      "rationale": "Postbiotic form of L. plantarum TWK10 tested for 6 weeks in a double-blind placebo-controlled RCT (n=30 healthy males aged 20–40). Compared with control, TWK10-HK significantly increased exercise endurance time (p=0.0028), bilateral grip"
    },
    {
      "name": "Chitin-Glucan (Aspergillus niger Fiber)",
      "pmid": "22948945",
      "rationale": "Insoluble fungal mycelium-derived prebiotic fiber tested in a 6-week double-blind placebo-controlled RCT (n=130 non-diabetic adults with fasting LDL-C 3.37–4.92 mmol/L)."
    },
    {
      "name": "1-Kestose",
      "pmid": "36644995",
      "rationale": "Smallest pure fructooligosaccharide trisaccharide prebiotic evaluated for 8 weeks as adjunct therapy in a double-blind placebo-controlled pilot RCT (n=40 adults with mild-to-moderate ulcerative colitis)."
    },
    {
      "name": "Yeast Mannan (Saccharomyces cerevisiae)",
      "pmid": "38201970",
      "rationale": "Purified soluble yeast cell-wall mannan prebiotic (distinct from whole-cell yeast fermentates) evaluated at 1.1 g/day for 4 weeks in a double-blind placebo-controlled RCT (n=40 healthy adults aged 22–64)."
    },
    {
      "name": "6'-Sialyllactose (6'-SL)",
      "pmid": "34958861",
      "rationale": "Sialylated human milk oligosaccharide (HMO) prebiotic assessed in a 12-week randomized triple-blind placebo-controlled safety trial in healthy adults (3 g twice daily vs maltodextrin)."
    },
    {
      "name": "Fermented Papaya Preparation (FPP)",
      "pmid": "22330753",
      "rationale": "Yeast-fermented papaya bioactive evaluated at 6 g/day for 14 weeks in a randomized clinical trial in a multi-ethnic neo-diabetic population. Compared with control, FPP significantly reduced C-reactive protein (P=0.018) and improved LDL/HDL"
    }
  ]
}
```