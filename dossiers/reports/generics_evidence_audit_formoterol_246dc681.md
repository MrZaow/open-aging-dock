<!-- task_key=generics_evidence_audit:formoterol | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Formoterol — Translational Clinical Audit (Rx-Only, Doctor-Discussion Summary)

> **Regulatory Notice:** Formoterol is an Rx inhaled long-acting β2-agonist (LABA) approved only for COPD maintenance and (strictly with an inhaled corticosteroid [ICS]) asthma. Use for longevity or sarcopenia is **off-label**. Documentary clinical-trial context for physician discussion only—never personal dosing or self-medication advice.

## Verdict: TIER_3 (`muscle`)
Formoterol shows reproducible short-term human pharmacology for resting energy expenditure (EE), fat oxidation, leucine partitioning, and sprint power, plus an early cancer-cachexia signal. However, **zero RCTs** test lifespan, healthspan, frailty, or age-related sarcopenia, and systemic trial exposures frequently cause sympathomimetic adverse effects.

## 1. Human Clinical Trial Evidence (Verified PMIDs)

| Trial | Design & Cohort | Observed Trial Regimen | Key Reported Outcomes |
| :--- | :--- | :--- | :--- |
| **PMID 24389826** (*Support Care Cancer*, 2014) | Single-arm Phase I/II; n=13 cancer cachexia | Oral 80 µg/d + megestrol 480 mg/d (8 wk) | 6 withdrew; 6/7 (86%) completers had major response (MRI quadriceps L 0.99→1.05 L, p=0.012; R 1.02→1.06 L, p=0.004; appetite score 76.2→23.8, p=0.005). AEs: tremor (8), edema (3), tachycardia (2), dyspepsia (2). |
| **PMID 25650070** (*Metabolism*, 2015) | Open-label 1-[13C]leucine; n=15 healthy (8 M) | Oral 160 µg/d × 1 wk | Lower fractional leucine oxidation (−4±1% F vs −1±1% M, P<0.05); synthesis rose in F (Δ4±1%, P<0.05) vs M (Δ1±1%). Absolute anabolism: 30% F vs 8% M. HR/BP unchanged. |
| **PMID 22641064** (*Int J Obes*, 2013) | Dose-finding (n=4) + metabolic (n=8 M) | Oral 80/160/320 µg/d; 160 µg/d × 1 wk | Resting EE +13±2% (P<0.001), fat ox +23±4% (P<0.01), NEFA +16±2% (P<0.01). HR rose at 320 µg/d, not 160. **6/8 had tremor & palpitations**, 2/8 appetite loss, 1/8 insomnia. |
| **PMID 28702809** (*Eur J Appl Physiol*, 2017) | Crossover; overweight men (n=19, 14 done) | Inhaled rac-formoterol 2×27 µg | Resting EE +12% (P≤0.001), fat ox +38% (P=0.006), correlated with (R,R):(S,S) ratio (r=0.63, P=0.028). Exercise EE unchanged; carb ox +15% (P=0.021). |
| **PMID 37880916** (*Scand J Med Sci Sports*, 2024) | Crossover; n=21 elite male cyclists | Inhaled 54 µg | 6-s sprint peak +32 W (95% CI 19–44, p<0.001), mean +36 W (95% CI 24–48, p<0.001; ~3%); 4-min power +9 W (95% CI 2–16, p=0.01). |
| **PMID 33252985** (*AJRCCM*, 2021, ETHOS) | Phase III RCT, 52 wk, COPD; n=8,509 (99.6% vital status) | BGF 320/18/9.6, BGF 160/18/9.6, GFF 18/9.6, or BFF 320/9.6 µg BID | Mortality lower with BGF 320 vs GFF (HR 0.51, 95% CI 0.33–0.80, unadjusted P=0.0035), **not** vs BFF (HR 0.72, 95% CI 0.44–1.16, P=0.1721). CV deaths: 0.5%, 0.8%, 1.4%, 0.5%. Benefit reflects ICS addition. |

**2026 Respiratory Context:** GINA 2026 (PMID 42988388) mandates ICS-containing asthma therapy (Track 1: low-dose ICS-formoterol) and opposes bronchodilator-only care; the 2026 Cochrane NMA (PMID 43203273) updates comparative mortality/pneumonia evidence for ICS/LABA vs LABA/LAMA and monotherapies in COPD.

## 2. Pharmacokinetics & Organ Impairment (DailyMed)
- **Half-life:** Rapid inhaled absorption (peak in minutes); terminal half-life ~10–14 h (DPI; ~7 h depending on solution/assay).
- **Metabolism:** Hepatic glucuronidation (UGT1A1, 1A8, 1A9, 2B7, 2B15) and O-demethylation (CYP2D6, CYP2C19, CYP2C9, CYP2A6). No CYP450 inhibition at therapeutic levels. FDA labeling notes caution with CYP2D6/CYP2C19 poor metabolizers despite limited formal accumulation data.
- **Hepatic / Renal Impairment:** PK/AUC studies have **not** been conducted (DailyMed Perforomist/Foradil); severe hepatic impairment may theoretically increase systemic exposure.

## 3. Contraindications, Interactions & Monitoring
- **Contraindications:** Asthma LABA monotherapy without ICS (boxed warning: serious asthma-related events/death); hypersensitivity.
- **Interactions:** Extreme caution with MAOIs, tricyclic antidepressants, QTc-prolonging drugs, non-potassium-sparing diuretics, systemic corticosteroids, and xanthines.
- **Physician Monitoring:** Serum **K+** (transient hypokalemia risk), **HR/BP**, baseline/periodic **ECG (QTc)**, baseline **eGFR and AST/ALT** (unstudied PK), plus **HbA1c/glucose and lipids** per cardiometabolic risk.

## 4. Evidence Gaps
Long-term, double-blind Phase II/III RCTs—including enantiopure (R,R)-formoterol or targeted delivery—with adjudicated cardiac, arrhythmic, and mortality endpoints are required before any aging-muscle or longevity role can be considered.

```json
{
  "id": "formoterol",
  "tier": 3,
  "category": "muscle",
  "rx": true,
  "name_fr": "Formotérol",
  "name_en": "Formoterol",
  "subtitle_fr": "Agoniste β2 longue durée — signaux musculaires précoces, hors AMM",
  "subtitle_en": "Long-acting β2-agonist — early muscle signals, off-label",
  "verdict_fr": "Palier 3 — Preuve exploratoire limitée (hors AMM). Aucun ECR longévité/sarcopénie ; risques sympathomimétiques limitant l'usage systémique.",
  "verdict_en": "Tier 3 — Limited exploratory evidence (off-label). No longevity or sarcopenia RCTs; sympathomimetic risks constrain systemic use.",
  "profile_fr": "Le formotérol (fumarate de formotérol) est un agoniste sélectif des récepteurs β2-adrénergiques à longue durée d'action (LABA), délivré uniquement sur ordonnance (Rx) par inhalation dans la BPCO et, obligatoirement associé à un corticoïde inhalé (CSI), dans l'asthme. En géroscience translationnelle, il est exploré hors AMM pour ses effets anabolisants musculaires, anti-cachectiques et thermogéniques. Malgré des données précliniques (cachexie et biogenèse mitochondriale rénale murines), aucun essai humain ne démontre de gain de longévité, de longévité en bonne santé ou de prévention de la sarcopénie liée à l'âge.",
  "profile_en": "Formoterol (formoterol fumarate) is a prescription-only (Rx), long-acting selective β2-adrenergic receptor agonist (LABA) approved via inhalation for COPD maintenance and, strictly combined with an inhaled corticosteroid (ICS), for asthma. In translational geroscience, it is investigated off-label for potential skeletal muscle anabolic, anti-cachectic, and thermogenic actions. Despite preclinical signals (murine cachexia and renal mitochondrial biogenesis), no human trial demonstrates lifespan, healthspan, or age-related sarcopenia benefits.",
  "dose_form_fr": "Formes autorisées (Rx) : poudres sèches, aérosols-doseurs ou solutions pour nébulisation inhalées (ex. fumarate de formotérol 20 µg/2 mL ; associations fixes CSI/LABA ou CSI/LAMA/LABA en BPCO/asthme). Aucune posologie personnelle ni recommandation d'automédication. Régimes observés uniquement dans les essais cliniques (contexte documentaire à discuter avec un médecin) : voie orale 80 µg/j + acétate de mégestrol 480 mg/j sur 8 sem. en cachexie cancéreuse (PMID 24389826) ; voie orale 160 µg/j × 7 j chez des adultes sains (PMID 22641064, 25650070 ; 320 µg/j majorait la FC) ; inhalation aiguë 54 µg ou 2×27 µg (PMID 28702809, 37880916). Statut longévité/sarcopénie : hors AMM.",
  "dose_form_en": "Approved Rx formulations: inhaled dry powder, metered-dose inhalers, or nebulizer solution (e.g., 20 µg/2 mL; fixed-dose ICS/LABA or ICS/LAMA/LABA combinations for COPD/asthma). NO personal dosing or self-medication advice. Regimens documented strictly from clinical trials (for physician discussion only): oral 80 µg/day + megestrol acetate 480 mg/day for 8 weeks in cancer cachexia (PMID 24389826); oral 160 µg/day for 1 week in healthy adults (PMID 22641064, 25650070; 320 µg/day significantly raised HR); single-dose inhaled 54 µg or 2×27 µg in acute crossover studies (PMID 28702809, 37880916). Longevity/sarcopenia status: strictly off-label.",
  "safety_fr": "Contre-indications (FDA/DailyMed) : monothérapie LABA sans CSI dans l'asthme (avertissement majeur : risque accru d'événements graves/décès) et hypersensibilité. Effets indésirables aux doses systémiques des essais : tremblements et palpitations (6/8 sujets à 160 µg/j oral, PMID 22641064), tachycardie, insomnie, perte d'appétit, œdèmes périphériques (PMID 24389826). Risques cardiaques/électrolytiques : allongement du QTc (arythmies ventriculaires théoriques), variations FC/TA et hypokaliémie transitoire. Prudence extrême avec IMAO, antidépresseurs tricycliques, agents allongeant le QTc, diurétiques hypokaliémiants, corticoïdes systémiques et xanthines. Suivi médical : K+, FC/TA, ECG/QTc, contexte DFGe/AST/ALT, glycémie/HbA1c et lipides selon profil.",
  "safety_en": "Major contraindications (FDA/DailyMed label): LABA monotherapy without ICS in asthma (boxed warning: increased severe asthma-related events/death) and hypersensitivity. Adverse effects at systemic trial exposures: tremor and palpitations (6/8 at oral 160 µg/day, PMID 22641064), tachycardia, insomnia, appetite loss, and peripheral edema (PMID 24389826). Cardiovascular/electrolyte risks: QTc prolongation (theoretical ventricular arrhythmia risk), HR/BP shifts, and transient hypokalemia. Extreme caution with MAO inhibitors, tricyclic antidepressants, QTc-prolonging drugs, non-potassium-sparing diuretics, systemic corticosteroids, and xanthines. Monitoring: serum K+, HR/BP, baseline/periodic ECG (QTc), eGFR/AST/ALT context, and HbA1c/glucose/lipids where clinically warranted.",
  "human_evidence_fr": "Cachexie cancéreuse (PMID 24389826, phase I/II, n=13) : oral 80 µg/j + mégestrol 480 mg/j (8 sem.) ; 6 retraits, 6/7 completers répondeurs (volume quadricipital IRM gauche 0,99→1,05 L, p=0,012 ; droit 1,02→1,06 L, p=0,004). Cinétique protéique (PMID 25650070, n=15 sains, 160 µg/j × 7 j) : oxydation de leucine réduite ; effet anabolique absolu de 30 % (femmes) vs 8 % (hommes). Métabolisme (PMID 22641064, n=8 hommes, 160 µg/j × 7 j) : DE repos +13±2 % (p<0,001), oxydation lipidique +23±4 % (p<0,01). Surpoids (PMID 28702809, n=14, 2×27 µg inhalé) : DE +12 %, oxydation lipidique +38 %. Sprint (PMID 37880916, n=21 cyclistes, 54 µg inhalé) : puissance +3 %. BPCO (ETHOS, PMID 33252985, n=8 509) : BGF 320 réduisait la mortalité vs GFF (HR 0,51 ; IC 95 % 0,33–0,80), effet porté par le CSI (Cochrane 2026, PMID 43203273 ; GINA 2026, PMID 42988388).",
  "human_evidence_en": "Cancer cachexia (PMID 24389826, single-arm Phase I/II, n=13): oral 80 µg/day + megestrol 480 mg/day (8 wk); 6 withdrew, 6/7 completers responded (MRI quadriceps left 0.99→1.05 L, p=0.012; right 1.02→1.06 L, p=0.004). Protein kinetics (PMID 25650070, n=15 healthy, 160 µg/day × 7 d): lower leucine oxidation; absolute anabolic effect 30% (women) vs 8% (men). Metabolism (PMID 22641064, n=8 men, 160 µg/day × 7 d): resting EE +13±2% (p<0.001), fat oxidation +23±4% (p<0.01). Overweight men (PMID 28702809, n=14, inhaled 2×27 µg): resting EE +12%, fat oxidation +38%. Cycling (PMID 37880916, n=21, 54 µg): sprint power ~3%. COPD (ETHOS, PMID 33252985, n=8,509): BGF 320 vs GFF mortality HR 0.51 (95% CI 0.33–0.80), reflecting added ICS rather than formoterol alone (2026 Cochrane NMA, PMID 43203273; GINA 2026, PMID 42988388).",
  "pk_liver_fr": "Absorption rapide après inhalation (pics plasmatiques en quelques minutes). Demi-vie terminale d'environ 10 à 14 h (poudres sèches inhalées ; ~7 h selon certains essais/solutions). Métabolisme hépatique extensif principalement par glucuronoconjugaison directe (UGT1A1, UGT1A8, UGT1A9, UGT2B7, UGT2B15) et O-déméthylation via CYP2D6, CYP2C19, CYP2C9 et CYP2A6 ; aucune inhibition CYP450 aux concentrations thérapeutiques. Polymorphismes CYP2D6/CYP2C19 : prudence mentionnée par l'étiquetage FDA (données formelles d'accumulation limitées). Insuffisance hépatique et rénale : selon DailyMed (Perforomist/Foradil), la pharmacocinétique (dont l'ASC) n'a PAS été formellement étudiée dans ces populations ; une exposition systémique accrue reste théoriquement plausible en insuffisance hépatique sévère.",
  "pk_liver_en": "Rapidly absorbed after inhalation (peak plasma levels within minutes). Terminal elimination half-life is approximately 10–14 hours for dry powder inhalers (~7 hours depending on solution/assay parameters). Extensively metabolized mainly via direct glucuronidation (UGT1A1, UGT1A8, UGT1A9, UGT2B7, UGT2B15) and O-demethylation mediated by CYP2D6, CYP2C19, CYP2C9, and CYP2A6; does not inhibit CYP450 at therapeutic concentrations. CYP2D6/CYP2C19 polymorphisms warrant caution per FDA labeling despite limited formal accumulation evaluations. Hepatic and renal impairment: per DailyMed labeling (Perforomist/Foradil), pharmacokinetics (including AUC) have NOT been formally studied in these populations; higher systemic exposure is theoretically plausible in severe hepatic impairment.",
  "pmids": [
    "24389826",
    "25650070",
    "22641064",
    "28702809",
    "37880916",
    "33252985",
    "43203273",
    "42988388"
  ],
  "refs": [
    {
      "label": "DailyMed FDA Label — Perforomist (Formoterol Fumarate)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=fb2fe258-fe2e-47f6-8adf-ca75bf6f90af"
    },
    {
      "label": "PubMed 24389826 — Phase I/II Cancer Cachexia Trial (2014)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24389826/"
    },
    {
      "label": "PubMed 25650070 — Human Leucine Anabolism Study (2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25650070/"
    },
    {
      "label": "PubMed 22641064 — Energy Expenditure & Fat Oxidation (2013)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22641064/"
    },
    {
      "label": "PubMed 33252985 — ETHOS COPD All-Cause Mortality (2021)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33252985/"
    },
    {
      "label": "PubMed 43203273 — Cochrane NMA COPD ICS/LABA vs LABA/LAMA (2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43203273/"
    }
  ]
}
```