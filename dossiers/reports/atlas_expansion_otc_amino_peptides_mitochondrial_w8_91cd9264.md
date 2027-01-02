<!-- task_key=atlas_expansion:otc:amino_peptides_mitochondrial:w8 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Scope & Novelty Screening

Wave 8 targets OTC amino-acid derivatives, bioactive peptides, mitochondrial cofactors, and organic acids with human clinical evidence, avoiding the 524 existing atlas entries and well-known core staples (creatine, taurine, CoQ10, alpha-lipoic acid, basic collagen hydrolysates, arginine, glutamine, carnitine, and B-vitamins). All 12 PMIDs and abstracts below were live-verified via NCBI E-utilities `esummary.fcgi` and `efetch.fcgi`.

## Selected Candidates by Sub-Domain

### Amino-Acid Derivatives & Ethanolamides
- **Inositol-Stabilized Arginine Silicate (Nitrosigine)** (`PMID 34959823`, 2021, *Nutrients*, RCT): Bonded arginine-silicate-inositol form distinct from L-arginine and L-homoarginine; acute 1.5 g dosing improved total RBANS and immediate memory scores vs placebo in young adults.
- **Oleoylethanolamide (OEA)** (`PMID 32217148`, 2020, *Pharmacol Res*, triple-blind RCT): Endogenous oleic acid–ethanolamine amide distinct from palmitoylethanolamide (Levagen+); 12-week supplementation alongside calorie restriction upregulated PBMC PPAR-alpha, UCP1, and UCP2 and improved TG, liver enzymes, HDL-C, glycemia, and appetite in obese NAFLD patients.

### Bioactive Peptides & High-Bioavailability Tripeptides
- **Alpha-S1-Casein Hydrolysate (Lactium)** (`PMID 39541860`, 2024, *Clin Nutr*, RCT): Casein-derived decapeptide hydrolysate distinct from IPP/VPP lactotripeptides; lowered Global Sleep Disorders Score and objective polysomnography sleep-onset latency vs placebo in chronic insomnia.
- **Valyl-Tyrosine Sardine Peptide (VY)** (`PMID 10962520`, 2000, *J Hum Hypertens*, RCT): Marine ACE-inhibitory dipeptide distinct from milk lactotripeptides; lowered systolic and diastolic blood pressure alongside reduced Ang II and aldosterone in mild hypertension.
- **Whey-Derived Bioactive Peptide (NOP-47)** (`PMID 22691263`, 2013, *Br J Nutr*, crossover RCT): Targeted whey peptide extract improving postprandial brachial artery flow-mediated dilation in overweight middle-aged adults with impaired endothelial function.
- **Bonito Elastin Peptide (VGPG Elastin)** (`PMID 38481080`, 2024, *Skin Res Technol*, RCT): Fish-derived elastin peptide distinct from collagen, egg (NWT-03), and *Vicia faba* (PeptiStrong) hydrolysates; improved wrinkles, hydration, and melanin index over 12 weeks in 100 healthy adults.
- **Gly-Pro-Hyp Collagen Tripeptide (LMWCP)** (`PMID 41788055`, 2026, *J Med Food*, PK + RCT): Enzymatically hydrolyzed tripeptide-enriched form delivering ~54-fold higher GPH plasma AUC (0–2 h) than general collagen; improved cellulite, elasticity, roughness, and hair shaft diameter over 24 weeks.

### Mitochondrial & CoA-Precursor Cofactors
- **Fursultiamine (TTFD)** (`PMID 27707509`, 2016, *Clin Ther*, crossover PK RCT): Lipophilic thiamine disulfide derivative supporting PDH-dependent mitochondrial bioenergetics; increased plasma thiamine AUClast >300% vs thiamine nitrate and shifted TDP into hemolysate vs benfotiamine, though summed total exposure remained within conventional bioequivalence vs benfotiamine.
- **Pantethine** (`PMID 26350816`, 2015, *J Clin Lipidol*, multicenter double-blind RCT): Disulfide coenzyme A precursor; 600 U/day for 8 weeks reduced triglycerides by 16.5% from baseline (vs 33.3% with comparator CoA 400 U/day) with comparable glucose/organ-function safety.

### Organic Acids & Bioavailable SCFA / Ketone Prodrugs
- **Bis-Hexanoyl (R)-1,3-Butanediol (BH-BD)** (`PMID 34208742`, 2021, *Nutrients*, RCT): Novel C6 ketogenic diester elevating blood ketones 1 h post-dose with placebo-like tolerability and safety labs over 28 days.
- **Propionic Acid (Oral Propionate)** (`PMID 34597388`, 2022, *Eur Heart J*, RCT): Microbiota-linked SCFA reducing LDL-C (-8.1%), total cholesterol (-7.3%), and non-HDL-C (-9.1%) via gut Treg/IL-10 modulation of intestinal Npc1l1.
- **Tributyrin (Glyceryl Tributyrate)** (`PMID 41271518`, 2026, *Neurotherapeutics*, open-label study): Neutral triglyceride butyrate prodrug overcoming rapid colonocyte clearance; confirmed organ-specific `[11C]butyrate` PET target engagement and reassuring safety over 30 days.

## Key Limitations & Evidence Nuances
Several trials are modest in sample size (n = 14–59) or single-cohort, and `PMID 41271518` is open-label pending larger placebo-controlled trials. For `PMID 27707509`, fursultiamine's advantage over benfotiamine lies in erythrocyte TDP partitioning rather than total bioequivalent exposure. For `PMID 26350816`, pantethine significantly lowered TG vs baseline but lagged CoA 400 U/day head-to-head. No duplicate entries from the provided `existing_sample` were included.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Inositol-Stabilized Arginine Silicate (Nitrosigine)",
      "pmid": "34959823",
      "rationale": "In a randomized, double-blind crossover trial in 19 young healthy adults, acute ingestion of 1.5 g inositol-stabilized arginine silicate significantly improved total RBANS and immediate memory scores 60 min post-dose versus placebo (p <"
    },
    {
      "name": "Oleoylethanolamide (OEA)",
      "pmid": "32217148",
      "rationale": "In a 12-week triple-blind RCT of 76 obese adults newly diagnosed with NAFLD on calorie restriction, OEA significantly increased PBMC PPAR-alpha, UCP1, and UCP2 mRNA expression while reducing triglycerides, ALT, AST, and glycemic indices"
    },
    {
      "name": "Alpha-S1-Casein Hydrolysate (Lactium)",
      "pmid": "39541860",
      "rationale": "In a 4-week double-blind RCT of 36 adults with chronic insomnia (600 mg/day then 300 mg/day), alpha-s1-casein hydrolysate significantly improved Global Sleep Disorders Score (p = 0.045) and reduced polysomnography-measured sleep-onset"
    },
    {
      "name": "Valyl-Tyrosine Sardine Peptide (VY)",
      "pmid": "10962520",
      "rationale": "In a 4-week double-blind RCT of 29 volunteers with high-normal blood pressure or mild hypertension, 3 mg sardine-derived valyl-tyrosine twice daily lowered SBP by 9.3 mmHg and DBP by 5.2 mmHg (p < 0.001) while decreasing plasma angiotensin"
    },
    {
      "name": "Whey-Derived Bioactive Peptide (NOP-47)",
      "pmid": "22691263",
      "rationale": "In a randomized crossover trial of 21 overweight middle-aged adults with impaired endothelial function (baseline FMD 3.7%), acute 5 g NOP-47 ingestion increased brachial artery FMD to 4.6% at 30 min and 5.1% at 120 min, exceeding placebo"
    },
    {
      "name": "Bonito Elastin Peptide (VGPG Elastin)",
      "pmid": "38481080",
      "rationale": "In a 12-week double-blind RCT of 100 healthy adults, 100 mg/day bonito-derived elastin peptide significantly improved wrinkle roughness and eye wrinkle volume, increased skin hydration, and reduced melanin index versus placebo, with no"
    },
    {
      "name": "Gly-Pro-Hyp Collagen Tripeptide (LMWCP)",
      "pmid": "41788055",
      "rationale": "In a combined human PK study and 24-week RCT of 114 women, enzymatically hydrolyzed fish-skin LMWCP yielded ~54-fold higher Gly-Pro-Hyp plasma AUC (0-2 h) than general collagen, and 1000 mg/day improved cellulite severity, skin roughness,"
    },
    {
      "name": "Fursultiamine (TTFD)",
      "pmid": "27707509",
      "rationale": "In two randomized 2-way crossover PK trials in healthy men (n = 24/group), the lipophilic thiamine disulfide derivative fursultiamine increased plasma thiamine AUClast >300% versus thiamine nitrate and shifted thiamine diphosphate more"
    },
    {
      "name": "Pantethine",
      "pmid": "26350816",
      "rationale": "In an 8-week multicenter double-blind RCT of 216 adults with moderate dyslipidemia, pantethine (600 U/day, a disulfide coenzyme A precursor) significantly lowered triglycerides by 16.5% from baseline (p < 0.01), though comparator CoA (400"
    },
    {
      "name": "Bis-Hexanoyl (R)-1,3-Butanediol (BH-BD)",
      "pmid": "34208742",
      "rationale": "In a 28-day double-blind RCT in 59 healthy adults (NCT04707989; 12.5 g/day then 25 g/day), the exogenous C6 ketogenic diester BH-BD significantly raised blood ketone concentrations 1 h post-dose with no differences in GI/systemic"
    },
    {
      "name": "Propionic Acid (Oral Propionate)",
      "pmid": "34597388",
      "rationale": "In an 8-week double-blind RCT (NCT03590496) in subjects with elevated LDL-C, oral propionic acid (500 mg twice daily) significantly reduced LDL-C (-15.9 mg/dL, -8.1%; p = 0.016), total cholesterol (-19.6 mg/dL, -7.3%"
    },
    {
      "name": "Tributyrin (Glyceryl Tributyrate)",
      "pmid": "41271518",
      "rationale": "In a 30-day open-label human target-engagement study (14 Parkinson's patients, 3 controls; 500 mg TID), the butyrate triglyceride prodrug tributyrin was safe with high adherence, and pre/post [11C]butyrate PET imaging confirmed"
    }
  ]
}
```