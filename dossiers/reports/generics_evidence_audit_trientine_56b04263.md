<!-- task_key=generics_evidence_audit:trientine | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Trientine (TETA) — Translational Evidence Audit (TIER_3)

> **Doctor-discussion summary only (`rx: true`).** Prescription-only Cu chelator approved solely for Wilson disease. No personal dosing or self-medication advice.

## 1. Verdict & Longevity Relevance: TIER_3
Trientine dihydrochloride (TETA-2HCl, generic capsules) and tetrahydrochloride (TETA-4HCl, Cuvrior tablets) selectively chelate Cu(II) and modulate intracellular Cu(I) trafficking. Structurally akin to spermidine, TETA acts as a caloric restriction mimetic (SAT1 activation, AcCoA depletion, autophagy, less HFD weight gain in mice), **yet does not extend mouse lifespan** (PMID 32544364). **Zero human trials** test healthy aging, frailty, epigenetic clocks, or mortality. Two placebo-controlled phase 2 RCTs do show surrogate CMR left-ventricular mass regression, justifying **TIER_3** (exploratory cardiac niche, unproven for longevity).

## 2. Landmark Human Trials & Observed Regimens
*All doses represent **observed protocol regimens** only.*

- **TEMPEST Phase 2 RCT — HCM (Eur Heart J 2026; NCT04706429; PMID 42455121):** 154 adults (mean 53.4 y, median max wall 20.0 mm, 61.7% NYHA I, 18.6% resting LVOT ≥30 mmHg), **400 mg BID** vs placebo × 52 wk. CMR ΔLVMi: −4.4 ± 7.7 vs −1.5 ± 6.1 g/m² (diff **−3.2 g/m²**, 95% CI −5.6 to −0.8; P = 0.009); stronger with higher baseline LVMi (P = 0.015), mediated via myocardial cellular mass (−3.9 g/m²). Similar AE incidence between arms.
- **T2D LVH RCT (Diabetologia 2009; ACTRN12609000053224; PMID 19172243):** Double-blind, n = 30 (15/arm), **600 mg BID** vs placebo × 12 mo. LVMbsa fell −5.0 ± 7.2 g/m² at 6 mo (n = 14/14, P = 0.0056) and −10.6 ± 7.6 g/m² at 12 mo (n = 9 vs 13, P = 0.0088). 12-mo urinary Cu explained ~75% of variance (R² = 0.748, P = 0.001).
- **HCM Open-Label Pilot (Open Heart 2022; PMID 35169044):** n = 20 treated 6 mo vs 10 matched controls. Urinary Cu rose (P = 0.001) without serum Cu drop; LVM −4.2 g vs +1.8 g (P = 0.03), ECM volume fell (P = 0.04).
- **CHELATE Phase 3 RCT — Wilson Disease (Lancet Gastroenterol Hepatol 2022; NCT03539952; PMID 36183738):** n = 53; TETA-4HCl non-inferior to penicillamine on NCC-Sp at wk 24 (−9.1 µg/L, 95% CI −24.2 to 6.1) and wk 48 (−15.5 µg/L, 95% CI −34.5 to 3.6). Zero SAEs with TETA-4HCl vs 3 with penicillamine; abdominal pain (15–19%), rash (12% [3/26], 1 discontinuation), and wk-48 ALT elevation noted.

## 3. PK, Formulation & Interactions
TETA-2HCl (FDA adult WD label: 750–1,250 mg/d, max 2,000 mg/d) and Cuvrior (300–3,000 mg/d BID) are **not mg-for-mg interchangeable**. Fasting crossover PK reveals formulation differences between 250 mg and 300 mg TETA-2HCl capsules (dose-normalized GMR: Cmax 137.95%, AUC 131.24%; PMID 42714802). Food cuts 600 mg TETA-2HCl **Cmax by 45% and AUC by 44%** (PMID 41498947), confirming empty-stomach dosing (≥1 h pre- or 2 h post-meal). Cuvrior Tmax is 1.25–2 h, t½ 13.8–16.5 h; SAT1-acetylated active metabolites MAT (t½ ~17–19 h) and DAT (t½ ~11–15 h) are cleared renally. Separate iron ≥2 h, other minerals 1 h before/2 h after, and oral drugs ≥1 h.

## 4. Safety, Contraindications & Lab Monitoring
- **Contraindications:** Hypersensitivity to trientine or excipients.
- **Warnings (FDA labels):** Initial clinical/neurological worsening; **copper deficiency**; **iron-deficiency anemia**; hypersensitivity/rash. Rare postmarketing signals: SLE-like syndrome, dystonia, myasthenia gravis. Sparse data ≥65 y (4% [1/26] in Cuvrior Trial 1); animal embryo-fetal toxicity warrants close Cu monitoring in pregnancy.
- **Monitoring:** Serum free Cu / NCC-Sp / NCC-Ex (baseline, 3 mo, ~q6 mo) and periodic 24-h UCE (Cu-free vessel; CV: 30% NCC-Sp, 20% NCC-Ex, 52% UCE, PMID 41831608). Add CBC/ferritin, AST/ALT/albumin, and eGFR/creatinine (renal excretion). Lipids, HbA1c, and K⁺ are not label-mandated targets but apply to cardiometabolic comorbidities.

## 5. Regulatory & Off-Label Status
Approved **only for Wilson disease** (TETA-2HCl: penicillamine-intolerant; Cuvrior: stable, de-coppered adults tolerant to penicillamine). HCM, diabetic LVH, and longevity uses remain **strictly off-label / investigational**.

```json
{
  "id": "trientine",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Triéntine (TETA)",
  "name_en": "Trientine (TETA)",
  "subtitle_fr": "Chélateur sélectif du Cu(II) hors AMM (remodelage cardiaque)",
  "subtitle_en": "Off-label selective Cu(II) chelator (cardiac remodeling)",
  "verdict_fr": "Tier 3 — Exploratoire cardiaque, non validé en longévité",
  "verdict_en": "Tier 3 — Exploratory cardiac niche, unproven for longevity",
  "profile_fr": "Polyamine synthétique (triéthylènetétramine, TETA) proche de la spermidine, chélateur oral sélectif du cuivre divalent (Cu²⁺) et modulateur du trafic intracellulaire du Cu(I). Approuvée uniquement dans la maladie de Wilson (sels TETA-2HCl générique et TETA-4HCl Cuvrior non interchangeables mg/mg). Chez l’animal, elle active SAT1, déplète l’AcCoA et induit l’autophagie (mimétique de restriction calorique), mais ne prolonge pas la longévité de la souris (PMID 32544364). Aucune indication anti-âge ou cardiovasculaire autorisée : usage strictement discuté avec un spécialiste, jamais en automédication.",
  "profile_en": "Synthetic polyamine (triethylenetetramine, TETA) structurally resembling spermidine, acting as an oral Cu(II)-selective chelator and modulator of intracellular Cu(I) trafficking. Approved solely for Wilson disease (generic TETA-2HCl capsules and TETA-4HCl tablets [Cuvrior], not mg-for-mg interchangeable). In mice, TETA activates SAT1, depletes AcCoA, induces autophagy, and attenuates high-fat-diet weight gain as a caloric restriction mimetic, yet produces no lifespan extension (PMID 32544364). Unapproved for aging or cardiac care; physician-discussion reference only.",
  "dose_form_fr": "Résumé exclusivement observationnel (AUCUNE posologie personnelle ni automédication). Formes Rx approuvées dans la maladie de Wilson : gélules TETA-2HCl génériques (plage AMM adulte 750–1 250 mg/j jusqu’à 2 000 mg/j en 2–4 prises) et comprimés TETA-4HCl Cuvrior (300–3 000 mg/j en 2 prises, non équivalents mg/mg). Schémas observés en essais cliniques hors AMM : 400 mg ×2/j pendant 52 semaines dans l’essai phase 2 TEMPEST (CMH, PMID 42455121) et 600 mg ×2/j pendant 12 mois dans le diabète de type 2 avec HVG (PMID 19172243). Prise à jeun (1 h avant ou 2 h après repas), à distance des autres médicaments et minéraux.",
  "dose_form_en": "Strictly observational trial summary (NO personal dosing or self-medication guidance). FDA-labeled Rx Wilson disease forms: generic TETA-2HCl capsules (adult label 750–1,250 mg/day, max 2,000 mg/day in 2–4 divided doses) and TETA-4HCl tablets/Cuvrior (300–3,000 mg/day BID; not mg-for-mg substitutable). Observed off-label trial regimens: 400 mg twice daily for 52 weeks in the TEMPEST phase 2 HCM trial (PMID 42455121) and 600 mg twice daily for 12 months in T2D LVH (PMID 19172243). Protocol mandates fasting administration (≥1 h pre- or 2 h post-meal), separated from other oral drugs and minerals.",
  "safety_fr": "Contre-indication : hypersensibilité à la triéntine ou aux excipients. Risques FDA : carence en cuivre (suivi indispensable), anémie ferriprive (surtout femmes réglées ou grossesse), aggravation neurologique initiale en cas de mobilisation cuprique, rash/hypersensibilité (12 % [3/26] dans l’essai CHELATE ; 1 arrêt). Effets fréquents TETA-4HCl : douleurs abdominales (15–19 %), troubles du transit, alopécie, sautes d’humeur ; signaux rares post-AMM (lupus induit, dystonie, myasthénie). Séparer le fer ≥2 h, autres minéraux 1 h avant/2 h après, autres médicaments ≥1 h. Suivi labo : cuivre libre/NCC, cuprurie 24 h, NFS/ferritine, ASAT/ALAT/albumine, eGFR ; bilans métaboliques (lipides, HbA1c, K⁺) selon comorbidités. Données limitées ≥65 ans.",
  "safety_en": "Contraindication: hypersensitivity to trientine or excipients. FDA warnings: copper deficiency (periodic monitoring required), iron-deficiency anemia (notably menstruating or pregnant women), initial clinical/neurological worsening from copper mobilization, and hypersensitivity/rash (12% [3/26] in Trial 1/CHELATE; 1 discontinued). Common TETA-4HCl reactions: abdominal pain (15–19%), bowel habit changes, rash, alopecia, mood swings; rare postmarketing signals include SLE-like syndrome, dystonia, and myasthenia gravis. Separate iron ≥2 h, other minerals 1 h before/2 h after, and oral drugs ≥1 h. Monitoring: free Cu/NCC, 24-h UCE, CBC/ferritin, AST/ALT/albumin, eGFR (plus lipids, HbA1c, K⁺ if clinically indicated). Sparse data ≥65 y.",
  "human_evidence_fr": "Aucun essai humain sur le vieillissement, la mortalité globale ou la fragilité. En revanche, deux ECR de phase 2 contrôlés contre placebo montrent une régression de la masse ventriculaire gauche indexée (MVSG) mesurée par IRM cardiaque : TEMPEST (n=154, CMH, 52 sem., Eur Heart J 2026, PMID 42455121) réduit la MVSG de −3,2 g/m² vs placebo (IC 95 % −5,6 à −0,8 ; P=0,009) avec incidence d’effets indésirables similaire ; chez 30 diabétiques de type 2 avec HVG (Diabetologia 2009, PMID 19172243), réduction de −5,0 g/m² à 6 mois (P=0,0056) et −10,6 g/m² à 12 mois (P=0,0088 ; attrition notable). Pilote ouvert CMH (n=20, PMID 35169044) concordant. Dans Wilson, CHELATE (phase 3, n=53, PMID 36183738) confirme la non-infériorité de TETA-4HCl vs pénicillamine sur la NCC.",
  "human_evidence_en": "Zero human trials test healthy aging, all-cause mortality, or frailty. However, two placebo-controlled phase 2 RCTs demonstrate CMR-measured left ventricular mass index (LVMi) regression: TEMPEST (n=154 HCM, 52 wk, Eur Heart J 2026, PMID 42455121) lowered LVMi by −3.2 g/m² vs placebo (95% CI −5.6 to −0.8; P=0.009) with similar adverse-event incidence; in T2D with LVH (n=30, Diabetologia 2009, PMID 19172243), LVMbsa fell −5.0 g/m² at 6 mo (P=0.0056) and −10.6 g/m² at 12 mo (P=0.0088; higher attrition at 12 mo). An open-label HCM pilot (n=20, PMID 35169044) aligns. In Wilson disease, phase 3 CHELATE (n=53, PMID 36183738) established TETA-4HCl non-inferiority to penicillamine on NCC.",
  "pk_liver_fr": "Absorption rapide à jeun (Tmax 1,25–2 h). L’alimentation réduit fortement l’exposition : Cmax −45 % et AUC −44 % après 600 mg de TETA-2HCl (PMID 41498947). Expositions dépendantes de la formulation : une gélule test 250 mg diffère de la référence 300 mg (rapport normalisé à la dose Cmax 137,95 %, AUC 131,24 %, PMID 42714802). Demi-vie terminale de 13,8–16,5 h (Cuvrior). Métabolisme par acétylation (SAT1) en deux métabolites actifs, MAT (t½ 17–19 h) et DAT (t½ 11–15 h), éliminés par voie urinaire. La variabilité visite-à-visite atteint 30 % (NCC-Sp), 20 % (NCC-Ex) et 52 % (cuprurie 24 h, PMID 41831608). Une élévation isolée des ALAT a été observée à 48 sem. sous TETA-4HCl (PMID 36183738). Pas de posologie dédiée insuffisance hépatique/rénale sévère.",
  "pk_liver_en": "Rapid fasting absorption (Tmax 1.25–2 h). Food markedly cuts exposure: Cmax −45% and AUC −44% after 600 mg TETA-2HCl (PMID 41498947). Exposure is formulation-dependent: a 250 mg test capsule differed from a 300 mg reference (dose-normalized GMR Cmax 137.95%, AUC 131.24%; PMID 42714802). Terminal half-life is 13.8–16.5 h (Cuvrior). Acetylated via SAT1 into two active metabolites, MAT (t½ 17–19 h) and DAT (t½ 11–15 h), excreted renally. Visit-to-visit biomarker CV reaches 30% (NCC-Sp), 20% (NCC-Ex), and 52% (24-h UCE; PMID 41831608). Isolated ALT elevation was noted at week 48 with TETA-4HCl (PMID 36183738). No dedicated severe hepatic/renal dosing adjustments appear on FDA labeling.",
  "pmids": [
    "42455121",
    "36183738",
    "19172243",
    "35169044",
    "32544364",
    "41498947",
    "41831608",
    "42714802"
  ],
  "refs": [
    {
      "label": "TEMPEST Phase 2 RCT — Eur Heart J 2026 (PMID 42455121)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42455121/"
    },
    {
      "label": "CHELATE Phase 3 RCT — Lancet Gastroenterol Hepatol 2022 (PMID 36183738)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36183738/"
    },
    {
      "label": "T2D LVH RCT — Diabetologia 2009 (PMID 19172243)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19172243/"
    },
    {
      "label": "SAT1/CRM autophagy study — Autophagy 2020 (PMID 32544364)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32544364/"
    },
    {
      "label": "FDA Label — Trientine HCl (DailyMed)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=431c7f66-d58b-4eb0-b195-d164788f9acf"
    },
    {
      "label": "FDA Label — Cuvrior / TETA-4HCl (DailyMed)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=f73feeae-62ad-401e-b9f7-5cb269127750"
    }
  ]
}
```