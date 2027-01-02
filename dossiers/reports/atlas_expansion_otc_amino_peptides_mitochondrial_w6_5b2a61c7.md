<!-- task_key=atlas_expansion:otc:amino_peptides_mitochondrial:w6 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 6 Expansion Rationale: `amino_peptides_mitochondrial` (`otc`)

With 450 existing atlas entries, Wave 6 deliberately avoids core staples (e.g., creatine, standalone L-arginine, L-tryptophan, NAC, potassium citrate, standard CoQ10, carnosine, and Ca-AKG) and targets twelve chemically distinct OTC compounds spanning all four theme pillars, each anchored by a live-verified human PubMed clinical trial (`esummary.fcgi` + Europe PMC abstract verification).

#### 1. Bioactive Peptides (3 candidates)
- **Egg-Protein Hydrolysate (NWT-03)** (`PMID 39718599`): Tested in a 36-week double-blind RCT in 44 older adults (60–75 y) with overweight/obesity and elevated subjective cognitive failures; improved carotid artery reactivity (+0.7 pp, p=0.03), with a non-significant FMD trend (+0.3 pp, p=0.08) and no overall change in PWVc-f.
- **Vicia faba Peptide Hydrolysate (PeptiStrong)** (`PMID 36839344`): Plant-derived peptide network (NPN_1, 2.4 g/d) that significantly improved 72-h strength recovery (p=0.027), reduced muscle fatigue (p=0.041), and lowered plasma myostatin expression (p=0.006) post-resistance exercise in 30 healthy males.
- **Bonito Elastin Peptide (VGPG Elastin)** (`PMID 38481080`): Marine-derived elastin peptide (100 mg/d, 12 weeks) evaluated in 100 Korean adults; improved skin wrinkle topography, hydration, and melanin index versus placebo without product-related adverse events.

#### 2. Amino-Acid Derivatives & Bioavailable Forms (4 candidates)
- **Guanidinoacetic Acid (GAA)** (`PMID 42669527`): Direct endogenous creatine precursor tested against equimolar creatine monohydrate (2.0 g/d, 8 weeks) in an exploratory pilot RCT of adults aged >=65 y (n=25 randomized, 21 completers); increased handgrip strength (p=0.01; time-by-treatment p=0.04) and suppressed circulating myostatin without structured exercise.
- **Dileucine (L-Leucyl-L-Leucine)** (`PMID 34323596`): Double-blind crossover biopsy RCT in 10 young men showing 2 g dileucine increased 0–180 min myofibrillar protein synthesis rates (0.075 ± 0.032 vs 0.047 ± 0.029 %/h, p=0.023) compared with 2 g leucine, with unchanged muscle protein breakdown.
- **L-Homoarginine** (`PMID 27434056`): Double-blind crossover RCT (125 mg/d, 4 weeks, n=20) demonstrating four- and sevenfold rises in plasma L-homoarginine after single and repeated oral dosing, with good tolerability and no acute shifts in FMD, PWV, ADMA, or cortical excitability.
- **Glycine Propionyl-L-Carnitine (GPLC)** (`PMID 20209464`): Distinct propionyl-L-carnitine + glycine form (1 or 3 g/d, 8 weeks + aerobic training, n=30) that reduced fasting malondialdehyde at both doses (p<0.05) and raised fasting nitric oxide at 3 g/d (p<0.05), without altering lipids.

#### 3. Mitochondrial Cofactors & Bioavailable Forms (3 candidates)
- **5-Aminolevulinic Acid with Sodium Ferrous Citrate** (`PMID 38256062`): Mitochondrial heme-pathway cofactor (25 mg/d 5-ALA, double-blind crossover RCT, n=14) that improved biological antioxidant potential (BAP) and BAP/d-ROMs ratio at OBLA intensity at week 4 versus placebo (p<0.05), though overall resting/LT/OBLA markers did not differ between groups.
- **CoQ10 Phytosome (Ubiqsome)** (`PMID 38999304`): Phospholipid-complexed CoQ10 delivery form (300 mg/d phytosome = 60 mg CoQ10, 8 weeks) tested in older adults with statin-associated asthenia; significantly improved asthenia (-30.0%), handgrip strength (+29.8%), 2-min step test (+11.1%), and 1-min sit-to-stand repetitions (+36.4%) versus placebo (p<0.05).
- **Pantethine (Dimeric CoA Precursor)** (`PMID 26350816`): Active dimeric vitamin B5 derivative tested in a multicenter double-blind comparative RCT (n=216 moderate dyslipidemia, 8 weeks); pantethine 600 U/d lowered triglycerides from baseline (-17.4% at 4 wk, -16.5% at 8 wk, p<0.01), though coenzyme A 400 U/d achieved larger reductions.

#### 4. Organic Acids & Salts (2 candidates)
- **Oxaloacetate (Oral Supplemental OAA)** (`PMID 41132887`): Krebs cycle dicarboxylic organic acid (2,000 mg/d, 90-day double-blind RCT, n=82 ME/CFS) associated with improved cognitive performance at day 60 (p=0.034) and modest upright activity time gains at day 30 (p=0.044), with non-significant responder differences at day 90 (p=0.10).
- **Ornithine Alpha-Ketoglutarate (OKG)** (`PMID 7976777`): Two-center double-blind RCT in 194 elderly convalescent outpatients (185 analyzed; 10 g/d, 2 months) improving appetite (p<0.001), body weight (p<0.001), independence (p<0.01), and post-treatment quality-of-life index (p<0.001).

#### Key Evidence Limitations
Several trials are small, short-term, or exploratory (GAA, dileucine, 5-ALA/SFC, L-homoarginine), and some show mixed or secondary-endpoint efficacy (NWT-03 FMD trend, 5-ALA/SFC overall vs OBLA, OAA day-90 responders). All warrant full dosing, interaction, and replication grading during downstream evidence review.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Egg-Protein Hydrolysate (NWT-03)",
      "pmid": "39718599",
      "rationale": "Bioactive egg-protein peptide hydrolysate (5.7 g/d for 36 wk) tested in a double-blind RCT of 44 older adults (60–75 y) with overweight/obesity; improved carotid artery reactivity (+0.7 pp, p=0.03) with a non-significant FMD trend (+0.3"
    },
    {
      "name": "Vicia faba Peptide Hydrolysate (PeptiStrong)",
      "pmid": "36839344",
      "rationale": "Plant-derived bioactive peptide network (NPN_1, 2.4 g/d) tested in a double-blind RCT of 30 healthy males; significantly improved 72-h post-exercise strength recovery (p=0.027), reduced muscle fatigue (p=0.041), and suppressed plasma"
    },
    {
      "name": "Bonito Elastin Peptide (VGPG Elastin)",
      "pmid": "38481080",
      "rationale": "Fish-derived elastin peptide (100 mg/d for 12 wk) evaluated in a double-blind RCT of 100 Korean adults; significantly improved skin wrinkles, roughness, hydration, and melanin index versus placebo with no product-related adverse events"
    },
    {
      "name": "Guanidinoacetic Acid (GAA)",
      "pmid": "42669527",
      "rationale": "Endogenous creatine precursor evaluated against equimolar creatine monohydrate (2.0 g/d for 8 wk) in an exploratory double-blind pilot RCT of adults aged >=65 y (n=25 randomized, 21 completers); improved handgrip strength (p=0.01"
    },
    {
      "name": "Dileucine (L-Leucyl-L-Leucine)",
      "pmid": "34323596",
      "rationale": "Leucine dipeptide (2 g) compared with free leucine (2 g) in a double-blind crossover biopsy RCT in 10 healthy young men; elevated plasma dileucine AUC (p=0.013) and stimulated higher 0–180 min myofibrillar protein synthesis (0.075 vs 0.047"
    },
    {
      "name": "L-Homoarginine",
      "pmid": "27434056",
      "rationale": "Naturally occurring amino-acid derivative (125 mg/d for 4 wk) studied in a double-blind crossover RCT in 20 young volunteers; safely elevated plasma L-homoarginine fourfold (single dose) and sevenfold (4 wk) without changing FMD, PWV,"
    },
    {
      "name": "Glycine Propionyl-L-Carnitine (GPLC)",
      "pmid": "20209464",
      "rationale": "Distinct glycine-bound propionyl-L-carnitine ester (1 or 3 g/d for 8 wk with aerobic exercise) studied in a double-blind RCT of 30 normolipidemic adults; reduced malondialdehyde at both doses (p<0.05) and raised resting nitric oxide at 3"
    },
    {
      "name": "5-Aminolevulinic Acid with Sodium Ferrous Citrate",
      "pmid": "38256062",
      "rationale": "Mitochondrial heme-synthesis cofactor (25 mg/d 5-ALA with SFC) studied in a double-blind crossover RCT (n=14); BAP and BAP/d-ROMs redox ratios were significantly higher at OBLA intensity at week 4 versus placebo (p<0.05), while overall"
    },
    {
      "name": "CoQ10 Phytosome (Ubiqsome)",
      "pmid": "38999304",
      "rationale": "Phospholipid-complexed bioavailable CoQ10 form (300 mg/d phytosome, equivalent to 60 mg CoQ10, for 8 wk) studied in a double-blind RCT of older adults with statin-associated asthenia"
    },
    {
      "name": "Pantethine (Dimeric CoA Precursor)",
      "pmid": "26350816",
      "rationale": "Dimeric active coenzyme A precursor (600 U/d for 8 wk) compared with coenzyme A (400 U/d) in a multicenter double-blind RCT of 216 adults with moderate dyslipidemia; significantly lowered triglycerides from baseline (-17.4% at 4 wk, -16.5%"
    },
    {
      "name": "Oxaloacetate (Oral Supplemental OAA)",
      "pmid": "41132887",
      "rationale": "Krebs cycle dicarboxylic organic acid (2,000 mg/d for 90 d) evaluated in a double-blind RCT of 82 adults with ME/CFS; improved cognitive scores at day 60 (p=0.034) and upright activity time at day 30 (p=0.044) versus rice-flour control,"
    },
    {
      "name": "Ornithine Alpha-Ketoglutarate (OKG)",
      "pmid": "7976777",
      "rationale": "Organic-acid amino-acid salt (10 g/d for 2 mo) distinct from Ca-AKG, evaluated in a two-center double-blind RCT of 194 elderly ambulatory convalescent patients (185 analyzed)"
    }
  ]
}
```