<!-- task_key=atlas_expansion:otc:amino_peptides_mitochondrial:w11 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 11 Scope & Deduplication
This expansion targets **OTC amino-acid derivatives, bioactive peptides, mitochondrial cofactors, and organic acids** with human clinical or pharmacokinetic data, excluding core staples (creatine, taurine, CoQ10, alpha-lipoic acid, glutamine, AKG, collagen peptides) and all entries visible in the 633-slug sample (including lactotripeptides IPP/VPP, casein tripeptide MKP, beta-lactolin GTWY, 5-ALA-P, BH-BD, and D-glyceric acid). Distinct bioavailable forms and chemically defined peptides are prioritized where human trials separate them from parent compounds.

### Candidate Breakdown by Sub-Class
- **Bioactive Peptides (6):** *Alpha-S1 Casein Hydrolysate (Lactium)* (PMID 39541860; 2024 *Clin Nutr* PSG-monitored insomnia RCT), *Egg-Protein Hydrolysate (NWT-03)* (PMID 38703228; 2024 *Eur J Nutr* 36-week cognition and ASL-MRI cerebral blood flow RCT), *Rice Bran Tripeptide (Leu-Arg-Ala)* (PMID 30925824; 2019 *Nutrients* blood-pressure RCT), *Black Soy Peptide* (PMID 23924691; 2013 *Hypertens Res* BP/oxidative-stress RCT), *Collagen Tripeptide (Tilapia-Derived)* (PMID 33521019; 2020 *Front Med* climate-adjusted TEWL RCT), and *L-Alanyl-L-Glutamine (Sustamine)* (PMID 25321847; 2016 *Eur J Sport Sci* hydration and reaction-time crossover trial).
- **Mitochondrial Cofactors & Bioavailable Forms (3):** *Anhydrous Enol-Oxaloacetate* (PMID 39664752; 2024 *Front Neurol* RESTORE ME ME/CFS fatigue RCT), *R-Alpha-Lipoic Acid Gamma-Cyclodextrin* (PMID 27314343; 2016 *Int J Mol Sci* human PK study showing 2.5× higher plasma AUC vs non-complexed R-LA), and *Pantethine* (PMID 26350816; 2015 *J Clin Lipidol* active CoA-precursor dyslipidemia RCT).
- **Organic Acids & Amino-Acid Derivatives (3):** *Propionic Acid* (PMID 42402345; 2026 *Brain* MADAI phase 2b MS trial measuring serum neurofilament light chain), *Alpha-Hydroxyisocaproic Acid (HICA)* (PMID 30588860; 2019 *Eur J Sport Sci* resistance-training RCT), and *Ornithine Alpha-Ketoglutarate (OKG)* (PMID 19621198; 2009 *J Nutr Health Aging* international elderly pressure-ulcer RCT).

### Evidence Balance & Caveats
All 12 PMIDs were verified live against NCBI PubMed E-utilities abstracts. Evidence is intentionally balanced rather than cherry-picked:
- **Strongest recent randomized signals:** Propionic acid (significant adjusted sNfL reduction in stable MS at 90 days), anhydrous enol-oxaloacetate (ME/CFS fatigue reduction vs control), and alpha-s1 casein hydrolysate (both subjective GSDS and objective PSG sleep-onset latency).
- **Subgroup-dependent or secondary findings:** NWT-03 showed no overall cohort effect on cognition or CBF (significant executive-function gains emerged post hoc in women), and OKG showed null percentage ulcer-area reduction in the ≤8 cm² subgroup due to baseline imbalance despite faster daily closure rate.
- **Formulation/PK or null benchmarks:** R-LA/γ-cyclodextrin provides human bioavailability data rather than hard clinical endpoints, and HICA showed null body-composition efficacy over 8 weeks in trained men—useful for objective OTC evidence grading.
- **Safety & regulatory notes:** No serious treatment-related adverse events were reported across the cited trials. All candidates are marketed as OTC dietary supplements or food-derived nutraceuticals, though doses studied in disease cohorts (e.g., 2,000 mg/d oxaloacetate, 10 g/d OKG, 1 g/d propionic acid) warrant clinician oversight alongside standard care.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Alpha-S1 Casein Hydrolysate (Lactium)",
      "pmid": "39541860",
      "rationale": "In a 4-week randomized, double-blind, placebo-controlled trial (n=36 with chronic insomnia), 600 mg/day tapering to 300 mg/day significantly lowered GSDS scores vs placebo (p=0.045) and reduced polysomnographic sleep-onset latency (-7.7 vs"
    },
    {
      "name": "Egg-Protein Hydrolysate (NWT-03)",
      "pmid": "38703228",
      "rationale": "In a 36-week double-blind RCT (n=44 overweight/obese adults aged 60–75 with elevated subjective cognitive failures), 5.7 g/day produced no overall effect on cognition, ASL-MRI cerebral blood flow, or BDNF, but post-hoc analyses showed"
    },
    {
      "name": "Rice Bran Tripeptide (Leu-Arg-Ala)",
      "pmid": "30925824",
      "rationale": "In a 12-week double-blind, placebo-controlled trial (n=100 recruited, 87 completed) in adults with high-normal BP or grade 1 hypertension, processed rice bran tablets supplying 43 μg/day LRA yielded significantly lower systolic blood"
    },
    {
      "name": "Black Soy Peptide",
      "pmid": "23924691",
      "rationale": "In an 8-week RCT (n=100 with prehypertension or stage I hypertension), 4.5 g/day decreased systolic blood pressure more than control (-9.69 vs -2.91 mmHg adjusted, p=0.015) while lowering malondialdehyde (p=0.022) and increasing superoxide"
    },
    {
      "name": "Collagen Tripeptide (Tilapia-Derived)",
      "pmid": "33521019",
      "rationale": "In a 12-week double-blind RCT (74 completing women aged 40–60), 1,000 mg/day Nile tilapia collagen tripeptide reduced transepidermal water loss more than placebo (p<0.05), remaining significant after adjusting for regional"
    },
    {
      "name": "L-Alanyl-L-Glutamine (Sustamine)",
      "pmid": "25321847",
      "rationale": "In a four-condition crossover trial (n=12 male endurance athletes), adding 300 mg or 1 g L-alanyl-L-glutamine per 500 mL electrolyte drink helped maintain or improve post-exercise upper- and lower-body reaction time compared with"
    },
    {
      "name": "Anhydrous Enol-Oxaloacetate",
      "pmid": "39664752",
      "rationale": "In the 3-month double-blind RESTORE ME RCT (n=82 ME/CFS patients), 2,000 mg/day of this TCA-cycle organic acid reduced fatigue by >25% vs ~10% in controls (p=0.0039), with 40.5% classified as enhanced responders averaging 63% fatigue"
    },
    {
      "name": "R-Alpha-Lipoic Acid Gamma-Cyclodextrin",
      "pmid": "27314343",
      "rationale": "In a single-dose human pharmacokinetic study (n=6 healthy volunteers), complexing mitochondrial cofactor R-α-lipoic acid with γ-cyclodextrin yielded a 2.5-fold higher plasma AUC than non-complexed R-LA with similar Tmax and half-life,"
    },
    {
      "name": "Pantethine",
      "pmid": "26350816",
      "rationale": "In an 8-week multicenter, double-blind RCT (n=216 adults with moderate dyslipidemia), pantethine 600 U/day (dimeric vitamin B5 / CoA precursor) significantly reduced triglycerides from baseline by 17.4% at week 4 and 16.5% at week 8"
    },
    {
      "name": "Propionic Acid",
      "pmid": "42402345",
      "rationale": "In the 90-day MADAI phase 2b double-blind RCT (n=101 adults with clinically stable MS), oral propionic acid 500 mg twice daily reduced serum neurofilament light chain by 17.9% (9.77 to 8.02 pg/mL, p=0.000025), with an adjusted"
    },
    {
      "name": "Alpha-Hydroxyisocaproic Acid (HICA)",
      "pmid": "30588860",
      "rationale": "In an 8-week double-blind pragmatic RCT (n=40 resistance-trained men), supplementation with the leucine metabolite organic acid α-HICA produced no significant between-group or group-by-time improvements in DXA fat-free mass or body"
    },
    {
      "name": "Ornithine Alpha-Ketoglutarate (OKG)",
      "pmid": "19621198",
      "rationale": "In a 6-week international multicenter double-blind RCT (n=160 patients >60 years with stage II/III heel pressure ulcers), OKG 10 g/day showed no significant difference in percentage area reduction in the ≤8 cm² subgroup (-59.5% vs -54.0%,"
    }
  ]
}
```