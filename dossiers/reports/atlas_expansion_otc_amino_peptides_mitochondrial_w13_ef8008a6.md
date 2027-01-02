<!-- task_key=atlas_expansion:otc:amino_peptides_mitochondrial:w13 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Scope & Novelty Check

Wave 13 targets `otc` aging and health compounds under `amino_peptides_mitochondrial` (685 existing atlas slugs). All 12 proposed candidates avoid every item in `existing_sample` (including `Black Soy Peptide`, `Collagen Tripeptide (Tilapia-Derived)`, `Rice Bran Tripeptide (Leu-Arg-Ala)`, `Fursultiamine`, `R-Alpha-Lipoic Acid / γ-Cyclodextrin`, `L-Lysine Omega-3 Free Fatty Acid Salt (AvailOm)`, and `Se-Methyl-L-Selenocysteine`) as well as core staples (creatine, plain CoQ10, plain L-carnitine, plain L-arginine, vitamin D3, magnesium, omega-3, resveratrol, quercetin, berberine, and Rx generics).

To cover all four sub-classes evenly, the slate selects **3 candidates per pillar**:

### 1. Amino-Acid Derivatives
- **5-Aminolevulinic Acid Phosphate (5-ALA)** (`PMID: 32994490`, Sci Rep 2020) — Parallel DBPC RCT (n=70) showing reduced fatigue and anger-hostility scores; corroborated by a separate 12-week DBPC RCT (`PMID: 23759263`, Nutrition 2013, n=212) reporting lower fasting plasma glucose (-2.32 mg/dL, p=0.029) and 2h-OGTT glucose (-14.2 mg/dL, p=0.025) with 15 mg ALA-P + 1.8 mg iron.
- **Guanidinoacetic Acid (GAA)** (`PMID: 42669527`, J Nutr Sci Vitaminol 2026) — Immediate creatine precursor distinct from creatine monohydrate; 8-week comparative RCT pilot in adults aged >=65 years.
- **Inositol-Stabilized Arginine Silicate (Nitrosigine)** (`PMID: 34959823`, Nutrients 2021) — Bonded arginine-silicate-inositol complex improving acute RBANS/immediate memory; supported by earlier DBPC crossover TMT-B trials (`PMID: 27869715`, Nutrients 2016).

### 2. Bioactive Peptides
- **Beta-Lactolin (Gly-Thr-Trp-Tyr)** (`PMID: 39560119`, Nutr Neurosci 2025) — Whey-derived tetrapeptide studied over 24 weeks in adults >=50 years with MCI.
- **Lactononadecapeptide (LNDP)** (`PMID: 33580692`, Biosci Biotechnol Biochem 2021) — Casein-derived 19-AA peptide (`NIPPLTQTPVVVPPFLQPE`) improving acute composite and verbal memory under cognitive load.
- **Bonito Elastin Peptide (VGPG Elastin)** (`PMID: 38481080`, Skin Res Technol 2024) — Marine elastin peptide (100 mg/d, n=100, 12 weeks) improving aging skin biophysical markers.

### 3. Mitochondrial Cofactors & Bioavailable Forms
- **Coenzyme Q10 Phytosome (Ubiqsome)** (`PMID: 35342994`, Biofactors 2022) — Phytosome delivery form improving endothelial reactivity, MAP, and TAC; human PK (`PMID: 31475897`, Curr Drug Deliv 2019) demonstrates ~3x higher oral AUC than standard CoQ10 capsules.
- **Glycine Propionyl-L-Carnitine (GPLC)** (`PMID: 20209464`, Int J Vitam Nutr Res 2009) — Carnitine-glycine conjugate modulating lipid peroxidation and nitric oxide over 8 weeks.
- **Pantethine (Pantetheine Disulfide)** (`PMID: 26350816`, J Clin Lipidol 2015) — Stable disulfide CoA precursor evaluated in a 216-patient multicenter dyslipidemia RCT.

### 4. Organic Acids & Amino-Organic Salts
- **Sodium Propionate** (`PMID: 29134744`, Diabetes Obes Metab 2018) — Short-chain organic acid salt acutely elevating resting energy expenditure and lipid oxidation without altering glucose or insulin.
- **Anhydrous Enol-Oxaloacetate** (`PMID: 35764955`, J Transl Med 2022) — Stabilized TCA-cycle intermediate tested in ME/CFS and Long-COVID fatigue (NCT04592354).
- **L-Ornithine Alpha-Ketoglutarate (OKG)** (`PMID: 19621198`, J Nutr Health Aging 2009) — Amino-acid/organic-acid salt tested at 10 g/d in elderly heel pressure ulcers (n=160).

## Evidence Quality & Caveats

Several trials carry notable methodological limits that should inform atlas evidence grading:
- `42669527` (GAA) is a small exploratory pilot (n=21 completers) with wide confidence intervals.
- `39560119` (Beta-Lactolin) showed no between-group difference on primary MMSE-J/MoCA-J endpoints (positive delayed recall was within-group only; recruitment below target).
- `19621198` (OKG) had baseline ulcer-area imbalance; benefit was restricted to closure rate in the <=8 cm2 subgroup.
- `26350816` (Pantethine) lowered triglycerides vs baseline, but comparator CoA achieved larger reductions.
- `35764955` (Oxaloacetate) was open-label and non-randomized against a historical placebo comparator.

## Verification

All 12 primary PMIDs and 3 supporting PMIDs (`23759263`, `27869715`, `31475897`) were verified live via NCBI PubMed `esummary.fcgi` and full `efetch.fcgi` XML abstracts. No repository files or databases were modified.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "5-Aminolevulinic Acid Phosphate (5-ALA)",
      "pmid": "32994490",
      "rationale": "Mitochondrial heme precursor and amino-acid derivative; an 8-week DBPC parallel RCT (n=70, ages 20-64) reported significant time-by-group reductions in overall fatigue (p=0.040), work-related fatigue (p=0.020), and POMS2-A anger-hostility"
    },
    {
      "name": "Guanidinoacetic Acid (GAA)",
      "pmid": "42669527",
      "rationale": "Direct endogenous creatine precursor; an 8-week double-blind exploratory pilot RCT in older adults >=65 y (21 completers; 2.0 g/d GAA vs equimolar creatine) increased handgrip strength (p=0.01"
    },
    {
      "name": "Inositol-Stabilized Arginine Silicate (Nitrosigine)",
      "pmid": "34959823",
      "rationale": "Bioavailable arginine-silicate-inositol complex; a DBPC crossover RCT in 19 young adults found acute 1.5 g ingestion significantly improved total RBANS and immediate memory scores 60 min post-dose versus placebo (p<0.05), with other"
    },
    {
      "name": "Beta-Lactolin (Gly-Thr-Trp-Tyr)",
      "pmid": "39560119",
      "rationale": "Whey-derived lactotetrapeptide; in a 24-week DBPC RCT of 48 adults >=50 y with MCI (1.8 mg/d), between-group MMSE-J and MoCA-J differences were non-significant, though intra-group MoCA-J delayed recall improved at 12 (p=0.0256) and 24"
    },
    {
      "name": "Lactononadecapeptide (LNDP)",
      "pmid": "33580692",
      "rationale": "Casein-derived 19-amino-acid peptide (NIPPLTQTPVVVPPFLQPE); a DBPC crossover RCT in healthy men aged 30-59 y showed a single tablet dose significantly improved composite and verbal memory on CNS Vital Signs versus placebo under cognitive"
    },
    {
      "name": "Bonito Elastin Peptide (VGPG Elastin)",
      "pmid": "38481080",
      "rationale": "Bonito fish-derived elastin hydrolysate; in a 12-week DBPC RCT of 100 Korean adults, 100 mg/d significantly reduced eye wrinkle volume, roughness/depth indices, and melanin index while improving skin hydration versus placebo with no"
    },
    {
      "name": "Coenzyme Q10 Phytosome (Ubiqsome)",
      "pmid": "35342994",
      "rationale": "Phytosome-formulated mitochondrial cofactor with ~3x higher oral AUC than standard CoQ10 (PMID 31475897); a DBPC crossover RCT (n=20) improved acute endothelial reactivity (+4.7% vs -0.1%, p<0.05) plus middle-term MAP (-2.2 mmHg) and total"
    },
    {
      "name": "Glycine Propionyl-L-Carnitine (GPLC)",
      "pmid": "20209464",
      "rationale": "Glycine-esterified propionyl-L-carnitine derivative; an 8-week DBPC RCT in 30 adults performing aerobic exercise lowered malondialdehyde at 1 g and 3 g/d (p<0.05) and raised fasting nitric oxide at 3 g/d (21.34 to 29.46 umol/L, p<0.05),"
    },
    {
      "name": "Pantethine (Pantetheine Disulfide)",
      "pmid": "26350816",
      "rationale": "Stable disulfide coenzyme A precursor; in a multicenter double-blind RCT of 216 adults with moderate dyslipidemia, pantethine 600 U/d lowered triglycerides by 17.4% at 4 wk and 16.5% at 8 wk vs baseline (p<0.01), though comparator CoA 400"
    },
    {
      "name": "Sodium Propionate",
      "pmid": "29134744",
      "rationale": "Short-chain fatty acid (organic acid) salt; in a randomized crossover study of 18 healthy fasted adults, acute oral 6,845 mg sodium propionate versus 4,164 mg NaCl increased resting energy expenditure (+0.045 kcal/min, p=0.036) and lipid"
    },
    {
      "name": "Anhydrous Enol-Oxaloacetate",
      "pmid": "35764955",
      "rationale": "Stabilized TCA-cycle organic acid; a 6-week open-label non-randomized controlled trial (NCT04592354) vs historical placebo reported Chalder Fatigue Score reductions of 22.5-27.9% in ME/CFS (n=76, p<0.005) and up to 46.8% in Long-COVID"
    },
    {
      "name": "L-Ornithine Alpha-Ketoglutarate (OKG)",
      "pmid": "19621198",
      "rationale": "Amino-acid/organic-acid salt; in a 6-week multicenter DBPC RCT of 160 patients >60 y with stage II/III heel pressure ulcers (10 g/d), baseline area differed between arms, and the <=8 cm2 subgroup showed faster closure rate (-0.07 vs -0.04"
    }
  ]
}
```