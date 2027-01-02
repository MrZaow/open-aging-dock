<!-- task_key=atlas_expansion:otc:microbiome_postbiotics:w10 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave-10 Discovery Summary (`microbiome_postbiotics` — `otc`)

All 12 candidates were selected to expand coverage across all five sub-pillars of `microbiome_postbiotics` while avoiding overlap with the 40-item `existing_sample` (e.g., `LC-Plasma`, `HT-ES1`, `L. fermentum ME-3`, `1-Kestose`, `3'-SL`, `Alpha-Cyclodextrin`, `Fermented Red Ginseng`) and common earlier-wave staples (inulin, FOS/GOS/XOS, tributyrin, sodium butyrate, *Akkermansia*, urolithin A, nattokinase, EpiCor, standard *L. rhamnosus* GG / *B. lactis* HN019 / *S. boulardii* strains). Every PMID was live-verified via NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, and full-abstract `efetch.fcgi`).

#### Coverage by Pillar
- **Postbiotics (3 candidates):** *B. bifidum* HI-MIMBb75 (PMID 32277872; multicenter DB-PC RCT, n=443, IBS composite endpoint), *L. pentosus* b240 (PMID 22947249; elderly DB-PC RCT, n=300, common cold incidence), and *L. plantarum* TWK10 heat-killed (PMID 37816697; DB-PC RCT, n=30, endurance, grip strength, and muscle weight).
- **Prebiotic Fibers & Precision Modulators (3 candidates):** Carrot Rhamnogalacturonan-I / cRG-I (PMID 34959949; RV16 challenge RCT, n=177, antiviral interferon signaling and symptom reduction, supported by gut microbiota data in PMID 38593705), D-Tagatose (PMID 41985675; 2026 *AJCN* systematic review and meta-analysis covering 8 tagatose RCTs), and Bacteriophage Cocktail PreforPro (PMID 32824480; PHAGE-2 RCT, n=68, enhancing probiotic GI inflammation and SCFA-taxa effects).
- **Targeted Colonic SCFA Esters (1 candidate):** Inulin-Propionate Ester / IPE (PMID 30971437; *Gut* 2019 crossover RCT, n=12, HOMA2 insulin resistance and IL-8).
- **Specific Probiotic Strains (3 candidates):** *Hafnia alvei* HA4597 (PMID 34205871; multicenter RCT, n=236, ClpB satiety pathway and weight loss), *Limosilactobacillus reuteri* NCIMB 30242 (PMID 22990854; multicenter RCT, n=127, LDL-C, apoB-100, hs-CRP, and sterol absorption), and *Bifidobacterium bifidum* BGN4 & *B. longum* BORI (PMID 32300799; elderly multicenter RCT, n=63, mental flexibility, stress, and serum BDNF).
- **Fermented-Food Bioactives (2 candidates):** Fermented-Milk Lactotripeptides IPP/VPP (PMID 23566677; meta-analysis of 24 studies / 1,919 participants, modest BP lowering) and Poly-Gamma-Glutamic Acid / Gamma-PGA (PMID 31220105; multicenter phase II RCT, n=195, mucosal/CIN 1 regression and HPV clearance).

#### Evidence Quality & Practical Caveats
- **Commercial vs clinical-grade availability:** IPE (PMID 30971437) is primarily a clinical/functional-food research ester rather than a ubiquitous standalone retail capsule, and Gamma-PGA's strongest modern oral RCT (PMID 31220105) targeted CIN 1 / high-risk HPV rather than healthy-aging endpoints; note these scope distinctions during downstream atlas scoring.
- **Combination vs single-strain design:** PMID 32300799 evaluated BGN4 co-administered with *B. longum* BORI, and PMID 32824480 evaluated PreforPro paired with *B. animalis* subsp. *lactis* BL04; effects should not be attributed solely to an isolated component without strain- or monotherapy-specific trials.
- **Effect sizes & heterogeneity:** IPP/VPP office BP reductions are modest (-1.66/-0.76 mmHg), and D-tagatose showed moderate certainty for postprandial glucose/insulin and HbA1c (-0.25) but no pooled lipid or body-composition improvements.
- **Screened out for weaker primary outcomes (candidates reserved for re-evaluation if future RCTs emerge):** Commercial cellobiose (PMID 42553192, null on primary *Bifidobacterium*/*Lactobacillus* and SCFA endpoints), butyrylated high-amylose maize starch / HAMSB (PMID 40947861, null ITT polyp endpoint in FAP), and heat-killed *L. brevis* SBC8803 (PMID 28105118, marginal whole-population TEWL/hydration results). Inactivated *L. reuteri* DSM 17648 (PMID 39023173) and *L. plantarum* DR7 (PMID 30882244) remain strong verified backups for Wave 11.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Heat-Inactivated Bifidobacterium bifidum MIMBb75",
      "pmid": "32277872",
      "rationale": "In a 2020 multicenter double-blind placebo-controlled trial (n=443; Lancet Gastroenterol Hepatol), 1 × 10^9 non-viable cells/day for 8 weeks achieved the composite IBS pain-and-relief endpoint in 34% vs 19% on placebo (RR 1.7, 95% CI"
    },
    {
      "name": "Heat-Killed Lactiplantibacillus pentosus b240",
      "pmid": "22947249",
      "rationale": "In a 20-week randomized double-blind placebo-controlled trial in 300 elderly adults (280 completed; Br J Nutr 2013), daily heat-killed b240 (2 × 10^9 or 2 × 10^10 cells) dose-dependently lowered common cold incidence (47.3% placebo vs"
    },
    {
      "name": "Heat-Killed Lactiplantibacillus plantarum TWK10",
      "pmid": "37816697",
      "rationale": "In a 6-week double-blind placebo-controlled trial in 30 healthy males aged 20-40 (Physiol Rep 2023), heat-killed TWK10 significantly increased exercise endurance time (p=0.0028), bilateral grip strength (right p=0.0002, left p=0.0140), and"
    },
    {
      "name": "Carrot Rhamnogalacturonan-I (cRG-I)",
      "pmid": "34959949",
      "rationale": "A specialized pectic prebiotic fiber tested in a randomized placebo-controlled human rhinovirus (RV16) challenge trial (n=177 healthy adults; Nutrients 2021). At 0.3 g/day, cRG-I accelerated innate interferon/EIF2AK2 antiviral responses"
    },
    {
      "name": "D-Tagatose",
      "pmid": "41985675",
      "rationale": "A low-calorie rare monosaccharide prebiotic evaluated in a 2026 Am J Clin Nutr systematic review and meta-analysis (20 controlled human trials total, including 8 tagatose trials; 1,033 participants overall)."
    },
    {
      "name": "Bacteriophage Prebiotic Cocktail (PreforPro)",
      "pmid": "32824480",
      "rationale": "In the 4-week PHAGE-2 double-blind placebo-controlled trial in 68 healthy adults (Nutrients 2020), adding PreforPro bacteriophages to Bifidobacterium animalis subsp. lactis BL04 produced within-group improvements in GI inflammation"
    },
    {
      "name": "Inulin-Propionate Ester (IPE)",
      "pmid": "30971437",
      "rationale": "A targeted colonic SCFA ester tested in a randomized double-blind crossover trial in 12 non-diabetic adults with overweight/obesity (20 g/day for 42 days; Gut 2019). Compared with cellulose, IPE improved HOMA2 insulin resistance (1.23 ±"
    },
    {
      "name": "Hafnia alvei HA4597",
      "pmid": "34205871",
      "rationale": "A commensal probiotic producing the α-MSH-mimetic satiety peptide ClpB, evaluated in a 12-week multicenter double-blind placebo-controlled trial in 236 overweight adults on a -20% hypocaloric diet (Nutrients 2021)."
    },
    {
      "name": "Limosilactobacillus reuteri NCIMB 30242",
      "pmid": "22990854",
      "rationale": "In a 9-week multicenter double-blind placebo-controlled trial in 127 hypercholesterolemic adults (Eur J Clin Nutr 2012), bile salt hydrolase-active NCIMB 30242 capsules lowered LDL-C by 11.64% (P<0.001), total cholesterol by 9.14%"
    },
    {
      "name": "Bifidobacterium bifidum BGN4 & B. longum BORI",
      "pmid": "32300799",
      "rationale": "In a 12-week multicenter double-blind placebo-controlled trial in 63 healthy community-dwelling older adults aged ≥65 years (J Gerontol A Biol Sci Med Sci 2021), this dual-strain probiotic improved mental flexibility and stress scores,"
    },
    {
      "name": "Fermented-Milk Lactotripeptides (IPP/VPP)",
      "pmid": "23566677",
      "rationale": "Bioactive ACE-inhibitory tripeptides (isoleucine-proline-proline and valine-proline-proline) released during lactic fermentation of milk. A meta-analysis of 24 studies (28 trials, 1,919 participants"
    },
    {
      "name": "Poly-Gamma-Glutamic Acid (Gamma-PGA)",
      "pmid": "31220105",
      "rationale": "A fermentation-derived poly-amino acid biopolymer studied in a multicenter double-blind placebo-controlled phase II trial (NCT01826045, n=195; PLoS One 2019). Oral γ-PGA (1,500 mg/day for 4 weeks) increased 12-week CIN 1 histologic"
    }
  ]
}
```