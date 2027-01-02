<!-- task_key=generics_evidence_audit:fluvoxamine | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Fluvoxamine — Clinical Evidence Audit (TIER 3, Rx-Only)

**Scope:** Doctor-discussion summary ONLY. Off-patent Rx SSRI (`rx: true`); **no personal dosing or self-medication advice**.

## 1. Verdict & Regulatory Status: `TIER_3`
- **Approved uses:** FDA-approved for OCD (adults, ages ≥8); European approvals include OCD and major depression in some jurisdictions.
- **Off-label status:** **No approval** for aging, longevity, acute COVID-19, or Long COVID. Non-psychiatric use is off-label or investigational.
- **Mechanism:** SSRI plus potent ER sigma-1 receptor (S1R) agonism. In preclinical sepsis and human leukocytes (Rosen, *Sci Transl Med* 2019, PMID 30728287), S1R limits IRE1 signaling and hypercytokinemia.
- **Why Tier 3:** Zero human lifespan, healthspan, epigenetic clock, or mortality RCTs exist, and large acute COVID-19 trials failed to replicate early signals. Not Tier 4 because acute cardiometabolic risk is mild, DILI reports are rare, and one 2026 adaptive RCT showed exploratory Long COVID fatigue benefit.

## 2. Landmark Human RCTs & Reviews
- **STOP COVID (Lenze, *JAMA* 2020, PMID 33180097):** Contactless RCT (n=152). Clinical deterioration: 0/80 vs 6/72 placebo (8.7% diff., P=0.009); small sample, 15-day follow-up.
- **TOGETHER (Reis, *Lancet Glob Health* 2022, PMID 34717820):** High-risk Brazilian outpatients (n=741 vs 756). Emergency retention (>6 h)/hospitalization: 11% vs 16% (RR 0.68, 95% CrI 0.52-0.88; 99.8% post. prob.).
- **Early Meta-Analysis (Lee, *JAMA Netw Open* 2022, PMID 35385087):** 3 RCTs (n=2,196); Bayesian neutral RR 0.78 (0.58-1.08), frequentist RR 0.75 (0.58-0.97).
- **COVID-OUT (Bramante, *N Engl J Med* 2022, PMID 36070710):** Factorial RCT (n=1,323; 52% vaccinated). Null primary composite: aOR 0.94 (95% CI 0.66-1.36; P=0.75).
- **ACTIV-6 (McCarthy, *JAMA* 2023, PMID 36633838; Stewart, *JAMA* 2023, PMID 37976072):** Null on recovery: low-dose (n=1,288, HR 0.96 [0.86-1.06]) and higher-dose (n=1,175, 76.8% vaccinated ≥2 doses, HR 0.99 [0.89-1.09]).
- **Outpatient COVID-19 Synthesis (Hosseini, *BMC Infect Dis* 2026, PMID 42902159):** 124 RCTs across 35 countries found **no consistent clinical impact** on severe outcomes.
- **Long COVID Fatigue RCT (Reis, *Ann Intern Med* 2026, PMID 42832803):** Adaptive RCT (n=399, NCT06128967). FSS diff. vs placebo: -0.43 (day 60), -0.58 (day 90), 99% post. prob.; AEs 24.0% vs 35.5% (grade ≥3 ≤2.7%). Durability >90 d unknown.
- **Licensed OCD NMA (Cohen, *Lancet Psychiatry* 2026, PMID 43014332):** 52 RCTs (N=7,316). Adult SMD -0.63 (-0.83 to -0.43, high certainty); AE discontinuation OR 2.73 (1.77-4.20).

## 3. Observed Trial Regimens (Context Only)
- **STOP COVID:** 100 mg TID x 15 d. **TOGETHER:** 100 mg BID x 10 d.
- **ACTIV-6:** 50 mg BID x 10 d; higher-dose 50 mg BID d1 then 100 mg BID x 12 d.
- **Long COVID fatigue:** 100 mg BID x 60 d. *(Abrupt cessation risks SSRI withdrawal.)*

## 4. Safety, Contraindications, PK & Lab Monitoring
- **Boxed Warning:** Suicidality risk (children, adolescents, ages 18-24).
- **Contraindications & Fatal DDIs:** MAOIs (14-d washout), linezolid, IV methylene blue, tizanidine, thioridazine, alosetron, pimozide; avoid/contraindicated with ramelteon. **Clozapine + fluvoxamine** is one of 5 preventable potentially fatal psychotropic DDIs (Zheng, *Eur J Clin Pharmacol* 2026, PMID 42618825). Strong **CYP1A2/CYP2C19** inhibition raises theophylline, caffeine, and warfarin levels.
- **PK, Age & Sex:** Nonlinear PK, ~77% protein bound, t1/2 ~13-15 h (single) / ~17-26 h (steady state). Clearance -50% in older adults (Cmax +40%) and ≥-30% in hepatic impairment. Across 38,298 samples, women had **+78% higher serum levels** vs men (95% CI 33-139%, Bosch, *Br J Psychiatry* 2026, PMID 43219131).
- **Monitoring:** 151-RCT NMA (Pillinger, *Lancet* 2025, PMID 41135546; n=58,534, median 8 wk) found no strong signal for clinically significant QTc, Na+, K+, urea, or creatinine shifts (>21 bpm HR diff. vs nortriptyline). Clinically monitor **Na+ (SIADH), K+, AST/ALT/bilirubin** (rare DILI; fewest FAERS reports among 6 SSRIs, Wu, *Front Pharmacol* 2026, PMID 42518339), **eGFR/creatinine, glucose/HbA1c, lipids**, bleeding, and **ECG/QTc** with polypharmacy.

```json
{
  "id": "fluvoxamine",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Fluvoxamine",
  "name_en": "Fluvoxamine",
  "subtitle_fr": "ISRS & agoniste sigma-1 — exploration neuro-inflammatoire hors AMM (non démontré en longévité)",
  "subtitle_en": "SSRI & sigma-1 agonist — exploratory neuroinflammatory repurposing (unproven for longevity)",
  "verdict_fr": "Niveau 3 — Exploratoire / Preuves insuffisantes en longévité (ordonnance uniquement, discussion médicale)",
  "verdict_en": "Tier 3 — Exploratory / Insufficient longevity evidence (Rx-only, physician discussion only)",
  "profile_fr": "La fluvoxamine est un inhibiteur sélectif de la recapture de la sérotonine (ISRS) générique hors brevet, approuvé par la FDA dans le TOC (adultes et ≥8 ans) et dans certains pays européens pour le TOC et l’épisode dépressif majeur. Elle se distingue des autres ISRS par une forte affinité agoniste pour le récepteur sigma-1 (S1R) du réticulum endoplasmique. En modèles précliniques (sepsis murin, leucocytes humains, PMID 30728287), l’activation de l’axe S1R-IRE1 freine l’expression de cytokines pro-inflammatoires. Aucune AMM n’existe en prévention du vieillissement : tout usage en dehors de la psychiatrie relève du hors AMM et d’une évaluation médicale.",
  "profile_en": "Fluvoxamine is an off-patent prescription SSRI FDA-approved for obsessive-compulsive disorder (OCD, adults and ages ≥8) and approved in various European jurisdictions for OCD and major depressive episodes. Unlike most SSRIs, it acts as a potent agonist of the endoplasmic-reticulum sigma-1 receptor (S1R). In preclinical models of sepsis and human blood leukocytes (PMID 30728287), S1R-IRE1 modulation restrains hypercytokinemia and ER stress signaling. It holds no regulatory approval for aging or longevity; any non-psychiatric use is strictly off-label and restricted to clinician-supervised settings or clinical trials.",
  "dose_form_fr": "Médicament sur ordonnance uniquement (maléate de fluvoxamine en comprimés oraux, ex. 25, 50 ou 100 mg selon marchés). Synthèse destinée exclusivement à la discussion avec un médecin — aucun conseil de posologie personnelle ni d’automédication. Schémas observés dans les essais randomisés publiés hors psychiatrie : 100 mg 3×/j pendant 15 j (STOP COVID, JAMA 2020), 100 mg 2×/j pendant 10 j (TOGETHER, 2022), 50 mg 2×/j pendant 10 j ou 50 mg 2×/j à J1 puis 100 mg 2×/j pendant 12 j (ACTIV-6, 2023), et 100 mg 2×/j pendant 60 j (fatigue post-COVID, Ann Intern Med 2026). L’arrêt brutal expose à un syndrome de sevrage sérotoninergique.",
  "dose_form_en": "Prescription-only medication (fluvoxamine maleate oral tablets, commonly 25, 50, or 100 mg depending on jurisdiction). Summary strictly for physician discussion — never personal dosing or self-medication advice. Observed regimens in published non-psychiatric RCTs include: 100 mg three times daily for 15 days (STOP COVID, JAMA 2020), 100 mg twice daily for 10 days (TOGETHER, 2022), 50 mg twice daily for 10 days or 50 mg twice daily day 1 then 100 mg twice daily for 12 days (ACTIV-6, 2023), and 100 mg twice daily for 60 days (Long COVID fatigue, Ann Intern Med 2026). Abrupt cessation risks SSRI discontinuation symptoms.",
  "safety_fr": "Avertissement encadré FDA (classe antidépresseurs) : risque accru d’idées et comportements suicidaires chez l’enfant, l’adolescent et le jeune adulte (18–24 ans). Contre-indications strictes FDA : IMAO (délai de 14 j), linézolide, bleu de méthylène IV, tizanidine, thioridazine, alosétron et pimozide ; le rameltéon est fortement déconseillé/contre-indiqué (exposition massive). Interaction potentiellement fatale avec la clozapine (PMID 42618825) et vigilance avec warfarine/théophylline/caféine. Risques de syndrome sérotoninergique, saignements et hyponatrémie/SIADH (sujets âgés, diurétiques). Suivi biologique discuté selon le terrain : natrémie (Na+), kaliémie (K+), AST/ALT/bilirubine, créatinine/DFGe, glycémie/HbA1c, bilan lipidique et ECG/QTc si polymédication.",
  "safety_en": "FDA Boxed Warning (antidepressant class): increased risk of suicidal thoughts and behaviors in children, adolescents, and young adults (ages 18–24). Strict FDA contraindications: MAOIs (14-day washout), linezolid, IV methylene blue, tizanidine, thioridazine, alosetron, and pimozide; ramelteon co-administration should be avoided/is contraindicated due to extreme exposure increases. Potentially fatal interaction with clozapine (PMID 42618825), plus toxicity risks with warfarin, theophylline, and caffeine. Monitor for serotonin syndrome, bleeding, and hyponatremia/SIADH (especially older adults/diuretics). Clinician-guided labs/monitoring include Na+, K+, AST/ALT/bilirubin, creatinine/eGFR, glucose/HbA1c, lipids, and ECG/QTc in polypharmacy.",
  "human_evidence_fr": "Aucun essai randomisé humain n’évalue la fluvoxamine sur la longévité, la durée de vie en bonne santé ou la mortalité toutes causes. En COVID-19 aigu ambulatoire, les signaux initiaux positifs — STOP COVID (n=152 ; 0/80 vs 6/72 détériorations, JAMA 2020) et TOGETHER (n=1 497 ; RR 0,68 [ICr 95 % 0,52–0,88], Lancet Glob Health 2022) — n’ont pas été répliqués dans COVID-OUT (n=1 323 ; aOR 0,94 [0,66–1,36], NEJM 2022), ACTIV-6 faible dose (n=1 288) ou forte dose (n=1 175 analysés ; HR 0,99 [0,89–1,09], JAMA 2023), ni dans une revue systématique de 124 ECR (BMC Infect Dis 2026). Signal exploratoire positif dans la fatigue post-COVID (n=399 ; FSS −0,43 à J60, −0,58 à J90, prob. supériorité 99 %, durabilité >J90 inconnue, Ann Intern Med 2026). Efficacité confirmée dans son AMM psychiatrique (TOC adulte, SMD −0,63, Lancet Psychiatry 2026).",
  "human_evidence_en": "Zero human randomized trials evaluate fluvoxamine for longevity, healthspan, epigenetic clocks, or all-cause mortality. In acute outpatient COVID-19, early positive signals—STOP COVID (n=152; 0/80 vs 6/72 deterioration, JAMA 2020) and TOGETHER (n=1,497; RR 0.68 [95% CrI 0.52–0.88], Lancet Glob Health 2022)—failed to replicate in COVID-OUT (n=1,323; aOR 0.94 [0.66–1.36], NEJM 2022), ACTIV-6 low-dose (n=1,288) or higher-dose (n=1,175 analyzed; HR 0.99 [0.89–1.09], JAMA 2023), and a 124-RCT systematic review (BMC Infect Dis 2026). One exploratory adaptive RCT in Long COVID fatigue showed FSS improvement (n=399; −0.43 day 60, −0.58 day 90, 99% posterior probability; post-day-90 durability unknown, Ann Intern Med 2026). Strong efficacy persists in licensed adult OCD (SMD −0.63, Lancet Psychiatry 2026).",
  "pk_liver_fr": "Pharmacocinétique non linéaire (hausse disproportionnée de l’AUC à fortes doses), liaison protéique ~77 %, métabolites inactifs éliminés par voie rénale. Demi-vie plasmatique : ~13–15 h en dose unique, ~17–26 h à l’état d’équilibre (atteint en ~10–14 j). Puissant inhibiteur de CYP1A2 et CYP2C19 (implication aussi de CYP2D6), expliquant un risque élevé d’interactions. Chez le sujet âgé : clairance réduite ~50 %, Cmax ~+40 %, demi-vie prolongée. Insuffisance hépatique : clairance réduite ≥30 % (prudence rénale également). Une étude de 38 298 dosages sériques montre des concentrations +78 % plus élevées chez la femme (IC 95 % 33–139 %, Br J Psychiatry 2026). Élévations transitoires des transaminases ; hépatotoxicité aiguë idiosyncrasique très rare (LiverTox ; moins de notifications FAERS que 5 autres ISRS, Front Pharmacol 2026).",
  "pk_liver_en": "Nonlinear pharmacokinetics (disproportionate AUC rise at higher exposures), ~77% plasma protein binding, and renally excreted inactive metabolites. Mean elimination half-life is ~13–15 h after a single dose and ~17–26 h at steady state (~10–14 days). It is a strong inhibitor of CYP1A2 and CYP2C19 (with CYP2D6 involvement), driving severe drug-drug interactions. Older adults exhibit ~50% lower clearance and ~40% higher Cmax; hepatic impairment lowers clearance by ~30% or more (caution also warranted in renal impairment). Across 38,298 TDM samples, women had +78% higher serum concentrations than men (95% CI 33–139%, Br J Psychiatry 2026). Transient aminotransferase rises occur; acute idiosyncratic DILI is rare (LiverTox; fewest FAERS reports among 6 SSRIs, Front Pharmacol 2026).",
  "pmids": [
    "42832803",
    "34717820",
    "36070710",
    "37976072",
    "42902159",
    "43014332",
    "41135546",
    "43219131"
  ],
  "refs": [
    {
      "label": "Reis G et al. Ann Intern Med 2026 — Long COVID Fatigue RCT (PMID 42832803)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42832803/"
    },
    {
      "label": "Reis G et al. Lancet Glob Health 2022 — TOGETHER Trial (PMID 34717820)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34717820/"
    },
    {
      "label": "Bramante CT et al. N Engl J Med 2022 — COVID-OUT Trial (PMID 36070710)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36070710/"
    },
    {
      "label": "Stewart TG et al. JAMA 2023 — ACTIV-6 Higher-Dose Trial (PMID 37976072)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37976072/"
    },
    {
      "label": "Pillinger T et al. Lancet 2025 — Antidepressant Physiological NMA (PMID 41135546)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41135546/"
    },
    {
      "label": "NCBI LiverTox Bookshelf Portal (NBK547852)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK547852/"
    }
  ]
}
```