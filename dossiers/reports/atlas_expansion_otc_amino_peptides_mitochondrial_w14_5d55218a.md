<!-- task_key=atlas_expansion:otc:amino_peptides_mitochondrial:w14 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Expansion Scope & Novelty Screening

Wave 14 (`amino_peptides_mitochondrial_w14`) contributes **12 distinct, OTC-relevant compounds and bioavailable forms** spanning amino-acid derivatives, bioactive food-derived peptides, mitochondrial cofactors, and organic acids. None overlap the provided `existing_sample` (e.g., anserine, balenine, CoQ10 phytosome, PeptiStrong, fursultiamine/TTFD, tributyrin, PEA) or core staples (creatine, magnesium, taurine, glutathione, carnitine, CoQ10, AKG, ALA, NMN/NR). All 12 primary PMIDs were retrieved and cross-checked live via NCBI PubMed `esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`.

### 1. Amino-Acid Derivatives (3 Candidates)
- **Guanidinoacetic Acid (GAA)** (`PMID: 42669527`, 2026) — Direct endogenous creatine precursor showing handgrip strength gains and myostatin reduction vs creatine monohydrate in an 8-week older-adult pilot RCT (n=25 enrolled, 21 completed). Corroborated by a 6-week cognitive RCT (`PMID: 42730704`, n=58). Larger sarcopenia trials and homocysteine tracking remain important.
- **Inositol-Stabilized Arginine Silicate (Nitrosigine)** (`PMID: 34959823`, 2021) — Distinct bioavailable arginine-silicate-inositol complex improving acute total RBANS and immediate memory scores vs placebo (n=19 crossover). Supported by prior multi-day Trail Making Test RCTs (`PMID: 27869715`).
- **Ornithine Alpha-Ketoglutarate (OKG)** (`PMID: 7976777`, 1994) — Urea/Krebs-cycle amino-acid salt tested in a two-centre DB-PC RCT (194 enrolled, 185 analyzed) of ambulatory elderly convalescents, improving appetite, body weight, independence, and 4-month QoL index.

### 2. Bioactive Peptides (4 Candidates)
- **Beta-Lactolin (GTWY Tetrapeptide)** (`PMID: 39379481`, 2024) — Whey-derived tetrapeptide (1.6 mg/d) reducing trait anxiety and perceived stress in adults aged 45–64 (n=60). Previously shown to enhance EEG P300 amplitude and verbal fluency (`PMID: 33814437`, n=30).
- **Alpha-s1 Casein Hydrolysate (Lactium)** (`PMID: 31252661`, 2019) — Casein decapeptide hydrolysate evaluated in a crossover RCT (n=48) improving sleep diary metrics and 4-week actigraphy sleep efficiency, though subjective scales and polysomnography showed no significant between-group differences.
- **Bonito Elastin Peptide (VGPG Elastin)** (`PMID: 38481080`, 2024) — Marine elastin peptide (100 mg/d, 12 wk, N=100) improving aging-skin wrinkle geometry, hydration, and melanin index without product-related adverse events.
- **Valyl-Tyrosine (Sardine Dipeptide)** (`PMID: 10962520`, 2000) — Short-chain ACE-inhibitory dipeptide (3 mg twice daily, 4 wk, n=29) reducing SBP/DBP by 9.3/5.2 mmHg while lowering Ang II and aldosterone in mild hypertension.

### 3. Mitochondrial Cofactors (3 Candidates)
- **5-Aminolevulinic Acid with Sodium Ferrous Citrate** (`PMID: 38256062`, 2024) — Heme-biosynthesis cofactor complex (25 mg/d 5-ALA, crossover, n=14) improving oxidative redox balance (BAP and BAP/d-ROMs) at high-intensity exercise threshold. Distinct mitochondrial relevance is also reflected in a Phase III Leigh syndrome withdrawal trial (`PMID: 42467686`, 2026).
- **Pantethine (Coenzyme A Precursor)** (`PMID: 24600231`, 2014) — Bioactive vitamin B5 disulfide dimer (600–900 mg/d, n=32 triple-blind) reducing LDL-C, total cholesterol, and non-HDL-C vs placebo. Supported by a multicenter dyslipidemia trial vs CoA (`PMID: 26350816`, n=216).
- **Glycine Propionyl-L-Carnitine (GPLC)** (`PMID: 20209464`, 2009) — Glycine-bonded propionyl-L-carnitine derivative lowering malondialdehyde (1–3 g/d) and raising resting nitric oxide (3 g/d) over 8 weeks of aerobic training (n=30).

### 4. Organic Acids (2 Candidates)
- **Anhydrous Enol-Oxaloacetate (OAA)** (`PMID: 41132887`, 2025) — Krebs-cycle intermediate tested in a 90-day DB-PC RCT (n=82, 2,000 mg/d) in ME/CFS, improving cognition at day 60 and upright activity modestly at day 30, though day-90 responder rates did not reach significance (p=0.10).
- **Inulin-Propionate Ester (IPE)** (`PMID: 30971437`, 2019) — Targeted colonic propionate delivery ester (20 g/d, crossover, n=12) improving HOMA2 insulin resistance and lowering IL-8 vs cellulose. Complements an earlier weight-maintenance RCT (`PMID: 25500202`).

### Methodological Caveats
Several entries rest on pilot-scale samples (n=12–32) or single-region cohorts; replication in larger, diverse aging populations is warranted. Reserve candidates verified in PubMed (`34208742` bis-hexanoyl (R)-1,3-butanediol; `30455639` homotaurine) remain available for subsequent waves.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Guanidinoacetic Acid (GAA)",
      "pmid": "42669527",
      "rationale": "Immediate endogenous creatine precursor evaluated in an 8-week double-blind pilot RCT in older adults (>=65 y, n=25 enrolled, 21 completed; 2.0 g/d vs equimolar creatine), improving handgrip strength (time-by-treatment p=0.04"
    },
    {
      "name": "Inositol-Stabilized Arginine Silicate (Nitrosigine)",
      "pmid": "34959823",
      "rationale": "Bioavailable arginine-silicate-inositol complex that significantly improved total RBANS and immediate memory scores 60 minutes after a single 1.5 g dose versus placebo (p<0.05) in a randomized double-blind crossover trial (n=19 healthy"
    },
    {
      "name": "Ornithine Alpha-Ketoglutarate (OKG)",
      "pmid": "7976777",
      "rationale": "Amino-acid and Krebs-cycle organic-acid salt tested at 10 g/d for 2 months in a two-centre double-blind RCT of ambulatory elderly convalescents (194 enrolled, 185 analyzed), significantly improving appetite, body weight, independence, and"
    },
    {
      "name": "Beta-Lactolin (GTWY Tetrapeptide)",
      "pmid": "39379481",
      "rationale": "Whey-derived Gly-Thr-Trp-Tyr bioactive tetrapeptide tested in a 6-week double-blind RCT (n=60 adults aged 45-64 y; 1.6 mg/d), significantly improving trait anxiety (p=0.046), perceived stress (p=0.043), SF-36 vitality/mental health scores,"
    },
    {
      "name": "Alpha-s1 Casein Hydrolysate (Lactium)",
      "pmid": "31252661",
      "rationale": "Bioactive casein decapeptide hydrolysate evaluated in a 4-week double-blind placebo-controlled crossover RCT (n=48 adults with mild-to-moderate sleep disturbance), improving sleep diary metrics and 4-week actigraphy sleep efficiency, while"
    },
    {
      "name": "Bonito Elastin Peptide (VGPG Elastin)",
      "pmid": "38481080",
      "rationale": "Marine elastin-derived bioactive peptide tested at 100 mg/d for 12 weeks in a double-blind RCT (N=100 Korean adults), improving wrinkle depth/roughness/volume parameters, skin hydration, and melanin index versus placebo with no"
    },
    {
      "name": "Valyl-Tyrosine (Sardine Dipeptide)",
      "pmid": "10962520",
      "rationale": "Short-chain ACE-inhibitory dipeptide from sardine muscle hydrolysate given at 3 mg twice daily for 4 weeks in a double-blind RCT (n=29 high-normal/mild hypertensive adults), reducing SBP/DBP by 9.3/5.2 mmHg (p<0.001) while decreasing"
    },
    {
      "name": "5-Aminolevulinic Acid with Sodium Ferrous Citrate",
      "pmid": "38256062",
      "rationale": "Mitochondrial heme-biosynthesis cofactor pairing 5-ALA (25 mg/d) with sodium ferrous citrate for 4 weeks per arm in a double-blind crossover RCT (n=14 healthy adults), improving biological antioxidant potential (BAP) and BAP/d-ROMs redox"
    },
    {
      "name": "Pantethine (Coenzyme A Precursor)",
      "pmid": "24600231",
      "rationale": "Dimeric bioactive vitamin B5 derivative supplying CoA for mitochondrial metabolism; in a 16-week triple-blind diet-controlled RCT (n=32; 600-900 mg/d), it lowered LDL-C (p=0.006), total cholesterol (p=0.040), and non-HDL-C (p=0.042) versus"
    },
    {
      "name": "Glycine Propionyl-L-Carnitine (GPLC)",
      "pmid": "20209464",
      "rationale": "Glycine-bonded propionyl-L-carnitine derivative evaluated across 8 weeks of supervised aerobic training in a double-blind RCT (n=30; 1 or 3 g/d vs placebo), lowering malondialdehyde at both doses (p<0.05) and increasing resting nitric"
    },
    {
      "name": "Anhydrous Enol-Oxaloacetate (OAA)",
      "pmid": "41132887",
      "rationale": "Krebs-cycle mitochondrial organic acid evaluated at 2,000 mg/d in a 90-day double-blind controlled trial in ME/CFS (n=82), showing improved cognitive performance peaking at day 60 (p=0.034) and modestly higher upright activity time at day"
    },
    {
      "name": "Inulin-Propionate Ester (IPE)",
      "pmid": "30971437",
      "rationale": "Targeted colonic delivery ester for the short-chain organic acid propionate (20 g/d for 42 days per arm, crossover RCT, n=12 adults with overweight/obesity), improving HOMA2 insulin resistance versus cellulose (1.23 vs 1.59, p=0.001) and"
    }
  ]
}
```