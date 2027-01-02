<!-- task_key=atlas_expansion:otc:amino_peptides_mitochondrial:w7 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 7 Expansion Overview (`amino_peptides_mitochondrial`, OTC)

This wave proposes 12 novel OTC supplements and distinct bioavailable forms across all four theme pillars, screened to avoid the 489 existing atlas entries, core staples, and wave 1–6 sample items (e.g., Nitrosigine, DMG, Na-R-ALA, IPP/VPP, NWT-03, PeptiStrong, Dileucine, GPLC, OKG, OAA, Ubiqsome, 5-ALA/SFC, and Sucrosomial Magnesium). Every cited PMID was verified live via NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, and full-abstract `efetch.fcgi`).

### Coverage by Sub-Class

1. **Amino-Acid Derivatives (4)**
   - **Gamma-Glutamylcysteine (Glyteine)** (`PMID 28131081`, 2017 *Redox Biol*, RCT pilot): Directly bypasses the rate-limiting glutamate-cysteine ligase (GCL) step to transiently raise intracellular lymphocyte GSH above basal homeostasis within 90–180 min after 2–4 g oral dosing.
   - **L-Beta-Aminoisobutyric Acid (L-BAIBA)** (`PMID 36184601`, 2023 *J Diet Suppl*, double-blind crossover RCT): Exercise-induced skeletal muscle myokine metabolite showing dose-proportional oral plasma absorption across 250–1,500 mg vs valine and placebo.
   - **Homotaurine** (`PMID 25894843`, 2015 *Neurol Sci*, 6-month single-blind RCT): Red-algae sulfonic amino-acid derivative; mild GI upset in 3 patients, null between-group efficacy in per-protocol analysis, with within-group UPDRS-I and Epworth Sleepiness Scale gains in Parkinson's disease.
   - **Sarcosine (N-Methylglycine)** (`PMID 32122256`, 2020 *J Psychopharmacol*, meta-analysis of 7 double-blind RCTs, n=326): GlyT1-inhibiting glycine derivative (distinct from DMG) improving overall clinical symptoms in schizophrenia, though cognitive scores were non-significant.

2. **Bioactive Peptides (5)**
   - **L-Anserine** (`PMID 33472172`, 2021 *Aging*, 12-week RCT): Standalone 500 mg/day HClO-scavenging imidazole dipeptide significantly improved MMSE change scores vs placebo in older adults with mild cognitive impairment.
   - **Alpha-S1-Casein Hydrolysate (Lactium)** (`PMID 39541860`, 2024 *Clin Nutr*, 4-week double-blind RCT): Bioactive milk decapeptide improving GSDS scores and objective polysomnography sleep onset latency in chronic insomnia (distinct from ACE-inhibitory IPP/VPP).
   - **Bonito Elastin Peptide (VGPG Elastin)** (`PMID 38481080`, 2024 *Skin Res Technol*, 12-week double-blind RCT, N=100): 100 mg/day fish-derived elastin peptide improved wrinkle roughness, skin hydration, and melanin index without related adverse events.
   - **Sardine Peptide (Valyl-Tyrosine)** (`PMID 10962520`, 2000 *J Hum Hypertens*, 4-week double-blind RCT, n=29): ACE-inhibitory dipeptide (3 mg twice daily) lowered SBP/DBP by 9.3/5.2 mm Hg in high-normal/mild hypertension with decreased Ang II and aldosterone.
   - **L-Alanyl-L-Glutamine (Sustamine)** (`PMID 20181080`, 2010 *J Int Soc Sports Nutr*, crossover trial, n=10): Dipeptide glutamine form supporting fluid uptake, higher plasma glutamine (0.2 g/kg), and longer time to exhaustion under dehydration stress.

3. **Mitochondrial Cofactors (2)**
   - **Fursultiamine (TTFD)** (`PMID 27707509`, 2016 *Clin Ther*, two randomized crossover PK studies, n=24 each): Lipophilic disulfide thiamine derivative (multivitamin formulation source) increasing plasma thiamine AUC >300% vs thiamine nitrate and elevating hemolysate TDP distribution.
   - **Pantethine** (`PMID 24600231`, 2014 *Vasc Health Risk Manag*, 16-week triple-blind RCT, n=32): Dimeric coenzyme A precursor reducing LDL-C by 11% from baseline alongside total and non-HDL cholesterol vs placebo.

4. **Organic-Acid Chelate (1)**
   - **Magnesium Orotate** (`PMID 19367681`, 2009 *Int J Cardiol*, 1-year double-blind MACH RCT, n=79): Delivers pyrimidine-precursor orotic acid; improved 1-year survival (75.7% vs 51.6%) and clinical symptoms as adjuvant therapy in NYHA IV heart failure.

### Verification & Screening Notes

Borderline or weaker alternatives (`Alpha-Ketoisocaproate`, `PMID 17908285`, null single-dose exercise trial; `Oleoylethanolamide`, `PMID 40469682`, lipid-amide outside strict amino/peptide/organic-acid scope) were held back in favor of the 12 core matches above. All included trials are accurately framed, noting limitations such as pilot sizes, multivitamin PK vehicle, and null between-group endpoints where applicable.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Gamma-Glutamylcysteine (Glyteine)",
      "pmid": "28131081",
      "rationale": "Oral amino-acid derivative and immediate glutathione precursor that bypasses glutamate-cysteine ligase; in a randomized human pilot/crossover trial (ACTRN12612000952842), a single 2 g dose raised lymphocyte glutathione 53±47% above basal"
    },
    {
      "name": "L-Beta-Aminoisobutyric Acid (L-BAIBA)",
      "pmid": "36184601",
      "rationale": "Exercise-induced skeletal muscle myokine amino-acid derivative; in a randomized, double-blind, placebo-controlled crossover PK trial (NCT05328271, N=12), single oral doses of 250, 500, and 1,500 mg produced dose-dependent plasma L-BAIBA"
    },
    {
      "name": "L-Anserine",
      "pmid": "33472172",
      "rationale": "HClO-scavenging bioactive imidazole dipeptide targeting neuroinflammation; in a 12-week RCT in older adults with mild cognitive impairment (36 randomized, 30 analyzed), standalone 500 mg/day anserine improved MMSE change scores vs placebo"
    },
    {
      "name": "Alpha-S1-Casein Hydrolysate (Lactium)",
      "pmid": "39541860",
      "rationale": "Bioactive milk-derived decapeptide distinct from ACE-inhibitory IPP/VPP; in a 4-week double-blind placebo-controlled RCT (n=36 with chronic insomnia), 600 mg/day (then 300 mg/day for weeks 3–4) improved GSDS scores (p=0.045) and reduced"
    },
    {
      "name": "Bonito Elastin Peptide (VGPG Elastin)",
      "pmid": "38481080",
      "rationale": "Bioactive fish-derived elastin peptide supporting extracellular matrix remodeling; in a 12-week double-blind placebo-controlled RCT (N=100 Korean adults), 100 mg/day reduced skin roughness and eye wrinkle volume, increased skin hydration,"
    },
    {
      "name": "Sardine Peptide (Valyl-Tyrosine)",
      "pmid": "10962520",
      "rationale": "Short-chain ACE-inhibitory dipeptide from sardine muscle hydrolysate; in a 4-week double-blind placebo-controlled RCT in mild hypertension (n=29), 3 mg twice daily (6 mg/day) lowered SBP/DBP by 9.3/5.2 mm Hg at week 4 (p<0.001), raising"
    },
    {
      "name": "L-Alanyl-L-Glutamine (Sustamine)",
      "pmid": "20181080",
      "rationale": "Stable, bioavailable glutamine dipeptide; in a randomized crossover trial in dehydrated males (-2.5% body mass, n=10), acute oral ingestion (0.05 or 0.2 g/kg) extended cycling time to exhaustion at 75% VO2 max vs the un-rehydrated trial,"
    },
    {
      "name": "Homotaurine",
      "pmid": "25894843",
      "rationale": "Red-algae-derived sulfonic amino-acid derivative marketed as an OTC nutraceutical; in a 6-month single-blind RCT in Parkinson's disease with cognitive impairment (47 enrolled, 24 completed"
    },
    {
      "name": "Sarcosine (N-Methylglycine)",
      "pmid": "32122256",
      "rationale": "GlyT1-inhibiting amino-acid derivative distinct from N,N-dimethylglycine; a systematic review and meta-analysis of 7 double-blind RCTs (n=326) found significant improvement in overall clinical symptoms in schizophrenia vs comparators"
    },
    {
      "name": "Fursultiamine (TTFD)",
      "pmid": "27707509",
      "rationale": "Lipophilic disulfide thiamine derivative serving as a bioavailable mitochondrial PDH/α-KGDH cofactor precursor; in two randomized 2-way crossover PK studies in healthy males (n=24 each, multivitamin preparations), fursultiamine raised"
    },
    {
      "name": "Magnesium Orotate",
      "pmid": "19367681",
      "rationale": "Distinct organic-acid chelate supplying pyrimidine-precursor orotic acid; in the 1-year double-blind MACH RCT in severe NYHA IV congestive heart failure on optimal therapy (n=79"
    },
    {
      "name": "Pantethine",
      "pmid": "24600231",
      "rationale": "Dimeric vitamin B5 derivative acting as a bioavailable mitochondrial coenzyme A precursor; in a 16-week randomized triple-blind placebo- and diet-controlled trial in low-to-moderate CVD risk adults (n=32"
    }
  ]
}
```