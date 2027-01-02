<!-- task_key=atlas_expansion:otc:microbiome_postbiotics:w17 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 17 Expansion Overview — Microbiome & Postbiotics (OTC)

All 12 candidates are novel OTC supplements or distinct targeted-delivery forms spanning every sub-category of `microbiome_postbiotics`, with zero overlap against `existing_sample` (notably distinguishing Inulin-Propionate Ester from free Sodium Propionate, and distinct probiotic/postbiotic strains from `SBT2786`, `H61`, `BPL1 HT`, and `K8`) or core staples. All 12 primary PMIDs plus 2 supporting human-trial PMIDs (`37150125`, `38454743`) were live-verified via NCBI E-utilities (`esummary.fcgi` and `efetch.fcgi`).

| Sub-theme | Candidate | Design & Population | Key Verified Readout | PMID |
| :--- | :--- | :--- | :--- | :--- |
| SCFA ester | Inulin-Propionate Ester (IPE) | 42-d DB crossover RCT (n=12, overweight/obese) | Lower HOMA2-IR vs cellulose (p=0.001) & lower IL-8 | 30971437 |
| SCFA ester | Acetylated & Butyrylated Maize Starch (HAMS-A/B) | 7-d DB crossover RCT (n=12 active men) | Higher fecal/serum SCFAs; lower gut-barrier damage markers | 42581384 |
| Prebiotic fiber | Carrot Rhamnogalacturonan-I (cRG-I) | 4-wk DB RCT, NCT06081972 (n=54, 18–70 y) | Higher *Bifidobacterium*, isobutyric acid, myeloid DC CD86/HLA-DR | 41011488 |
| Prebiotic fiber | 1-Kestose | 8-wk DB pilot RCT (n=40 enrolled, 16/arm) | Prevented vonoprazan Simpson diversity loss & *Streptococcus* rise | 38149305 |
| Prebiotic fiber | Coffee Mannooligosaccharides (MOS) | 12-wk DB RCT (n=60, 54 completed) | Greater weight & MRI visceral fat loss in men only | 21938072 |
| Postbiotic | Heat-Treated *L. paracasei* PS23 | 12-wk DB RCT (n=119, 100 completed, 65–85 y) | Improved lower-limb strength; ↓CRP/IL-6, ↑IL-10 & testosterone | 39940321 |
| Postbiotic | Heat-Killed *L. plantarum* L-137 | 12-wk DB RCT, UMIN000055687 (n=121 women) | Favored sCD14 (p=0.020) & LDH (p=0.010); overall symptoms null | 43030268 |
| Postbiotic | Heat-Killed *L. pentosus* b240 | 20-wk 3-arm DB RCT (n=300, 280 completed) | Cold incidence 47.3% vs 34.8% vs 29.0% (P trend=0.012) | 22947249 |
| Postbiotic | Heat-Treated *L. plantarum* OLL2712 | 12-wk DB RCT (n=78 analyzed, >65 y) | ↑Composite (p=0.044) & visual memory (p=0.021) | 36296983 |
| Probiotic strain | *Hafnia alvei* HA4597 | 12-wk multicenter DB RCT (n=236) | ≥3% weight loss 54.9% vs 41.4% (p=0.048); ↑fullness | 34205871 |
| Probiotic blend | *B. bifidum* BGN4 & *B. longum* BORI | 12-wk multicenter DB RCT (n=63, ≥65 y) | ↑Mental flexibility, ↓stress, ↑serum BDNF (p<0.05) | 32300799 |
| Fermented bioactive | Theabrownin (Black Tea Polymer) | 12-wk self-controlled clinical trial (HUA) | Decreased serum uric acid without adverse effects | 39743074 |

### Supporting Verified Human Data
- **BGN4 & BORI** (`37150125`, *Clin Nutr* 2023): Secondary metabolomics from the same 63-elder RCT showed a 1.91-fold increase in microbiota-derived indole-3-propionic acid (IPA, p<0.05), positively correlated with serum BDNF (r=0.28, p<0.05).
- **OLL2712** (`38454743`, *Diabetes Obes Metab* 2024): 12-week yogurt RCT in adults with prediabetes (n=148) reported significantly lower HbA1c versus placebo at weeks 12 (p=0.014) and 16 (p=0.006).

### Evidence Caveats & Limitations
- **Small crossover/pilot cohorts**: IPE (`30971437`, n=12), HAMS-A/B (`42581384`, n=12, null glycogen/time-trial endpoints), and 1-kestose (`38149305`, 16/group analyzed) require larger replication cohorts.
- **Population/sex specificity**: Coffee MOS (`21938072`) reduced adipose compartments only in men; HK L-137 (`43030268`) showed no overall symptom-score differences (hot-flash/sleep-maintenance signals limited to the higher negative-mood subgroup); HT-PS23 (`39940321`) improved strength without increasing muscle mass.
- **Trial design caveat**: Theabrownin (`39743074`) relies on an uncontrolled self-controlled clinical trial without reported sample size or p-values in the abstract, warranting randomized placebo-controlled confirmation.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Inulin-Propionate Ester (IPE)",
      "pmid": "30971437",
      "rationale": "In a 42-day double-blind crossover RCT in 12 non-diabetic adults with overweight/obesity, 20 g/day IPE improved HOMA2 insulin resistance vs cellulose (1.23±0.17 vs 1.59±0.17, p=0.001) and lowered pro-inflammatory IL-8."
    },
    {
      "name": "Acetylated & Butyrylated Maize Starch (HAMS-A/B)",
      "pmid": "42581384",
      "rationale": "In a 7-day double-blind crossover RCT in 12 active men (18–30 y), this colon-targeted SCFA-ester starch increased fecal and serum SCFAs and lowered markers of intestinal barrier damage and permeability during 90-minute endurance exercise"
    },
    {
      "name": "Carrot Rhamnogalacturonan-I (cRG-I)",
      "pmid": "41011488",
      "rationale": "In a 4-week double-blind placebo-controlled RCT (NCT06081972) in 54 healthy adults aged 18–70, 500 mg/day carrot-derived pectic polysaccharide increased fecal Bifidobacterium counts (peaking at week 3) and isobutyric acid."
    },
    {
      "name": "1-Kestose",
      "pmid": "38149305",
      "rationale": "In an 8-week double-blind placebo-controlled pilot RCT (40 enrolled, 16 per group analyzed), 10 g/day of this shortest-chain fructan trisaccharide prevented vonoprazan-induced alpha-diversity loss (Simpson index) and significant"
    },
    {
      "name": "Coffee Mannooligosaccharides (MOS)",
      "pmid": "21938072",
      "rationale": "In a 12-week double-blind placebo-controlled weight-loss RCT (60 enrolled, 54 completed), 4 g/day coffee-derived MOS enhanced weight loss (-6.0±0.6% vs -2.3±0.5%, p<0.05) and MRI-measured total, subcutaneous, and visceral adipose tissue"
    },
    {
      "name": "Heat-Treated Lacticaseibacillus paracasei PS23",
      "pmid": "39940321",
      "rationale": "In a 12-week double-blind RCT in older adults aged 65–85 (119 recruited, 100 completed), 2×10^10 heat-treated cells/day improved lower-limb muscle strength and endurance vs placebo without altering muscle mass."
    },
    {
      "name": "Heat-Killed Lactiplantibacillus plantarum L-137",
      "pmid": "43030268",
      "rationale": "In a 12-week double-blind placebo-controlled RCT (UMIN000055687) in 121 stressed women aged 45–69 (119 completed), 10 mg/day HK L-137 produced favorable changes in gut-barrier-related biomarkers sCD14 (p=0.020) and LDH (p=0.010) vs"
    },
    {
      "name": "Heat-Killed Lactiplantibacillus pentosus b240",
      "pmid": "22947249",
      "rationale": "In a 20-week three-arm double-blind placebo-controlled RCT in 300 elderly adults (280 completed), daily 2×10^9 or 2×10^10 heat-killed cells dose-dependently lowered accumulated common cold incidence (47.3% placebo, 34.8% low-dose, 29.0%"
    },
    {
      "name": "Heat-Treated Lactiplantibacillus plantarum OLL2712",
      "pmid": "36296983",
      "rationale": "In a 12-week double-blind placebo-controlled RCT in older adults >65 years with declining memory (78 analyzed), heat-treated OLL2712 significantly improved composite memory (p=0.044) and visual memory (p=0.021) after adjusting for nutrient"
    },
    {
      "name": "Hafnia alvei HA4597",
      "pmid": "34205871",
      "rationale": "In a 12-week multicenter double-blind placebo-controlled RCT in 236 overweight adults on a -20% hypocaloric diet, 100 billion CFU/day of this ClpB-producing commensal strain raised the share achieving ≥3% weight loss (54.9% vs 41.4%,"
    },
    {
      "name": "Bifidobacterium bifidum BGN4 & B. longum BORI",
      "pmid": "32300799",
      "rationale": "In a 12-week multicenter double-blind placebo-controlled RCT in 63 healthy community-dwelling older adults (≥65 years), this dual-strain probiotic reduced inflammation-causing gut bacteria and improved mental flexibility and stress scores"
    },
    {
      "name": "Theabrownin (Black Tea Fermented Polymer)",
      "pmid": "39743074",
      "rationale": "A water-soluble macromolecular pigment unique to fermented tea (distinct from catechins), theabrownin lowered serum uric acid in hyperuricemia mice via xanthine oxidase inhibition and renal uric acid transporter modulation."
    }
  ]
}
```