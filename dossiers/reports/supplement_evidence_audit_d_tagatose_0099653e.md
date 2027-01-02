<!-- task_key=supplement_evidence_audit:d_tagatose | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

### Verdict: TIER_3 — Targeted Sugar-Swap Glycemic Tool, Not a Longevity Supplement

D-Tagatose is a rare ketohexose (C-4 stereoisomer of D-fructose) with ~92% of sucrose's sweetness. Although older papers cited 1.5 kcal/g, the EFSA NDA Panel (2016, *EFSA Journal* 14(11):e04630) set its EU nutrition-labeling energy factor at **3 kcal/g (13 kJ/g)**. Human evidence supports **postprandial glycemic blunting**, not broad cardiometabolic remodeling or geroprotection.

### 1. Human Clinical Evidence

- **Meta-Analysis (PMID 41985675, Osborn et al., *Am J Clin Nutr* 2026; CRD42024567433):** Across 20 controlled adult trials (8 tagatose, 12 allulose; n=1,033), tagatose reduced:
  - Postprandial glucose iAUC: **SMD = -1.03 (-1.36, -0.71)**, moderate certainty.
  - Postprandial insulin: **SMD = -1.05 (-1.61, -0.49)**, moderate certainty.
  - HbA1c: **MD = -0.25% (-0.44, -0.06)**, moderate certainty.
  - Fasting insulin: **MD = -80.40 (-136.96, -23.84)**, very low certainty (units not stated in abstract).
  - **Null pooled outcomes:** Fasting glucose, blood lipids, uric acid, and body composition/BMI.
- **T2D RCTs:** *Ensor 2015 (PMID 27054147)* tested **15 g TID (45 g/day)** in drug-naive T2D vs placebo, reducing HbA1c, fasting glucose, LDL, and total cholesterol (no HDL/TG change). *Ensor 2014 (PMID 25580449)* tested 2.5, 5.0, or 7.5 g TID for 6 months: 5.0 g TID was minimal for within-group HbA1c decline, but **between-group differences were non-significant**. Both appeared in a lower-impact journal (*J Endocrinol Diabetes Obes*).
- **Insulin Resistance Crossover (PMID 35623816, Sambra 2022, NCT04327245):** In 33 women with IR without T2D, a 5 g preload before an OGTT yielded lower C-peptide iAUC than stevia (794 vs 1,033 ng·min/L, P=0.001) and higher 60-min subjective satiety vs water (P<0.05), with no buffet intake change (P=0.06).
- **Oral Care & Gaps:** A 3-RCT systematic review (*PMID 39861422*, 2025) suggests possible *S. mutans* reductions in heterogeneous small cohorts. Zero trials evaluate lifespan, cardiovascular events, cognition, or aging clocks.

### 2. Oral Bioavailability & Hepatic First-Pass

- **Absorption Discrepancy:** Older estimates claim ~20% systemic metabolism, whereas a human ileostomy mass-balance study (**PMID 11124758**, Normén 2001; n=6, 15 g/day) measured **19% (12–31%)** median ileal excretion, corresponding to **81% (69–88%) apparent small-bowel absorption** (+41% wet matter). Unabsorbed sugar undergoes colonic fermentation.
- **Hepatic Phosphate Trapping:** Absorbed D-tagatose is phosphorylated by fructokinase to D-tagatose-1-phosphate, cleared more slowly than fructose-1-phosphate. Human **31P-MRS** (**PMID 11079825**, Buemann 2000; n=5 men, 30 g oral) found ~1 mmol/L D-tagatose-1-phosphate at 30 min, **~12% hepatic ATP depletion (P<0.05)** (resolved by 150 min), and **+17% serum uric acid at 50 min (P<0.05)** (still elevated at 230 min; renal fractional extraction down ~12%), unlike equimolar D-fructose.
- **Acute vs Chronic Uric Acid (PMID 10341162, Saunders 1999; 8 healthy + 8 T2D):** Acute 75 g boluses transiently raised uric acid (60-min peak), whereas **8 weeks of 75 g/day (25 g TID)** did not elevate fasting uric acid, Pi, or Mg.

### 3. Safety, Regulatory Limits, LiverTox & Interactions

- **Limits:** No dedicated EFSA or NIH UL. **JECFA** sets ADI as "not specified"; **FDA** lists GRAS notices (GRN 78, 352, 977); **EU** authorizes it as a Novel Food (EFSA 2016: 3 kcal/g). EU/UK comfort guidance favors **<= 15 g/serving**.
- **GI Tolerance (PMID 10341164, Buemann 1999; n=73 men):** 29–30 g single doses caused **nausea (15.1%)** and **diarrhea (31.5%)**, with persistent flatulence over 15 days without adaptation. At 25 g TID for 8 weeks (PMID 10341162), 7/8 had flatulence and 6/8 diarrhea.
- **LiverTox & Contraindications:** No dedicated **NCBI LiverTox** monograph (NBK547852) and no clinical DILI cases at typical dietary intakes. **Strictly contraindicated in Hereditary Fructose Intolerance (HFI / aldolase B deficiency)** — ADI does not apply. Caution in **gout/hyperuricemia** or significant liver disease at high doses.
- **Drug Interactions:** No confirmed CYP450 interactions; watch additive glycemic lowering with antidiabetics, uric-acid shifts with loop/thiazide diuretics or uricosurics during large acute loads, and altered oral drug absorption from osmotic diarrhea.

```json
{
  "id": "d_tagatose",
  "tier": 3,
  "category": "cardio",
  "name_fr": "D-Tagatose",
  "name_en": "D-Tagatose",
  "subtitle_fr": "Sucre rare hypocalorique (3 kcal/g EFSA) : baisse modeste de la glycémie postprandiale et de l'HbA1c, mais effets digestifs et pic d'acide urique à forte dose",
  "subtitle_en": "Rare low-calorie sugar (EFSA 3 kcal/g): modest postprandial glycemic and HbA1c reductions, limited by GI intolerance and acute high-dose uric acid spikes",
  "verdict_fr": "Niveau 3 (utilité ciblée, non géroprotecteur démontré). La méta-analyse 2026 (Am J Clin Nutr, 8 essais tagatose) montre des baisses de certitude modérée de la glycémie et de l'insulinémie postprandiales ainsi que de l'HbA1c (-0,25 %). Cependant, aucun effet groupé n'est observé sur la glycémie à jeun, les lipides sanguins, l'acide urique à jeun ou la composition corporelle, et aucun essai clinique n'évalue le vieillissement ou la mortalité. Son rôle pertinent reste celui de substitut du saccharose aux repas (5 à 15 g), non d'un complément anti-âge autonome.",
  "verdict_en": "Tier 3 (targeted sugar-swap utility, unproven for longevity). A 2026 Am J Clin Nutr meta-analysis (8 tagatose trials) reports moderate-certainty reductions in postprandial glucose, postprandial insulin, and HbA1c (-0.25%). Yet pooled effects are null for fasting glucose, blood lipids, fasting uric acid, and body composition, with zero aging, cardiovascular-event, or mortality trials. Its practical role is a mealtime sucrose substitute (5–15 g), not a standalone anti-aging supplement.",
  "profile_fr": "Le D-tagatose est un cétohexose naturel rare, stéréoisomère (épimère en C-4) du D-fructose, offrant environ 92 % du pouvoir sucrant du saccharose. L'EFSA (2016) fixe toutefois son facteur de conversion énergétique à 3 kcal/g (13 kJ/g) pour l'étiquetage européen, contre 1,5 kcal/g dans d'anciennes estimations. Il agit surtout en remplaçant les sucres rapides et en atténuant la réponse glycémique postprandiale (ralentissement de l'absorption glucidique, modulation de CCK et GLP-1).",
  "profile_en": "D-Tagatose is a naturally occurring rare ketohexose and C-4 stereoisomer of D-fructose with roughly 92% of sucrose's sweetness. However, EFSA (2016) sets its EU nutrition-labeling metabolizable energy conversion factor at 3 kcal/g (13 kJ/g), double older 1.5 kcal/g estimates. Its main physiological value comes from replacing free sugars and blunting postprandial glycemic excursions alongside modest CCK and GLP-1 signaling.",
  "dose_form_fr": "Poudre cristalline hydrosoluble (sucre de table ou boisson aux repas). Dans les essais sur le diabète de type 2, les schémas testés vont de 5,0 à 7,5 g trois fois par jour (dose minimale active sur l'HbA1c : 5,0 g TID) jusqu'à 15 g TID (45 g/j). Pour limiter ballonnements et diarrhées osmotiques, rester à <= 15 g par prise fractionnée avec les repas (confort alimentaire cité dans les évaluations EU/UK). Absence de limite supérieure dédiée EFSA ou NIH ; DJA JECFA « non spécifiée » et statut FDA GRAS (GRN 78, 352, 977).",
  "dose_form_en": "Water-soluble crystalline powder taken with meals as a sugar substitute or drink preload. T2D clinical trials tested 5.0–7.5 g TID (minimal HbA1c-active dose: 5.0 g TID) up to 15 g TID (45 g/day). To minimize osmotic diarrhea and gas, cap single servings at <= 15 g with meals (practical comfort threshold noted in EU/UK assessments). No dedicated EFSA or NIH tolerable upper intake level (UL) exists; JECFA sets ADI as 'not specified', with FDA GRAS status (GRN 78, 352, 977).",
  "safety_fr": "Tolérance digestive limitante : une dose unique de 29–30 g chez 73 jeunes hommes a causé nausées (15,1 %) et diarrhées (31,5 %), avec flatulences persistantes sans adaptation sur 15 jours. À 25 g TID pendant 8 semaines : flatulences chez 7/8 et diarrhée chez 6/8 sujets. Contre-indication stricte : intolérance héréditaire au fructose (déficit en aldolase B ; la DJA ne s'applique pas). Prudence en cas de goutte ou d'hyperuricémie (pic aigu d'acide urique). Aucune monographie LiverTox dédiée ni DILI clinique signalée à dose usuelle. Interactions théoriques : antidiabétiques (effet additif), diurétiques thiazidiques/de l'anse (acide urique) et transit accéléré pouvant réduire l'absorption de médicaments oraux.",
  "safety_en": "GI intolerance is the primary dose limiter: a 29–30 g single bolus in 73 healthy men caused nausea (15.1%) and diarrhea (31.5%), with persistent flatulence over 15 days without adaptation. At 25 g TID for 8 weeks, 7/8 had flatulence and 6/8 had diarrhea. Strictly contraindicated in hereditary fructose intolerance (aldolase B deficiency; ADI does not apply). Caution in gout/hyperuricemia due to acute uric acid spikes. No dedicated NCBI LiverTox monograph or clinical DILI signal at typical dietary intakes. Potential interactions: additive glycemic lowering with antidiabetics, uric-acid shifts with loop/thiazide diuretics, and altered oral drug absorption from osmotic transit.",
  "human_evidence_fr": "La méta-analyse 2026 (Osborn et al., Am J Clin Nutr ; 20 essais dont 8 tagatose, 1 033 participants) rapporte pour le tagatose : baisse de la glycémie postprandiale (iAUC, DMS = -1,03 [-1,36 ; -0,71]), de l'insulinémie postprandiale (DMS = -1,05 [-1,61 ; -0,49]) et de l'HbA1c (DM = -0,25 % [-0,44 ; -0,06]), certitude modérée, plus une baisse de l'insuline à jeun (DM = -80,40 [-136,96 ; -23,84], certitude très faible), sans effet significatif sur la glycémie à jeun, les lipides, l'acide urique ou la composition corporelle. Un ECR dans le DT2 (15 g TID, Ensor 2015) a réduit HbA1c, LDL et cholestérol total vs placebo ; l'essai de 6 mois (2,5–7,5 g TID, Ensor 2014) n'a pas montré de différence significative inter-groupes sur l'HbA1c. Un essai croisé chez 33 femmes insulinorésistantes (5 g, Sambra 2022) confirme une réponse glycémique neutre vs eau.",
  "human_evidence_en": "The 2026 meta-analysis (Osborn et al., Am J Clin Nutr; 20 controlled trials incl. 8 tagatose trials, 1,033 participants) shows tagatose lowered postprandial glucose (iAUC SMD = -1.03 [-1.36, -0.71]), postprandial insulin (SMD = -1.05 [-1.61, -0.49]), and HbA1c (MD = -0.25% [-0.44, -0.06]), all moderate certainty, plus fasting insulin (MD = -80.40 [-136.96, -23.84], very low certainty). Pooled effects were non-significant for fasting glucose, lipids, uric acid, and body composition. One T2D RCT (15 g TID, Ensor 2015) lowered HbA1c, LDL, and total cholesterol vs placebo, while a 6-month dose-ranging trial (2.5–7.5 g TID, Ensor 2014) showed no statistically significant between-group HbA1c difference. A crossover RCT in 33 insulin-resistant women (5 g, Sambra 2022) showed neutral glycemia vs water.",
  "pk_liver_fr": "Pharmacocinétique humaine débattue : l'étude directe sur sujets iléostomisés (n=6, 15 g/j, Normén 2001) a mesuré une excrétion iléale médiane de 19 % (12–31 %), soit une absorption apparente grêlique de 81 % (69–88 %) et +41 % de matière humide, contredisant les estimations antérieures d'environ 20 % d'absorption/métabolisme systémique. La fraction non absorbée est fermentée dans le côlon. La fraction absorbée est phosphorylée par la fructokinase hépatique en D-tagatose-1-phosphate, dégradé plus lentement que le fructose-1-phosphate. En IRM 31P humaine (n=5, 30 g oral, Buemann 2000), cela induit en 30 min un pic de ~1 mmol/L, une baisse transitoire de l'ATP hépatique (~12 %, résolue à 150 min) et une hausse de l'acide urique sérique de +17 % à 50 min (non normalisée à 230 min). En prise répétée (75 g/j, 8 sem., Saunders 1999), l'uricémie à jeun reste inchangée.",
  "pk_liver_en": "Human absorption data conflict across methods: a direct ileostomy mass-balance study (n=6, 15 g/day, Normén 2001) found median small-bowel excretion of 19% (range 12–31%), implying 81% (69–88%) apparent small-bowel absorption (+41% wet matter), higher than older ~20% systemic-metabolism estimates. Unabsorbed sugar undergoes colonic fermentation. Absorbed D-tagatose undergoes hepatic first-pass phosphorylation by fructokinase to D-tagatose-1-phosphate, cleared more slowly than fructose-1-phosphate. Human 31P-MRS (n=5, 30 g oral, Buemann 2000) detected ~1 mmol/L D-tagatose-1-phosphate within 30 min, ~12% hepatic ATP depletion (resolved by 150 min), and +17% serum uric acid at 50 min (still elevated at 230 min). Repeated dosing (75 g/day, 8 wks, Saunders 1999) did not raise fasting uric acid.",
  "pmids": [
    "41985675",
    "27054147",
    "25580449",
    "35623816",
    "11124758",
    "11079825",
    "10341162",
    "10341164"
  ],
  "refs": [
    {
      "label": "PubMed — Osborn et al. 2026 (Am J Clin Nutr) meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41985675/"
    },
    {
      "label": "PubMed — Ensor et al. 2015 (T2D RCT, 15 g TID)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27054147/"
    },
    {
      "label": "PubMed — Normén et al. 2001 (Am J Clin Nutr, ileostomy PK)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11124758/"
    },
    {
      "label": "PubMed — Buemann et al. 2000 (Metabolism, hepatic 31P-MRS)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11079825/"
    },
    {
      "label": "EFSA Journal 2016 — D-Tagatose energy conversion factor (3 kcal/g)",
      "url": "https://doi.org/10.2903/j.efsa.2016.4630"
    },
    {
      "label": "FDA — GRAS Notices Inventory (GRN 78, 352, 977)",
      "url": "https://www.fda.gov/food/cfsan-accepts-and-evaluates-gras-notices/gras-notices-inventory"
    }
  ]
}
```