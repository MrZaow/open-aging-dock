<!-- task_key=supplement_evidence_audit:vitamin_k1_phylloquinone | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence-Based Audit: Vitamin K1 (Phylloquinone)

**Overall Verdict: `TIER_3` (Mixed / preliminary for aging endpoints; essential nutrient for sufficiency)**

### 1. Biological Rationale & Category
Phylloquinone (vitamin K1) is the primary dietary vitamin K form, concentrated in green leafy vegetables and select plant oils. As a cofactor for γ-glutamyl carboxylase, it activates hepatic coagulation factors (II, VII, IX, X) and extrahepatic Gla proteins linked to aging: **matrix Gla protein (MGP)** (vascular calcification inhibitor) and **osteocalcin** (bone matrix). Assigned to `cardio` (core RCT focus).

### 2. Human Clinical Evidence (RCTs & Meta-Analyses)
Biomarkers (ucOC, dp-ucMGP) improve, yet **hard clinical endpoints remain unproven**:

- **Vascular calcification**:
  - **Shea et al. 2009 (PMID `19386744`)**: 3-y RCT in 388 healthy older adults (500 µg/d K1 + multivitamin vs. multivitamin). **ITT CAC neutral** (+27±6 vs +37±7 Agatston, NS); subgroup benefit only if ≥85% adherent (p=0.03) or CAC >10 (−6%, p=0.04).
  - **ViKCoVaC 2022 (PMID `33825140`)**: Double-blind 2×2 RCT in 154 adults with T2D and CAC (10 mg/d K1, 3 mo). **Primary endpoint neutral** (coronary 18F-NaF PET TBRmax diff 0.00±0.16, p>0.05). Post hoc (PMID `34637494`): fewer new lesions (coronary OR 0.35, p=0.010; aorta OR 0.27, p=0.040).
  - **VitaVasK 2022 (PMID `37216675`)**: Open-label hemodialysis RCT (5 mg thrice weekly, 18 mo; stopped early, n=23 control / 17 K1 analyzed). TAC progression −56% (p=0.039), CAC −68% (p=0.072, NS), uncarboxylated MGP −69%.
  - **Brandenburg et al. 2026 (PMID `42851346`)**: K1 shows more consistent (though heterogeneous) imaging signals than MK-7 in high-risk/hemodialysis cohorts, yet **neither K1 nor K2 has reduced MACE or mortality**.
- **Bone & fractures**:
  - **ECKO 2008 (PMID `18922041`)**: 440 postmenopausal women with osteopenia (5 mg/d K1, 2–4 y). **Primary BMD endpoints at 2 y were null** (lumbar −1.28% vs −1.22%, p=0.84; hip −0.69% vs −0.88%, p=0.51). Secondary (underpowered): fewer fractures (9 vs 20, p=0.04) and cancers (3 vs 12, p=0.02).
  - **Mott et al. 2019 (PMID `31076817`)**: Meta-analysis of 36 oral vitamin K RCTs (K1/K2 pooled). Clinical fractures OR 0.72 (95% CI 0.55–0.95) in postmenopausal/osteoporotic adults, **attenuated to NS in low-RoB trials (OR 0.76, 0.58–1.01)**; vertebral fractures null (OR 0.96, 0.83–1.11). Observational K1 meta-analysis (PMID `28445289`): RR 0.78 (0.56–0.99), confounded.
- **Metabolic & co-supplementation**:
  - **Yoshida et al. 2008 (PMID `18697901`)**: 36-mo RCT (n=355, 500 µg/d K1) lowered HOMA-IR in **men only** (p=0.01; sex interaction p=0.02), null in women.
  - **Kim et al. 2026 post hoc (PMID `43145791`)**: 18-mo RCT (n=93 postmenopausal women; 1 mg/d K1 vs 45 mg/d MK-4 vs placebo): no between-group insulin, FGF19, or FGF21 differences vs placebo. Baseline K status did not modify vitamin D effects (PMID `42453673`).

### 3. Oral Bioavailability & Hepatic First-Pass PK
Chloroplast-bound K1 in greens has low absorption (~5–15%). Tablets (Garber et al. 1999, PMID `10356087`: 9-h AUC 27.55 vs 4.79 nmol·h/L vs raw spinach) and fortified oils (Booth et al. 2002, PMID `12221218`) boost acute absorption. Relative to MK-7 (Schurgers et al. 2007, PMID `17158229`), K1 peaks near 4 h with a **much shorter half-life**, minimal accumulation, and lower osteocalcin carboxylation. Oral 10 mg mixed-micelle K1 is tolerated fasting/fed without altering INR (PMID `42212273`). Exposure varies by **VKORC1 c.-1639 G>A** (AG: +41% bioavailability vs AA, PMID `22864379`) and **CYP4F2** (ketoconazole AUCinf +41%; CYP4F2*3 rose from 659.8 to 1125.2 ng·h/mL, p=0.010; PMID `31134657`). Mice show microbiota-modulated K1→MK-4 conversion (PMID `43190973`).

### 4. Safety, Limits & Interactions
- **DRVs / ULs**: **No UL** set by EFSA (2017, PMID `32625486`) or NIH ODS. AIs: EFSA 70 µg/d adults (1 µg/kg/d); NIH ODS 120 µg/d (men) and 90 µg/d (women).
- **LiverTox**: Non-hepatotoxic (`NBK548213`); no ALT/DILI risk (hypersensitivity warning is IV/IM only).
- **Interactions**: Major with **warfarin/coumarins** (keep daily intake steady); CYP4F2 inhibitors (ketoconazole, PMID `31134657`); *in vitro* OCT1 inhibition reported in 2026 (PMID `42403708`, clinical relevance unknown).

### 5. Bottom Line
Meet AIs via leafy greens. High-dose OTC K1 is safe in non-anticoagulated adults but unproven for aging, fracture, or CV outcomes (`TIER_3`).

```json
{
  "id": "vitamin_k1_phylloquinone",
  "tier": 3,
  "category": "cardio",
  "name_fr": "Vitamine K1 (Phylloquinone)",
  "name_en": "Vitamin K1 (Phylloquinone)",
  "subtitle_fr": "Nutriment essentiel (coagulation, Gla-protéines) aux preuves cliniques anti-âge mitigées",
  "subtitle_en": "Essential nutrient (clotting, Gla-proteins) with mixed anti-aging clinical evidence",
  "verdict_fr": "Tier 3 (preuves mixtes / préliminaires en supplémentation longévité). La vitamine K1 est essentielle pour la coagulation et active biochimiquement l'ostéocalcine et la protéine MGP (calcification vasculaire). Toutefois, les grands essais randomisés ont affiché des critères principaux neutres pour la densité minérale osseuse (ECKO, 5 mg/j), la progression du calcium coronaire en intention de traiter (500 µg/j) et l'activité de calcification au TEP (ViKCoVaC, 10 mg/j). Aucune réduction des événements cardiovasculaires majeurs ni de la mortalité n'est démontrée à ce jour. Les signaux favorables proviennent surtout d'analyses de sous-groupes, post-hoc ou d'essais ouverts en hémodialyse. La couverture alimentaire (légumes-feuilles) reste prioritaire.",
  "verdict_en": "Tier 3 (mixed / preliminary evidence as an OTC longevity supplement). Vitamin K1 is essential for coagulation and reliably carboxylates osteocalcin and matrix Gla protein (MGP). However, major randomized trials reported neutral primary endpoints for bone mineral density (ECKO, 5 mg/day), intention-to-treat coronary artery calcium progression (500 µg/day), and PET calcification activity (ViKCoVaC, 10 mg/day). Neither K1 nor K2 has reduced major adverse cardiovascular events or mortality. Positive imaging or fracture signals stem mainly from subgroup, post hoc, underpowered secondary, or small open-label hemodialysis analyses. Prioritizing dietary leafy greens remains the evidence-based approach.",
  "profile_fr": "La phylloquinone (vitamine K1) est la principale forme alimentaire de vitamine K, concentrée dans les légumes à feuilles vertes (épinards, chou kale, brocoli) et certaines huiles végétales. Liposoluble, elle sert de cofacteur à la gamma-glutamyl carboxylase hépatique (facteurs de coagulation II, VII, IX, X) et extrahépatique, notamment pour la protéine Gla de la matrice (MGP, inhibiteur de la calcification vasculaire) et l'ostéocalcine osseuse. Des essais récents et revues en néphrologie (2026) soulignent une plausibilité biologique solide mais un écart persistant entre la correction des biomarqueurs (dp-ucMGP, ucOC) et le bénéfice clinique dur.",
  "profile_en": "Phylloquinone (vitamin K1) is the primary dietary form of vitamin K, concentrated in green leafy vegetables (spinach, kale, broccoli) and selected vegetable oils. As a fat-soluble cofactor for gamma-glutamyl carboxylase, it activates hepatic clotting factors (II, VII, IX, X) alongside extrahepatic proteins tied to aging biology—notably matrix Gla protein (MGP, an endogenous calcification inhibitor) and bone osteocalcin. Contemporary nephrology reviews (2026) highlight strong biological plausibility alongside a persistent gap between biomarker improvement (dp-ucMGP, ucOC) and hard clinical outcomes.",
  "dose_form_fr": "Apports satisfaisants (AI) : 70 µg/j chez l'adulte selon l'EFSA (2017, 1 µg/kg/j pour la phylloquinone seule) ; 120 µg/j (hommes) et 90 µg/j (femmes) selon le NIH ODS. Aucune limite supérieure tolérable (UL) n'est fixée par l'EFSA ni par le NIH. En supplémentation, les comprimés ou gouttes huileuses/micellaires avec un repas contenant des lipides optimisent l'absorption par rapport aux légumes crus. Les essais cliniques ont utilisé 500 µg/j (prévention) à 5–10 mg/j (essais osseux ou vasculaires à haut risque), sans posologie anti-âge validée hors carence.",
  "dose_form_en": "Adequate Intakes (AI): 70 µg/day for adults per EFSA (2017, 1 µg/kg bw/day, phylloquinone only); 120 µg/day (men) and 90 µg/day (women) per NIH ODS. Neither EFSA nor NIH ODS sets a Tolerable Upper Intake Level (UL). Oral tablets, oil-based drops, or mixed-micelle formulations taken with dietary fat outperform raw leafy greens for acute absorption. Aging and calcification trials tested 500 µg/day up to 5–10 mg/day (or 5 mg thrice weekly), but no optimal anti-aging OTC dose is established beyond dietary sufficiency.",
  "safety_fr": "Tolérance orale excellente chez l'adulte non anticoagulé : aucun événement grave dans les essais jusqu'à 5–10 mg/j et aucune hépatotoxicité identifiée dans LiverTox (pas d'élévation des transaminases ni de DILI, NBK548213). Les réactions d'hypersensibilité sévères concernent la forme parentérale (IV/IM), non la prise orale. Interaction clinique majeure avec les anticoagulants antivitamine K (warfarine, coumariniques) : maintenir un apport quotidien stable et éviter tout ajout ou arrêt brusque sans suivi de l'INR. Interaction PK possible avec les inhibiteurs du CYP4F2 (kétoconazole). Une inhibition du transporteur hépatique OCT1 a été observée in vitro en 2026 (pertinence clinique inconnue).",
  "safety_en": "Oral tolerability is favorable in non-anticoagulated adults, with no serious adverse events reported in trials up to 5–10 mg/day and no hepatotoxicity on LiverTox (no ALT elevations or clinically apparent DILI, NBK548213). Boxed hypersensitivity warnings apply to parenteral IV/IM phytonadione, not oral OTC supplements. Major drug interaction with vitamin K antagonists (warfarin/coumarins): keep daily intake consistent and avoid unmonitored high-dose changes affecting INR. CYP4F2 inhibitors (e.g., ketoconazole) raise K1 exposure. A 2026 in vitro study reported potent OCT1 uptake inhibition (clinical significance unproven).",
  "human_evidence_fr": "Calcification vasculaire : dans Shea 2009 (n=388, 500 µg/j × 3 ans), le critère principal CAC en ITT est neutre (+27 vs +37 Agatston, NS ; −6 % seulement chez les CAC >10, p=0,04). ViKCoVaC 2022 (diabète, 10 mg/j × 3 mois, n=149) est neutre sur le TBRmax TEP (diff. 0,00), malgré moins de nouvelles lésions en post-hoc. VitaVasK (hémodialyse, essai ouvert arrêté tôt, n=40 analysés, 5 mg 3×/sem) réduit la progression aortique de 56 % (p=0,039) et le dp-ucMGP de 69 % (CAC −68 %, p=0,072). Os : ECKO 2008 (n=440, 5 mg/j × 2–4 ans) est neutre sur la DMO, avec moins de fractures cliniques en critère secondaire (9 vs 20, p=0,04). La méta-analyse Mott 2019 (36 ECR, K1/K2) trouve OR 0,72 (0,55–0,95), mais NS à faible risque de biais (OR 0,76 ; 0,58–1,01). Selon Brandenburg 2026, ni K1 ni K2 ne réduisent les MACE ni la mortalité.",
  "human_evidence_en": "Vascular calcification: Shea 2009 (n=388, 500 µg/day × 3 y) was neutral on ITT CAC progression (+27 vs +37 Agatston, NS; 6% slower if baseline CAC >10, p=0.04). ViKCoVaC 2022 (T2D, 10 mg/day × 3 mo, n=149) was neutral on primary 18F-NaF PET TBRmax (diff 0.00), with fewer new PET-positive lesions only post hoc. VitaVasK (open-label hemodialysis, stopped early, n=40 analyzed, 5 mg thrice weekly) cut thoracic aortic progression by 56% (p=0.039) and dp-ucMGP by 69% (CAC −68%, p=0.072). Bone: ECKO 2008 (n=440, 5 mg/day × 2–4 y) was null on primary BMD despite fewer underpowered clinical fractures (9 vs 20, p=0.04). Mott 2019 (36 RCTs, K1/K2) showed OR 0.72 (0.55–0.95), attenuating to NS in low-risk-of-bias trials (OR 0.76, 0.58–1.01). Per Brandenburg 2026, neither K1 nor K2 reduces MACE or mortality.",
  "pk_liver_fr": "Absorption intestinale lipidodépendante limitée dans les végétaux (~5–15 %, liée aux chloroplastes) mais nettement supérieure sous forme purifiée en comprimé ou huile enrichie (AUC 9 h : 27,55 vs 4,79 nmol·h/L vs épinards crus dans Garber 1999). Pic sérique vers 4 h ; comparée à la MK-7 (Schurgers 2007), la K1 présente une demi-vie plasmatique beaucoup plus courte, s'accumule moins et carboxyle moins complètement l'ostéocalcine extrahépatique. Captation hépatique préférentielle et élimination médiée par le CYP4F2 : le kétoconazole augmente l'AUC de +41 % et le génotype CYP4F2*3 l'élève de façon dose-dépendante (p=0,010). Le polymorphisme VKORC1 c.-1639 G>A (porteurs AG) accroît la biodisponibilité orale de +41 % vs AA. Conversion partielle en MK-4 modulée par le microbiote observée chez la souris (2026).",
  "pk_liver_en": "Fat-dependent intestinal absorption is low from raw greens (~5–15%, chloroplast-bound) but markedly higher from tablets or fortified oils (9-h AUC 27.55 vs 4.79 nmol·h/L vs spinach, Garber 1999). Serum peaks around 4 h; compared with MK-7 (Schurgers 2007), K1 has a substantially shorter half-life, minimal accumulation, and less complete extrahepatic osteocalcin carboxylation. Undergoes preferential hepatic uptake and CYP4F2-dependent catabolism: ketoconazole increases AUCinf by +41%, and CYP4F2*3 increases exposure gene-dose dependently (p=0.010). VKORC1 c.-1639 G>A AG carriers show +41% higher oral bioavailability than AA. Gut-microbiota-linked conversion of K1 to MK-4 has been shown in mice (2026).",
  "pmids": [
    "42851346",
    "19386744",
    "18922041",
    "37216675",
    "33825140",
    "31076817",
    "17158229",
    "31134657"
  ],
  "refs": [
    {
      "label": "NIH ODS — Vitamin K (Health Professional Fact Sheet)",
      "url": "https://ods.od.nih.gov/factsheets/VitaminK-HealthProfessional/"
    },
    {
      "label": "EFSA (2017) — Dietary reference values for vitamin K (PMID 32625486)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32625486/"
    },
    {
      "label": "LiverTox (NCBI Bookshelf) — Vitamin K (NBK548213)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK548213/"
    },
    {
      "label": "Brandenburg et al. (2026) — Clin Kidney J (PMID 42851346)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42851346/"
    },
    {
      "label": "Mott et al. (2019) — Osteoporos Int (PMID 31076817)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31076817/"
    },
    {
      "label": "Cheung et al. (2008) — ECKO Trial, PLoS Med (PMID 18922041)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18922041/"
    }
  ]
}
```