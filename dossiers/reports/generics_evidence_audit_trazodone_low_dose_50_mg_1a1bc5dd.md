<!-- task_key=generics_evidence_audit:trazodone_low_dose_50_mg | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Trazodone (Low-Dose 50 mg) — Clinical Evidence Audit

> **Rx-Only — Physician-Discussion Summary Only.** Not personal dosing, prescribing, or self-medication advice. Off-label use requires clinician assessment.

## 1. Verdict: TIER_3 (Experimental / Weak–Mixed Geroprotective Evidence)

Low-dose trazodone (commonly studied at 50 mg nightly) improves short-term subjective sleep quality and shows lower acute mortality than atypical antipsychotics after delirium. However, **zero human trials show lifespan, healthspan, or geroprotection gains**, larger dementia studies show **no cognitive benefit**, the **AASM advises against** chronic insomnia use, and **orthostasis, falls, QTc prolongation, and CYP3A4 interactions** remain important risks in older adults.

## 2. Regulatory & Off-Label Status

- **FDA:** Approved Dec 1981 for major depressive disorder (ex-Desyrel; generic). **Off-label** for insomnia, delirium, MCI, and dementia.
- **Europe:** National approvals (e.g., Trazolan/generics in Belgium, FAMHP; compassionate-access AAC via ANSM in France).

## 3. Landmark Human Evidence

| Domain | Study (PMID) | Design / N | Key Outcome | Caveat |
| :--- | :--- | :--- | :--- | :--- |
| Insomnia dose–response | Clin Drug Investig 2026 (43018915) | 13 RCTs, n=1,366 | Subjective SQ: Cohen’s d=0.67 (0.36–0.98; I²=80.9%); plateau ~50 mg/d (exploratory ED50 15.2, ED95 38.2 mg/d). | High heterogeneity; sparse long-term data. |
| PSG architecture | Sci Rep 2022 (36002579) | 11 RCTs, n=466 | TST +39.88 min (14.44–65.32); N3 SMD 1.61; LPS −19.30 min; NAs −0.67; WASO −0.42. Drowsiness OR 2.53; ↓ appetite OR 2.81. | GRADE: very low (TST/N3), low (LPS/WASO). |
| Insomnia placebo RCTs | Sleep Med 2018 (29680424) | 7 RCTs, n=429 | No SE% gain (SMD 0.09, p=0.53); SQ improved (SMD −0.41, p=0.05); NAs −0.51. | Short-term trials; no SL/TST/WASO gain. |
| Guideline | AASM 2017 (27998379) | GRADE guideline | **Recommends against** trazodone for chronic insomnia. | Unfavorable benefit–harm ratio. |
| AD sleep RCT | Camargos 2014 (24495406); Cochrane (27851868) | RCT, n=30 (50 mg, 2 wk) | TST +42.5 min (Cochrane MD 42.46, 0.9–84.0); SE +8.53% (1.9–15.1); no WASO/cognition/ADL gain. | Low-quality evidence; very small. |
| Cognition cohort | Int J Geriatr Psychiatry 2022 (34564898) | 3 UK cohorts, n=2,199 (406 trazodone, 2.2 yr) | **No cognitive benefit** vs citalopram/mirtazapine; greater MMSE decline vs citalopram (0.26, 0.03–0.49; p=0.03). | Contradicts n=50 retrospective cohort (30689583). |
| Cognition RCT | Naunyn Schmiedebergs 2026 (40586866) | RCT, n=60 (6 mo) | Donepezil + trazodone (25–100 mg/d) vs donepezil: **no cognitive benefit**; more tiredness. | REST MCI RCT (39422935, NCT05282550) pending. |
| Post-delirium safety | Lancet Healthy Longev 2025 (41448219) | 11,678 vs 29,590 | vs antipsychotics: rehosp SDHR 0.95 (0.91–0.98), delirium 0.80, mortality HR 0.84 (0.79–0.90); falls 0.93. | Active comparator, **not** placebo. |

*Additional safety:* Medicare claims (n=1,699,913; 35658904): insomnia drugs OR 2.34 (2.31–2.36) for falls vs non-sleep-disordered controls, highest with trazodone and benzodiazepines (residual confounding possible). Driving/psychomotor caution noted (28718182).

## 4. Observed Trial Regimens (Informational Only)

Insomnia and AD trials most commonly studied **50 mg oral IR nightly** (range 25–100 mg/d). Higher antidepressant doses (≥150 mg/d) raise orthostasis, sedation, and dropouts without added sleep plateau benefit.

## 5. Pharmacokinetics & Interactions

- **Half-life:** Biphasic (initial ~3–6 h; terminal **~5–9 h**).
- **Metabolism:** Hepatic **CYP3A4** → active **mCPP** (CNS effects; rare false-positive amphetamine urine screens).
- **Interactions:** Strong CYP3A4 inhibitors (ritonavir, ketoconazole, clarithromycin) markedly increase levels (ritonavir: AUC **2.4×**, t½ **2.2×**; hypotension/arrhythmia risk). Inducers (carbamazepine) lower exposure.

## 6. Contraindications, Risks & Lab Monitoring

- **Contraindications:** MAOIs concurrently or within 14 days (incl. linezolid, IV methylene blue); hypersensitivity.
- **FDA Boxed Warning:** Suicidality risk in ≤24 years; monitor mood/behavior across ages.
- **Key risks:** Alpha-1 orthostasis/syncope/falls, next-day sedation, QTc prolongation/torsades, serotonin syndrome, hyponatremia/SIADH, rare **priapism** (urological emergency; ~1/3 reported cases needed surgery).
- **Monitoring to discuss:** Serum **Na+**, orthostatic BP/HR, **ECG/QTc**, **ALT/AST**, **eGFR** (caution in severe impairment), and contextual **CBC/lipids/HbA1c** (relatively metabolically neutral vs antipsychotics).

```json
{
  "id": "trazodone_low_dose_50_mg",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Trazodone (Faible dose 50 mg)",
  "name_en": "Trazodone (Low-Dose 50 mg)",
  "subtitle_fr": "Antidépresseur SARI générique hors AMM (sommeil & vieillissement cérébral)",
  "subtitle_en": "Generic off-label SARI antidepressant (sleep & brain aging)",
  "verdict_fr": "Niveau 3 (Rx) : aucune preuve de longévité ni de bénéfice cognitif en essai randomisé. Utilité symptomatique à court terme dans le sommeil sous contrôle médical, mais déconseillée par l’AASM dans l’insomnie chronique vu les risques de sédation et de chutes.",
  "verdict_en": "Tier 3 (Rx): no human longevity evidence and no cognitive benefit in randomized dementia trials. Short-term symptomatic sleep signal under medical supervision, yet AASM recommends against routine chronic insomnia use due to sedation, hypotension, and fall risks.",
  "profile_fr": "La trazodone est un antidépresseur atypique générique (SARI : antagoniste 5-HT2A et inhibiteur faible de la recapture de la sérotonine), approuvé par la FDA depuis 1981 (ex-Desyrel) dans le trouble dépressif majeur. À faible dose, son profil est dominé par le blocage des récepteurs 5-HT2A, H1 et alpha-1-adrénergiques, d’où son usage fréquent hors AMM pour le sommeil. En géroscience, l’intérêt repose sur l’hypothèse d’une hausse du sommeil lent profond (stade N3) et de la clairance protéique cérébrale, mais aucune étude humaine n’arévélé de gain de mortalité ou de longévité en population saine. En Europe, elle relève d’autorisations nationales (ex. Trazolan en Belgique ; accès encadré via AAC/ANSM en France). Fiche strictement informative pour discussion médicale (Rx uniquement).",
  "profile_en": "Trazodone is an off-patent atypical antidepressant (SARI: 5-HT2A antagonist and weak serotonin reuptake inhibitor), FDA-approved since 1981 (formerly Desyrel) for major depressive disorder. At lower exposures, pharmacology is dominated by 5-HT2A, H1, and alpha-1-adrenergic blockade, driving widespread off-label prescribing for insomnia. Geroscience interest stems from slow-wave sleep (N3) enhancement and preclinical neurodegeneration hypotheses, yet zero human trials demonstrate lifespan, mortality, or biological-aging benefit in healthy adults. In Europe it is authorized nationally (e.g., Trazolan in Belgium; restricted compassionate-access framework via ANSM in France). Strictly a physician-discussion summary (Rx only).",
  "dose_form_fr": "Médicament sur ordonnance uniquement (comprimés oraux à libération immédiate de 50 mg sécables dans les pays commercialisés). Aucune posologie personnelle ni auto-médication ne doit être déduite de cette fiche. Dans les essais publiés sur le sommeil et la maladie d’Alzheimer, le schéma le plus étudié est une administration vespérale de 50 mg/jour (plage 25 à 100 mg/j selon les protocoles). Une méta-analyse dose-réponse de 2026 (13 ECR, n = 1 366) indique un plateau d’efficacité subjective autour de 50 mg/j avec des estimations exploratoires DE50 à 15,2 mg/j et DE95 à 38,2 mg/j, alors que l’escalade posologique accroît les arrêts pour effets indésirables. Hors AMM pour l’insomnie et la cognition.",
  "dose_form_en": "Prescription-only medication (oral immediate-release tablets; 50 mg scored tablets where marketed). This summary provides zero personal dosing or self-medication advice. Across published sleep and Alzheimer’s disease RCTs, the most frequently observed trial regimen is 50 mg once nightly (with broader trial ranges of 25–100 mg/day). A 2026 dose-response meta-analysis (13 RCTs, n = 1,366) reported subjective sleep-quality gains plateauing around 50 mg/day (exploratory ED50 15.2 mg/day; ED95 38.2 mg/day), whereas dose escalation trended toward more adverse-event discontinuations. Strictly off-label for insomnia and cognition (FDA-approved only for major depressive disorder).",
  "safety_fr": "Contre-indications majeures : association ou relais à moins de 14 jours d’un IMAO (y compris linézolide ou bleu de méthylène IV), hypersensibilité. Avertissement encadré FDA : risque suicidaire accru chez les ≤ 24 ans. Risques notables chez l’adulte âgé : hypotension orthostatique et syncopes (blocage alpha-1), somnolence résiduelle diurne (OR 2,53 ; IC95 % 1,14–5,64) altérant la conduite, chutes (cohorte Medicare n = 1,7 M ; biais résiduel possible), allongement du QTc/torsades de pointes, syndrome sérotoninergique, hyponatrémie/SIADH et priapisme rare nécessitant une prise en charge urologique urgente. Bilan médical à discuter : natrémie (Na+), tension orthostatique, ECG/QTc, fonction hépatique (ALT/AST), créatinine/DFGe et bilan métabolique de base.",
  "safety_en": "Key contraindications: concurrent MAOIs or use within 14 days of stopping an MAOI (including linezolid or IV methylene blue), and hypersensitivity. FDA boxed warning: increased suicidal thoughts/behaviors in patients aged ≤ 24 years. Major aging-relevant risks: alpha-1-mediated orthostatic hypotension and syncope, daytime drowsiness (OR 2.53; 95% CI 1.14–5.64) and driving impairment, falls (elevated risk in a 1.7M Medicare cohort, though confounding possible), QTc prolongation/torsades de pointes, serotonin syndrome, hyponatremia/SIADH, and rare priapism (urological emergency). Monitoring to discuss with a clinician: serum Na+, orthostatic vitals, ECG/QTc, liver enzymes (ALT/AST), eGFR, and baseline metabolic panel.",
  "human_evidence_fr": "Sommeil : dans la méta-analyse dose-réponse 2026 (13 ECR, n = 1 366), la qualité subjective s’améliore (d de Cohen = 0,67 ; IC95 % 0,36–0,98 ; I² = 80,9 %). En polysomnographie (11 ECR, n = 466), le temps total de sommeil (+39,9 min) et le stade N3 (DMS 1,61) augmentent, mais la certitude GRADE est très faible à faible. Une revue antérieure (7 ECR, n = 429) ne trouvait aucun gain sur l’efficacité du sommeil. L’AASM (2017) déconseille son usage dans l’insomnie chronique. Alzheimer/cognition : un petit ECR à 50 mg (n = 30, 2 sem. ; revue Cochrane 2016) augmente le sommeil nocturne de 42,5 min (preuve faible) sans effet cognitif. Une cohorte britannique (n = 2 199 ; 406 sous trazodone) n’a montré aucun bénéfice cognitif, et un déclin MMSE plus marqué face au citalopram. L’ECR REST (NCT05282550) reste en attente de résultats. En post-délirium (n = 41 268), mortalité moindre face aux antipsychotiques (HR 0,84).",
  "human_evidence_en": "Sleep: a 2026 dose-response meta-analysis (13 RCTs, n = 1,366) found moderate short-term subjective sleep-quality improvement (Cohen’s d = 0.67; 95% CI 0.36–0.98; I² = 80.9%). A PSG meta-analysis (11 RCTs, n = 466) showed increased TST (+39.9 min) and N3 sleep (SMD 1.61), but GRADE certainty was very low to low. An earlier meta-analysis (7 RCTs, n = 429) found no sleep-efficiency gain. AASM (2017) recommends against trazodone for chronic insomnia. Cognition/dementia: a 2-week 50 mg AD RCT (n = 30; Cochrane 2016) gained +42.5 min nocturnal sleep (low-quality evidence) with no cognitive effect. A UK dementia cohort (n = 2,199; 406 trazodone) showed zero cognitive benefit and slightly greater MMSE decline vs citalopram. The REST trial (NCT05282550) has no published efficacy results yet. Post-delirium (n = 41,268), mortality was lower vs antipsychotics (HR 0.84).",
  "pk_liver_fr": "Élimination biphasique : demi-vie terminale de 5 à 9 heures (phase initiale 3 à 6 h). Métabolisme hépatique massif via le CYP3A4 générant le métabolite actif mCPP (m-chlorophénylpipérazine), susceptible d’entraîner une somnolence résiduelle et de rares faux positifs aux amphétamines lors de dépistages urinaires. Les inhibiteurs puissants du CYP3A4 (ritonavir, kétoconazole, clarithromycine) multiplient fortement l’exposition : avec le ritonavir, l’ASC augmente de 2,4 fois et la demi-vie de 2,2 fois (majoration de l’hypotension et des arythmies). Les inducteurs CYP3A4 (carbamazépine) réduisent les taux plasmatiques. Prudence en cas d’insuffisance hépatique ou rénale sévère ; suivi clinique des transaminases et des interactions médicamenteuses requis.",
  "pk_liver_en": "Biphasic elimination with a terminal half-life of ~5–9 hours (initial phase 3–6 h). Extensively metabolized in the liver primarily by CYP3A4 to the active metabolite mCPP (m-chlorophenylpiperazine), which contributes to CNS effects and may cause occasional false-positive amphetamine urine drug screens. Strong CYP3A4 inhibitors (ritonavir, ketoconazole, clarithromycin) markedly elevate exposure—ritonavir increases trazodone AUC 2.4-fold and half-life 2.2-fold, amplifying hypotension, syncope, and arrhythmia risk. CYP3A4 inducers (e.g., carbamazepine) lower plasma levels. Caution is warranted in hepatic or severe renal impairment, with physician review of CYP3A4 co-medications and periodic liver-enzyme monitoring.",
  "pmids": [
    "43018915",
    "36002579",
    "29680424",
    "27998379",
    "24495406",
    "27851868",
    "34564898",
    "41448219"
  ],
  "refs": [
    {
      "label": "Clin Drug Investig 2026 — Dose-Response Meta-Analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43018915/"
    },
    {
      "label": "Sci Rep 2022 — PSG Sleep Architecture Meta-Analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36002579/"
    },
    {
      "label": "AASM 2017 — Chronic Insomnia Guideline (Sateia et al.)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27998379/"
    },
    {
      "label": "Int J Geriatr Psychiatry 2022 — UK Dementia Cohort",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34564898/"
    },
    {
      "label": "Lancet Healthy Longev 2025 — Delirium Safety Cohort",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41448219/"
    },
    {
      "label": "FDA DailyMed — Trazodone HCl Prescribing Label",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=43d4be17-5fae-4326-a5c4-9e25e2db6a43"
    }
  ]
}
```