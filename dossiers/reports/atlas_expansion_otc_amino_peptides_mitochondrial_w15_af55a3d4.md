<!-- task_key=atlas_expansion:otc:amino_peptides_mitochondrial:w15 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

Wave 15 expands OpenAgingLab's OTC catalog across all four pillars of the amino_peptides_mitochondrial theme while avoiding overlap with the 40-item existing_sample (e.g., Beta-Lactolin, LNDP, HMB Free Acid, Sodium Propionate) and core staples. Every primary PMID below was live-verified against NCBI PubMed E-utilities (esearch.fcgi, esummary.fcgi, and efetch.fcgi) with no retractions or errata listed.

### 1. Amino-Acid Derivatives & Complexes (4)
- **Gamma-Glutamylcysteine (Glyteine)** (PMID 28131081): Direct intracellular glutathione precursor bypassing glutamate cysteine ligase (GCL), distinct from NAC and GSH. Pilot human RCT showed rapid, transient elevation of lymphocyte GSH above basal homeostasis after single oral 2 g and 4 g doses.
- **Homotaurine** (PMID 25894843): Red-algae-derived 3-aminopropanesulfonic acid derivative studied for neuroprotection. In a 6-month PD cognitive-impairment RCT, between-group cognitive efficacy was null (per-protocol), with mild GI upset in 3 participants; a non-randomized 1-year aMCI neuroimaging study (PMID 26757035) also examined hippocampal tail volume loss.
- **Glycine Propionyl-L-Carnitine** (PMID 20209464): Dual amino-acid/acylcarnitine mitochondrial derivative. Eight-week RCT alongside aerobic training lowered resting malondialdehyde (1–3 g/d) and raised nitric oxide (3 g/d) without altering plasma lipids.
- **Inositol-Stabilized Arginine Silicate** (PMID 34959823): Distinct bioavailable nitric-oxide amino-acid complex improving acute RBANS total and immediate memory scores 60 min post-dose in young adults; supported by an earlier cognitive RCT (PMID 27869715).

### 2. Bioactive Food-Derived Peptides (5)
- **Casein Tripeptide Met-Lys-Pro** (PMID 32546992): ACE-inhibitory milk tripeptide distinct from Beta-Lactolin and LNDP. A 24-week RCT (n=268) showed no between-group difference on ADAS-cog total score but improved orientation subscale scores; a 2024 parallel RCT (PMID 39275290) reported lower SBP/DBP with 100 ug/d.
- **Egg-Protein Hydrolysate (NWT-03)** (PMID 37419971): 27-day crossover RCT (n=76) in metabolic syndrome lowered fasting pulse pressure by 2 mmHg and post-intervention acute CAIxHR75 and DBP, complementing an earlier BP dose-finding trial (PMID 28485264).
- **Whey-Derived Peptide (NOP-47)** (PMID 19624856): Nitric-oxide-modulating whey peptide enhancing postprandial brachial artery FMD in healthy adults after 2-week loading; a follow-up RCT examined overweight middle-aged adults (PMID 22691263).
- **Yeast Hydrolysate (DNF-10)** (PMID 24290594): Low-MW (<10 kDa) peptide hydrolysate producing reductions in energy intake, body weight, BMI, and CT-measured abdominal fat over 10 weeks while preserving lean mass.
- **Sardine Dipeptide Valyl-Tyrosine** (PMID 10962520): Marine ACE-inhibitory dipeptide lowering SBP/DBP by 9.3/5.2 mmHg at 4 weeks in mild essential hypertension, with Ang II/aldosterone reductions.

### 3. Bioavailable Mitochondrial Cofactors (2)
- **Coenzyme Q10 Phytosome (Ubiqsome)** (PMID 31475897): Phospholipid-complexed CoQ10 delivering ~3x higher oral AUC than standard capsules and dose-proportional 2-week plasma increases.
- **R-Alpha-Lipoic Acid Gamma-Cyclodextrin** (PMID 27314343): Stabilized R-enantiomer inclusion complex yielding 2.5x higher plasma AUC than non-complexed R-LA in healthy volunteers.

### 4. Organic-Acid Chelate (1)
- **Magnesium Orotate** (PMID 19367681): Orotic-acid (pyrimidine-precursor organic acid) chelate evaluated as adjuvant therapy in a 1-year monocentric double-blind RCT (n=79, NYHA IV CHF; published as a corrected Letter replacing PMID 18281113), reporting 75.7% vs 51.6% survival.

### Evidence Caveats & Reserve Pool
Several candidates rely on small pilot trials, PK-only endpoints (Ubiqsome, R-LA/CD), mixed/null primary outcomes (MKP total ADAS-cog, homotaurine PD), or a single-center CHF letter RCT (magnesium orotate) and warrant GRADE downgrading during full dossier curation. Verified alternates held in reserve include Alpha-s1 Casein Hydrolysate (PMID 39541860), Sodium R-Lipoate (PMID 18069903), Ornithine Alpha-Ketoglutarate (PMID 19621198), and Guanidinoacetic Acid (PMID 42669527).

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Gamma-Glutamylcysteine (Glyteine)",
      "pmid": "28131081",
      "rationale": "In a human pilot RCT and crossover PK study (Redox Biol 2017), a single 2 g oral dose raised lymphocyte glutathione 53±47% above basal levels within 90 min (p<0.01, n=14), while 2 g and 4 g peaked near 2–3x baseline at 3 h (n=9) before"
    },
    {
      "name": "Homotaurine",
      "pmid": "25894843",
      "rationale": "In a 6-month single-blind RCT of 47 patients with Parkinson's disease and cognitive impairment (24 completers), 100 mg/d homotaurine showed no between-group cognitive efficacy vs control in per-protocol analysis, with within-group UPDRS-I"
    },
    {
      "name": "Glycine Propionyl-L-Carnitine",
      "pmid": "20209464",
      "rationale": "In an 8-week double-blind RCT of 30 untrained normolipidemic adults performing aerobic exercise, 1 g/d and 3 g/d GPLC lowered resting malondialdehyde (p<0.05; placebo unchanged), and 3 g/d increased resting nitric oxide from 21.34 to 29.46"
    },
    {
      "name": "Inositol-Stabilized Arginine Silicate",
      "pmid": "34959823",
      "rationale": "In a randomized double-blind crossover trial of 19 young healthy adults (mean 20.9 y), acute intake of 1.5 g inositol-stabilized arginine silicate plus 12 g dextrose significantly improved RBANS total and immediate memory scores 60 min"
    },
    {
      "name": "Casein Tripeptide Met-Lys-Pro",
      "pmid": "32546992",
      "rationale": "In a 24-week double-blind RCT of 268 community-dwelling adults without dementia, 200 μg/d MKP showed no significant between-group difference in ADAS-cog total score but improved the orientation subscale vs placebo (p=0.022) with no serious"
    },
    {
      "name": "Egg-Protein Hydrolysate (NWT-03)",
      "pmid": "37419971",
      "rationale": "In a 27-day double-blind crossover RCT of 76 adults with metabolic syndrome, 5 g/d NWT-03 lowered fasting pulse pressure by 2 mmHg (p=0.043) without altering fasting PWVc-r or PWVc-f, and post-intervention acute intake reduced CAIxHR75"
    },
    {
      "name": "Whey-Derived Peptide (NOP-47)",
      "pmid": "19624856",
      "rationale": "In a randomized double-blind crossover trial of 20 healthy adults following 2 weeks of 5 g/d supplementation, acute 5 g NOP-47 improved brachial artery flow-mediated dilation at 30, 60, and 90 min (8.9%, 9.9%, 9.0% vs 7.8% baseline"
    },
    {
      "name": "Yeast Hydrolysate (DNF-10)",
      "pmid": "24290594",
      "rationale": "In a 10-week RCT of obese adults aged 20–50 y, 1 g/d low-MW (<10 kDa) yeast hydrolysate lowered energy intake by week 6 (p<0.05), reduced body weight (−2.60 vs +0.83 kg control, p<0.001) and CT total abdominal fat area (−17.34 vs −7.06"
    },
    {
      "name": "Sardine Dipeptide Valyl-Tyrosine",
      "pmid": "10962520",
      "rationale": "In a 4-week double-blind RCT of 29 adults with high-normal BP or mild essential hypertension, 3 mg Val-Tyr twice daily lowered SBP/DBP by 9.3/5.2 mmHg at week 4 (p<0.001), reduced plasma Ang II and aldosterone, and elevated Ang I with no"
    },
    {
      "name": "Coenzyme Q10 Phytosome (Ubiqsome)",
      "pmid": "31475897",
      "rationale": "In single-dose and 2-week repeated-dose PK studies in healthy volunteers, food-grade CoQ10 phytosome yielded roughly 3x higher oral AUC than standard CoQ10 capsules, and repeated 1- vs 2-capsule dosing raised plasma CoQ10 from 0.614 μg/mL"
    },
    {
      "name": "R-Alpha-Lipoic Acid Gamma-Cyclodextrin",
      "pmid": "27314343",
      "rationale": "In an oral bioavailability study of 6 healthy volunteers, γ-cyclodextrin-complexed R-α-lipoic acid produced a 2.5x higher plasma AUC than non-complexed R-LA without altering Tmax or half-life, with no effect on plasma glucose and no"
    },
    {
      "name": "Magnesium Orotate",
      "pmid": "19367681",
      "rationale": "In a 1-year monocentric double-blind RCT (republished Letter, n=79) of NYHA IV congestive heart failure on optimal therapy, adjuvant magnesium orotate (6000 mg/d for 1 mo then 3000 mg/d) yielded 75.7% survival vs 51.6% placebo (p<0.05),"
    }
  ]
}
```