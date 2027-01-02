<!-- task_key=supplement_evidence_audit:whey_derived_bioactive_peptide_nop_47 | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Whey-Derived Bioactive Peptide (NOP-47)

**Verdict:** `TIER_3` (Preliminary / limited human evidence) | **Category:** `cardio`

### 1. Identity & Scope
NOP-47 is a proprietary bioactive peptide fraction isolated from bovine whey protein hydrolysate (Glanbia Nutritionals). Only its amino acid profile is published in PubMed/PMC records; specific peptide sequences and molecular weight distribution are undisclosed. This audit evaluates NOP-47 directly, separates it from general intact whey protein trials, and excludes retracted whey-peptide literature.

### 2. Human Clinical Evidence
PubMed search (`"NOP-47" OR "NOP47"`) identifies only **two human intervention studies**, both randomized placebo-controlled crossover trials from one research group (Ballard et al., total **n = 41**). ClinicalTrials.gov lists **zero** trials for NOP-47, and no independent replication has appeared since 2013.

- **Ballard et al., 2009 (`PMID: 19624856`, *Nutr J* 8:34):** Crossover RCT in 20 healthy adults (10M/10W; 25 ± 5 y; BMI 24.3 ± 2.3 kg/m²) taking 5 g/day NOP-47 or placebo for 2 weeks (2-week washout), then 2-h acute testing after 5 g. Brachial artery FMD rose from 7.8% baseline to 8.9%, 9.9%, and 9.0% at 30, 60, and 90 min (placebo: 7.7% to 7.5%, 7.2%, 7.6%; time × trial P < 0.0001). Reactive hyperemia forearm blood flow at 120 min rose from 27.3 ± 7.6 to 29.9 ± 7.8 %/min (placebo unchanged at 27.2; P = 0.008). **Key limits:** funded/supplied by Glanbia Nutritionals; **severe unblinding** (all but one subject, 19/20, identified NOP-47); no blood pressure change at 2 weeks; unchanged inflammatory markers; plasma total nitrites/nitrates *decreased* at 120 min (−18% NOP-47 vs −25% placebo).
- **Ballard et al., 2013 (`PMID: 22691263`, *Br J Nutr* 109(5):882–893):** Acute crossover RCT in 21 overweight middle-aged adults with impaired FMD (55 ± 1.3 y SEM; BMI 27.8 ± 0.6 kg/m²; baseline FMD 3.7 ± 0.4%). A single 5 g dose raised FMD to 4.6 ± 0.5% (30 min) and 5.1 ± 0.5% (120 min; time × trial P < 0.05), exceeding placebo at 120 min (4.3 ± 0.5%). **No between-trial differences** occurred in plasma NO• metabolites, prostacyclin metabolites, or endothelin-1.

**Integrity Warning (Retraction):** The widely cited Pins & Keenan (2006) whey-peptide hypertension RCT (−8.0/−5.5 mmHg claimed) was formally **retracted for falsified data and misrepresented credentials** (`PMID: 31876993`, *J Clin Hypertens* 2019). It is excluded from evidence.

**Broader Whey Context (Not NOP-47-Specific):** Meta-analyses of general whey/milk protein show modest FMD gain (`PMID: 34511143`: 6 trials, WMD +1.09%, 95% CI 0.17–2.01, P = 0.01; null AIx, PWV, and NO) and modest SBP reduction (`PMID: 37419751`: 18 RCTs, n = 1,177, WMD −1.54 mmHg, P = 0.021; DBP null except >30 g/day). Recent reviews (`PMID: 40289962`; `PMID: 41829181`) highlight translational barriers: peptide variability, uncharacterized bioavailability, and weak study designs. Neither NOP-47 trial abstract reports a protein-matched intact whey comparator.

### 3. Oral Bioavailability & First-Pass Metabolism
In `PMID: 22691263`, 5 g NOP-47 rapidly raised plasma amino acids (30 min, P < 0.05) and serum insulin (15, 30, and 60 min, P < 0.001), indicating swift GI digestion and absorption. However, **no human PK data** (intact peptide quantification, Cmax, AUC, half-life) exist. Dietary oligopeptides undergo extensive brush-border hydrolysis and hepatic first-pass amino acid metabolism. With unchanged circulating vasoactive markers, acute FMD gains may reflect insulin/amino acid signaling or unmeasured local endothelial effects rather than intact circulating peptides.

### 4. Regulatory Limits, LiverTox & Interactions
- **EFSA / NIH ULs:** No compound-specific UL or authorized EU/EFSA health claim exists for NOP-47.
- **LiverTox & Hepatic Safety:** Absent from NIDDK *LiverTox* (NBK547852). Zero adverse events occurred in the 2-week trial (`PMID: 19624856`), and a 65-RCT milk-protein meta-analysis (`PMID: 40471664`) found no significant ALT/AST changes. Multi-ingredient pre-workout blends pose separate confounding risks.
- **Allergy & Contraindications:** Cow's milk whey origin—contraindicated in IgE-mediated milk allergy (`PMID: 40289962`). Caution in severe CKD and glycemic/insulin sensitivity.
- **Class-Based Drug Interactions:** Separate from levodopa (LAT1 competition), oral bisphosphonates (e.g., alendronate), and tetracyclines/fluoroquinolones (possible calcium chelation).

### 5. Tier Justification
A reproducible acute surrogate FMD signal and benign food-derived profile exclude `TIER_4`. However, only two small single-group trials (n = 41), industry funding, severe unblinding (19/20 in 2009), unconfirmed NO mechanism, missing protein-matched control, and >13 years without replication or hard endpoints preclude `TIER_1` or `TIER_2`. Verdict: **`TIER_3`**.

```json
{
  "id": "whey_derived_bioactive_peptide_nop_47",
  "tier": 3,
  "category": "cardio",
  "name_fr": "Peptide bioactif de lactosérum (NOP-47)",
  "name_en": "Whey-Derived Bioactive Peptide (NOP-47)",
  "subtitle_fr": "Extrait propriétaire de peptides de whey : signal endothélial aigu sur 2 petits essais, sans réplication indépendante ni essai long terme",
  "subtitle_en": "Proprietary whey peptide extract: acute endothelial dilation signal in 2 small RCTs, lacking independent replication or long-term data",
  "verdict_fr": "Preuve humaine préliminaire (Palier 3) : seuls 2 petits essais croisés (n=41) montrent une hausse aiguë de la vasodilatation endothéliale (FMD), sans réplication depuis 2013 ni bénéfice clinique prouvé.",
  "verdict_en": "Preliminary human evidence (Tier 3): only 2 small crossover RCTs (n=41) show an acute rise in endothelial dilation (FMD), with no replication since 2013 and no proven clinical cardiovascular outcomes.",
  "profile_fr": "Le NOP-47 est une fraction propriétaire d'hydrolysat de protéines de lactosérum (whey) développée par Glanbia Nutritionals et commercialisée dans certains compléments pré-entraînement. Contrairement à un peptide pur synthétique, il s'agit d'un mélange non intégralement caractérisé publiquement (seul son profil en acides aminés est publié). Il est promu pour stimuler la vasodilatation dépendante de l'endothélium et la perfusion musculaire. Les preuves disponibles ne permettent pas de démontrer une supériorité sur 5 g de whey ordinaire ni un bénéfice anti-âge cardiovasculaire durable. À noter : un célèbre essai antérieur sur des peptides de whey et la tension artérielle (Pins & Keenan 2006) a été rétracté pour falsification de données (PMID 31876993) et doit être exclu.",
  "profile_en": "NOP-47 is a proprietary fraction of whey protein hydrolysate developed by Glanbia Nutritionals and marketed mainly in sports pre-workout blends. Unlike a single isolated synthetic peptide, it is a hydrolysate mixture whose exact active peptide sequences are not publicly disclosed in PubMed records (only amino acid composition is reported). It is promoted for endothelium-dependent vasodilation and muscle blood flow. Available data do not establish superiority over 5 g of standard whey protein or durable cardiovascular aging benefits. Importantly, a frequently cited earlier whey-peptide blood pressure trial (Pins & Keenan 2006) was formally retracted for falsified data (PMID 31876993) and must be excluded.",
  "dose_form_fr": "Les deux essais cliniques humains ont utilisé une dose orale unique ou quotidienne de 5 g/jour de poudre de NOP-47 dissoute dans l'eau (jusqu'à 2 semaines dans l'essai de 2009). Aucune courbe dose-réponse, aucune forme standardisée galénique indépendante et aucune étude chronique au-delà de 2 semaines n'ont été publiées. À titre de comparaison, les méta-analyses sur la protéine de lactosérum entière montrent de légères baisses tensionnelles surtout au-delà de 30 g/jour (PMID 37419751), très loin de la dose testée pour le NOP-47. Prise potentielle 30 à 60 minutes avant un effort si testée individuellement, en vérifiant l'absence d'additifs stimulants dans les mélanges commerciaux.",
  "dose_form_en": "Both human clinical trials administered 5 g/day of oral NOP-47 powder dissolved in water (single acute dose in 2013; 2 weeks daily before acute testing in 2009). No dose-response curve, no independently standardized commercial peptide specification, and no chronic trials exceeding 2 weeks exist. For context, meta-analyses of intact whey protein report modest blood pressure reductions primarily above 30 g/day (PMID 37419751), well above the 5 g NOP-47 dose. Consumers evaluating commercial products should verify ingredient transparency, as NOP-47 often appears inside multi-ingredient pre-workout blends containing stimulants or unstudied botanicals.",
  "safety_fr": "Aucun effet indésirable n'a été rapporté lors de l'essai de 2 semaines à 5 g/jour (PMID 19624856). Aucune limite supérieure tolérable (UL) n'est fixée par l'EFSA ou le NIH, et aucune allégation de santé EFSA n'est autorisée pour le NOP-47. Étant issu du lait de vache, il est contre-indiqué en cas d'allergie IgE aux protéines de lait (PMID 40289962) ; prudence en cas d'intolérance au lactose (traces possibles) ou d'insuffisance rénale sévère (apport protéique). La forte hausse insulinique postprandiale observée (PMID 22691263) mérite attention en contexte de dysglycémie. Interactions potentielles de classe : espacer de la lévodopa (compétition LAT1), des bisphosphonates oraux (ex. alendronate) et des tétracyclines/fluoroquinolones (chélation calcique résiduelle possible).",
  "safety_en": "No adverse events were reported during the 2-week trial at 5 g/day (PMID 19624856). Neither EFSA nor NIH has established a Tolerable Upper Intake Level (UL), and no EU/EFSA health claim is authorized for NOP-47. Because it derives from cow's milk whey, it is contraindicated in IgE-mediated cow's milk protein allergy (PMID 40289962); caution is warranted for residual lactose sensitivity and severe chronic kidney disease. The pronounced postprandial insulin surge observed acutely (PMID 22691263) warrants consideration in glycemic sensitivity. Class-based oral drug interactions apply: separate from levodopa (LAT1 competition), oral bisphosphonates (e.g., alendronate), and tetracycline/fluoroquinolone antibiotics (possible cation chelation).",
  "human_evidence_fr": "Deux seuls essais randomisés croisés issus de la même équipe (Ballard et al., n=41 au total) évaluent spécifiquement le NOP-47 ; aucun essai n'est enregistré sur ClinicalTrials.gov. En 2009 (PMID 19624856 ; n=20 jeunes sains, 5 g/j × 2 sem., financé par Glanbia), la FMD brachiale a augmenté après ingestion (8,9 %, 9,9 % et 9,0 % à 30/60/90 min vs 7,8 % basal ; placebo 7,7 %→7,2–7,6 %, P<0,0001) et l'hyperhémie réactive a monté à 120 min (P=0,008), mais 19/20 sujets ont identifié le produit actif (rupture d'aveugle), sans baisse de pression artérielle ni hausse de nitrites/nitrates (-18 % vs -25 %). En 2013 (PMID 22691263 ; n=21 adultes en surpoids, 55 ans, dose aiguë 5 g), la FMD a crû à 120 min (5,1 % vs 4,3 % placebo, P<0,05), sans variation du NO•, de la prostacycline ou de l'endothéline-1. Les méta-analyses sur la whey entière montrent un effet modeste sur la FMD (+1,09 %, PMID 34511143) mais pas spécifique au NOP-47.",
  "human_evidence_en": "Only two randomized crossover trials from the same research group (Ballard et al., total n=41) test NOP-47 specifically; ClinicalTrials.gov lists zero trials. In 2009 (PMID 19624856; n=20 healthy adults, 5 g/d × 2 wk, Glanbia-funded), acute FMD rose at 30/60/90 min (8.9%, 9.9%, 9.0% vs 7.8% baseline; placebo 7.7% to 7.2–7.6%, P<0.0001) and reactive hyperemia increased at 120 min (P=0.008), yet 19/20 participants correctly identified NOP-47 (severe unblinding), blood pressure was unchanged, and total nitrites/nitrates fell (-18% vs -25%). In 2013 (PMID 22691263; n=21 overweight adults, mean 55 y, acute 5 g), FMD improved at 120 min (5.1% vs 4.3% placebo, P<0.05) with no change in plasma NO•, prostacyclin, or endothelin-1. Whole-whey meta-analyses show modest FMD gains (+1.09%, PMID 34511143), not specific to NOP-47.",
  "pk_liver_fr": "Après ingestion aiguë de 5 g de NOP-47, les acides aminés plasmatiques augmentent dès 30 min (P<0,05) et l'insuline sérique s'élève significativement à 15, 30 et 60 min (P<0,001 ; PMID 22691263), témoignant d'une digestion et d'une absorption rapides. Cependant, aucune étude pharmacocinétique humaine (Cmax, AUC, demi-vie, peptides intacts circulants) n'a été publiée pour le NOP-47 : comme la plupart des peptides alimentaires, la majorité est probablement hydrolysée par les peptidases intestinales et métabolisée lors du premier passage hépatique. Le mécanisme vasculaire aigu reste incertain (rôle possible de l'insuline ou des acides aminés plutôt que du NO circulant). Côté foie, les protéines/peptides de lactosérum ne figurent pas dans la base NIDDK LiverTox, et une méta-analyse de 65 essais (PMID 40471664) confirme l'absence d'impact significatif sur les transaminases ALAT et ASAT.",
  "pk_liver_en": "Following acute ingestion of 5 g NOP-47, plasma amino acids rise by 30 min (P<0.05) and serum insulin increases sharply at 15, 30, and 60 min (P<0.001; PMID 22691263), confirming rapid gastrointestinal digestion and absorption. However, no human pharmacokinetic study (Cmax, AUC, half-life, intact circulating peptides) exists for NOP-47: like most dietary oligopeptides, hydrolysis by intestinal brush-border peptidases and hepatic first-pass amino acid metabolism likely limit intact systemic exposure. Because circulating NO•, prostacyclin, and endothelin-1 were unchanged, vasodilation may reflect rapid amino acid/insulin signaling rather than direct peptide-driven NO synthesis. For liver safety, whey proteins/peptides are absent from NIDDK LiverTox, and a 65-RCT milk-protein meta-analysis (PMID 40471664) shows no significant effect on ALT or AST.",
  "pmids": [
    "19624856",
    "22691263",
    "31876993",
    "34511143",
    "37419751",
    "40471664",
    "40289962",
    "41829181"
  ],
  "refs": [
    {
      "label": "Ballard et al. 2009 (Nutr J) — NOP-47 2-week crossover RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19624856/"
    },
    {
      "label": "Ballard et al. 2013 (Br J Nutr) — NOP-47 acute crossover RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22691263/"
    },
    {
      "label": "Retraction Notice 2019 (J Clin Hypertens) — Pins & Keenan 2006",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31876993/"
    },
    {
      "label": "Hajizadeh-Sharafabad et al. 2022 (Br J Nutr) — Whey & vascular meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34511143/"
    },
    {
      "label": "Mohammadi et al. 2026 (Nutr Rev) — Milk protein, BP & ALT/AST meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40471664/"
    },
    {
      "label": "NIDDK LiverTox Database (NCBI Bookshelf)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK547852/"
    }
  ]
}
```