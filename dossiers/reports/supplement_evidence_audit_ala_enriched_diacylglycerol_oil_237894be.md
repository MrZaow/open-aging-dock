<!-- task_key=supplement_evidence_audit:ala_enriched_diacylglycerol_oil | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence-Based Audit: ALA-Enriched Diacylglycerol Oil (`ala_enriched_diacylglycerol_oil`)

**Verdict: TIER_3** (Preliminary / Niche Cardiometabolic Evidence — Single-Sponsor Bias & Process-Contaminant Caveats)
**Primary Category:** `cardio`

### 1. Compound Identity & Rationale
ALA-enriched diacylglycerol (ALA-DAG) oil is a structured edible lipid containing >80% diacylglycerols (chiefly *sn*-1,3-DAG) and >50% alpha-linolenic acid (ALA, 18:3 n-3), plus oleic and linoleic acids (PMID 28465188; PMID 29859764). *Disambiguation:* ALA denotes plant alpha-linolenic acid, not unrelated alpha-lipoic acid.

### 2. Human Clinical Evidence (RCTs & Meta-Analyses)
Live PubMed searches identified 7 human double-blind RCTs and 3 rodent GLP safety studies on ALA-DAG oil:

- **Saito 2017 (*Obesity*, PMID 28851088):** 12-wk parallel DB-RCT (`n=114`; 2.5 g/d). Reduced visceral fat area (VFA), BMI, and fasting TG vs ALA-TAG (`P<0.05`); safety labs unchanged.
- **Saito 2016 (*J Oleo Sci*, PMID 27321122):** 12-wk parallel DB-RCT (`n=177` completed; 2.5 g/d). Lower VFA, body weight, and waist circumference vs TAG; no AE excess.
- **Ando 2017 (*Nutr Res*, PMID 29246284):** 4-wk crossover DB-RCT (`n=17`, BMI 25.7±2.0, 4-wk washout, 2.5 g/d). Higher breath ¹³CO₂ recovery (`17.0±4.5%` vs `14.1±5.9%`) and lower VFA (`102.9±51.9` vs `110.9±51.7 cm²`, `P<0.05`) vs ALA-TAG.
- **Yamanaka 2016 (*J Nutr Sci Vitaminol*, PMID 28202845):** Single-dose crossover DB-RCT (`n=38`; 0, 1.25, 2.50 g). Postprandial TG (0–6 h) fell at 2.50 g (not 1.25 g), strongest if BMI ≥25 or insulin >10 µU/mL (lower apoB).
- **Ando 2016 & 2017 (*J Oleo Sci*, PMID 27430386; PMID 28154349):** Two 14-day crossover DB-RCTs (`n=19`, `n=16`, 2.5 g/d) showing higher fat oxidation and energy expenditure vs TAG.
- **Fukagawa 2026 (*Sci Rep*, PMID 41495414):** 8-wk parallel DB-RCT (`n=60`, 2.5 g/d). Higher cheek hydration, reduced nasal congestion/itchiness, and lower mite-specific IgE vs placebo; facial redness improved in mite-sensitized subgroup.

**Key Limitations:** No systematic review or meta-analysis isolates ALA-DAG (only broader DAG reviews/meta-analyses: PMID 31418288; PMID 32609800). **Every ALA-DAG-specific RCT and safety paper lists Kao Corporation as first-author affiliation** (PMID 41495414 declares "no competing interests" despite Kao affiliation). Zero independent replications, zero trials >12 weeks, zero non-Japanese ALA-DAG cohorts, and zero hard CVD, mortality, or aging outcomes exist.

### 3. Oral Bioavailability, Gut/Liver First-Pass & Mechanism
Pancreatic hydrolysis of 1,3-DAG yields free fatty acids and 1- or 3-monoacylglycerol (not 2-MAG), slowing enterocyte TG re-esterification and chylomicron assembly, explaining attenuated postprandial lipemia (PMID 28202845). Rodent studies report up-regulated intestinal/hepatic beta-oxidation (PMID 12368389; PMID 15863369). Yet a catheterized-pig study found DAG oil did **not** raise portal-vein NEFA transport despite lower postprandial lipids (PMID 16772440). Human PK data on absolute bioavailability, first-pass hepatic clearance, or superior ALA-to-EPA/DHA conversion are absent.

### 4. Regulatory Limits, Hepatotoxicity, Contaminants & Interactions
- **DRVs & ULs:** No ALA-DAG-specific DRV exists. For total ALA, EFSA (2010, doi:10.2903/j.efsa.2010.1461) sets an AI of **0.5% energy**, and NIH ODS/IOM sets **1.6 g/d (men)** and **1.1 g/d (women)**; **neither sets a UL**.
- **LiverTox & GLP Toxicology:** No LiverTox DILI listing exists for ALA or ALA-DAG (distinct from alpha-lipoic acid). Rat GLP studies show 90-day NOAELs of **2,916 / 3,326 mg/kg/d** (M/F; PMID 29859764), embryo-fetal NOAEL of **4,715 mg/kg/d** (PMID 30009862), and no tongue/GI tumor promotion over 30 weeks up to 55,000 ppm (PMID 28465188).
- **Glycidyl Fatty Acid Esters (GEs):** DAGs promote GE formation during high-heat deodorization (>200 °C). GEs hydrolyze in the gut to **glycidol**, a genotoxic carcinogen (positive bacterial mutagenicity, PMID 22921352). Prior Econa/Enova DAG oils were voluntarily suspended over GE concerns. EFSA (2016, doi:10.2903/j.efsa.2016.4426) set no TDI (MoE ≥25,000 benchmark); EU Reg. (EU) 2023/915 caps GEs (as glycidol) at **1,000 µg/kg** in consumer vegetable oils.
- **Interactions:** No CYP450 interactions documented. High-dose n-3 PUFAs carry a theoretical additive bleeding risk with **warfarin** (monitor INR on major intake changes).

### 5. Grade Justification
**TIER_3** balances consistent short-term surrogate signals (VFA, postprandial TG, fat oxidation) across 7 DB-RCTs and benign rat GLP toxicology against 100% single-manufacturer authorship, absent independent replication or hard aging outcomes, and mandatory batch-level GE quality control.

```json
{
  "id": "ala_enriched_diacylglycerol_oil",
  "tier": 3,
  "category": "cardio",
  "name_fr": "Huile de diacylglycérol enrichie en ALA",
  "name_en": "ALA-Enriched Diacylglycerol Oil",
  "subtitle_fr": "Lipide structuré (1,3-DAG >80 %, ALA >50 %) ciblant graisse viscérale et triglycérides ; essais monopolisés par un industriel",
  "subtitle_en": "Structured lipid (>80% 1,3-DAG, >50% ALA) for visceral fat and triglycerides; all human RCTs are single-sponsor trials",
  "verdict_fr": "Niveau 3 (données préliminaires, niche cardiométabolique). Sept essais contrôlés randomisés en double aveugle chez l'adulte rapportent à 2,5 g/jour des baisses significatives de la graisse viscérale, des triglycérides postprandiaux ou à jeun et une hausse de l'oxydation lipidique, y compris face à un triacylglycérol riche en ALA (ALA-TAG). Toutefois, 100 % des essais humains et toxicologiques spécifiques proviennent du même industriel (Kao Corporation), sans réplication académique indépendante, sans méta-analyse dédiée, sur des durées courtes (1 dose à 12 semaines) et sans critère dur de longévité ou cardiovasculaire. L'historique des esters glycidyliques impose un contrôle analytique strict des lots.",
  "verdict_en": "Tier 3 (preliminary, niche cardiometabolic evidence). Seven double-blind human RCTs report that 2.5 g/day modestly lowers visceral fat area, fasting or postprandial triglycerides, and increases dietary fat oxidation—even outperforming ALA-enriched triacylglycerol (ALA-TAG) in comparator trials. However, 100% of product-specific human RCTs and toxicology studies carry Kao Corporation as the first-author affiliation, with zero independent replication, no dedicated meta-analysis, short follow-up (single dose to 12 weeks), and no hard cardiovascular or longevity endpoints. Prior glycidyl-ester concerns in refined DAG oils further require strict batch-level contaminant verification.",
  "profile_fr": "Huile structurée composée majoritairement (>80 %) de diacylglycérols — principalement l'isomère 1,3-diacyl-sn-glycérol (1,3-DAG) — estérifiés à >50 % par de l'acide alpha-linolénique (ALA, oméga-3 végétal 18:3 n-3), aux côtés d'acides oléique et linoléique. Contrairement à l'huile de lin ou de périlla standard (triacylglycérol, TAG), sa géométrie 1,3-DAG modifie la digestion et la ré-estérification entérocytaire. Ne pas confondre l'acronyme ALA (acide alpha-linolénique) avec l'acide alpha-lipoïque, molécule totalement distincte.",
  "profile_en": "A structured edible oil containing >80% diacylglycerols—predominantly the 1,3-diacyl-sn-glycerol (1,3-DAG) isomer—enriched with >50% alpha-linolenic acid (ALA, plant n-3 PUFA 18:3), alongside oleic and linoleic acids. Unlike conventional flaxseed or perilla oils (triacylglycerol, TAG), the 1,3-DAG backbone alters intestinal hydrolysis and enterocyte re-esterification. Note: here ALA denotes alpha-linolenic acid, not the unrelated antioxidant alpha-lipoic acid.",
  "dose_form_fr": "Dose testée dans tous les essais positifs : 2,5 g/jour d'huile ALA-DAG par voie orale (en prise unique pour l'effet postprandial ou quotidiennement au repas pendant 2 à 12 semaines). La dose de 1,25 g/jour s'est révélée inefficace sur les triglycérides postprandiaux (PMID 28202845). Aucune valeur nutritionnelle de référence propre à l'ALA-DAG n'existe. Pour l'ALA total : apport satisfaisant (AS) EFSA de 0,5 % de l'énergie totale (2010) ; NIH/IOM de 1,6 g/j (hommes) et 1,1 g/j (femmes). Aucune limite supérieure (UL) fixée par l'EFSA ou le NIH. Exiger un certificat d'analyse garantissant un taux d'esters glycidyliques conforme au plafond UE (1 000 µg/kg, exprimés en glycidol).",
  "dose_form_en": "Standard clinical dose across positive trials: 2.5 g/day of oral ALA-DAG oil (single dose for acute postprandial lipemia, or daily with meals for 2–12 weeks). A lower 1.25 g/day dose failed to suppress postprandial triglycerides (PMID 28202845). No dedicated dietary reference value exists for ALA-DAG itself. For total ALA, EFSA (2010) sets an Adequate Intake (AI) of 0.5% of total energy, and NIH/IOM sets 1.6 g/day (men) and 1.1 g/day (women); neither EFSA nor NIH establishes a Tolerable Upper Intake Level (UL). Require third-party batch testing confirming glycidyl fatty acid esters below the EU cap (1,000 µg/kg as glycidol).",
  "safety_fr": "Dans les essais humains (<=12 semaines), la tolérance biologique et la fréquence d'effets indésirables n'ont pas différé du témoin TAG/ALA-TAG. Aucune fiche d'hépatotoxicité n'associe l'ALA ou l'ALA-DAG à des lésions hépatiques dans LiverTox (à distinguer de l'acide alpha-lipoïque). Chez le rat (GLP), les NOAEL atteignent 2 916/3 326 mg/kg/j à 90 jours (PMID 29859764) et 4 715 mg/kg/j en embryo-fœtal (PMID 30009862), sans promotion tumorale digestive à 30 semaines (PMID 28465188). Point critique : les DAG sont des précurseurs d'esters glycidyliques (GE) lors de la désodorisation à haute température ; l'EFSA (2016) juge le glycidol génotoxique et cancérogène (aucune DJA, approche MoE >=25 000), plafond UE 1 000 µg/kg (Règl. 2023/915). Risque théorique hémorragique avec la warfarine à forte dose d'oméga-3 (surveiller l'INR).",
  "safety_en": "Short-term human trials (<=12 weeks) reported no difference in hematology, clinical chemistry, urinalysis, or adverse events versus TAG/ALA-TAG controls. Neither ALA nor ALA-DAG has a LiverTox entry for drug-induced liver injury (distinct from alpha-lipoic acid). Rat GLP toxicology showed 90-day NOAELs of 2,916 mg/kg/d (males) and 3,326 mg/kg/d (females; PMID 29859764), embryo-fetal NOAEL of 4,715 mg/kg/d (PMID 30009862), and no digestive tumor promotion over 30 weeks (PMID 28465188). Critical manufacturing risk: DAGs form glycidyl fatty acid esters (GEs) during high-heat deodorization; EFSA (2016) deems hydrolyzed glycidol genotoxic/carcinogenic (no TDI; MoE >=25,000 benchmark; EU ML 1,000 µg/kg under Reg. 2023/915). High-dose n-3 oils carry a theoretical additive bleeding risk with warfarin (monitor INR).",
  "human_evidence_fr": "Sept ECR en double aveugle (tous affiliés à Kao Corporation, adultes japonais) : 1) Saito 2017 (n=114, 12 sem., 2,5 g/j) : baisse significative de la graisse viscérale (VFA), de l'IMC et des triglycérides à jeun vs ALA-TAG (PMID 28851088). 2) Saito 2016 (n=177 analysés, 12 sem., 2,5 g/j) : baisse de VFA, poids et tour de taille vs TAG (PMID 27321122). 3) Ando 2017 (n=17 croisé, 4 sem.) : oxydation lipidique 13CO2 17,0±4,5 % vs 14,1±5,9 % et VFA 102,9 vs 110,9 cm2 vs ALA-TAG (PMID 29246284). 4) Yamanaka 2016 (n=38 croisé, dose unique) : baisse des TG postprandiaux à 2,5 g (pas à 1,25 g), plus marquée si IMC >=25 ou insuline >10 µU/mL (PMID 28202845). 5) Deux ECR croisés de 14 j (n=16 et n=19) confirment l'oxydation accrue (PMID 28154349, 27430386). 6) Fukagawa 2026 (n=60, 8 sem.) : meilleure hydratation jugale et baisse des IgE anti-acariens (PMID 41495414). Aucune méta-analyse ni donnée au-delà de 12 semaines.",
  "human_evidence_en": "Seven double-blind RCTs (all Kao-affiliated, Japanese adults): 1) Saito 2017 (n=114, 12 wk, 2.5 g/d): significantly lower visceral fat area (VFA), BMI, and fasting TG vs ALA-TAG (PMID 28851088). 2) Saito 2016 (n=177 completers, 12 wk, 2.5 g/d): lower VFA, body weight, and waist circumference vs TAG (PMID 27321122). 3) Ando 2017 (n=17 crossover, 4 wk): higher 13CO2 fat oxidation (17.0±4.5% vs 14.1±5.9%) and lower VFA (102.9 vs 110.9 cm2) vs ALA-TAG (PMID 29246284). 4) Yamanaka 2016 (n=38 crossover, single dose): 2.50 g (not 1.25 g) blunted 0–6 h postprandial TG, strongest if BMI >=25 or fasting insulin >10 µU/mL (PMID 28202845). 5) Two 14-day crossover trials (n=16, n=19) confirmed higher fat oxidation (PMID 28154349, 27430386). 6) Fukagawa 2026 (n=60, 8 wk): improved cheek hydration and lower mite-specific IgE (PMID 41495414). No independent replication, meta-analysis, or >12-week outcomes exist.",
  "pk_liver_fr": "L'hydrolyse pancréatique du 1,3-DAG libère des acides gras libres et du 1- ou 3-monoacylglycérol (et non du 2-MAG), freinant la ré-estérification en triacylglycérols et l'assemblage des chylomicrons dans la muqueuse intestinale, ce qui atténue le pic triglycéridémique postprandial (PMID 28202845). Chez le rongeur, l'ALA-DAG stimule la bêta-oxydation intestinale et hépatique (PMID 12368389, 15863369) ; toutefois, chez le porc cathétérisé, l'huile DAG n'a pas augmenté le transport portal d'acides gras non estérifiés malgré la baisse des lipides postprandiaux (PMID 16772440). Aucune donnée humaine ne démontre de conversion accrue de l'ALA vers EPA/DHA ni de cinétique de premier passage hépatique spécifique. Les contaminants esters glycidyliques sont quasi totalement hydrolysés en glycidol libre dans le tube digestif (EFSA 2016).",
  "pk_liver_en": "Pancreatic hydrolysis of 1,3-DAG yields free fatty acids plus 1- or 3-monoacylglycerol (rather than 2-MAG), impairing mucosal re-esterification into triacylglycerols and chylomicron secretion, which blunts postprandial hypertriglyceridemia (PMID 28202845). Rodent models show up-regulated small-intestinal and hepatic beta-oxidation genes (PMID 12368389, 15863369), yet a catheterized-pig study found DAG oil did not raise portal-vein nonesterified fatty acid transport despite lowering postprandial lipids (PMID 16772440). Human data quantifying absolute oral bioavailability, hepatic first-pass clearance, or superior ALA-to-EPA/DHA conversion are absent. Any co-occurring glycidyl fatty acid esters undergo extensive gut-lumen hydrolysis to absorbable free glycidol (EFSA 2016).",
  "pmids": [
    "28851088",
    "27321122",
    "29246284",
    "28202845",
    "27430386",
    "41495414",
    "29859764",
    "22921352"
  ],
  "refs": [
    {
      "label": "EFSA CONTAM (2016) - Glycidyl esters & MCPD",
      "url": "https://doi.org/10.2903/j.efsa.2016.4426"
    },
    {
      "label": "EU Regulation 2023/915 - Food contaminants (EUR-Lex)",
      "url": "https://eur-lex.europa.eu/eli/reg/2023/915/oj"
    },
    {
      "label": "EFSA NDA (2010) - Dietary Reference Values for fats",
      "url": "https://doi.org/10.2903/j.efsa.2010.1461"
    },
    {
      "label": "NIH ODS - Omega-3 Fatty Acids Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/Omega3FattyAcids-HealthProfessional/"
    },
    {
      "label": "PubMed 28851088 - Saito et al. (2017) Obesity RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28851088/"
    },
    {
      "label": "PubMed 41495414 - Fukagawa et al. (2026) Sci Rep RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41495414/"
    }
  ]
}
```