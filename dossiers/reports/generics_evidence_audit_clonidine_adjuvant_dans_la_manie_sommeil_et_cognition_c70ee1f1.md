<!-- task_key=generics_evidence_audit:clonidine_adjuvant_dans_la_manie_sommeil_et_cognition | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Clonidine (Adjuvant Manie, Sommeil & Cognition) — Clinical Audit (`rx: true`)

> **Doctor-discussion summary ONLY.** Prescription-only (Rx) centrally acting alpha-2 adrenergic agonist. No personal dosing, initiation, tapering, or self-medication advice.

## Verdict: `TIER_3` — Low-Grade Off-Label Psychiatric Evidence

Clonidine has **no human evidence for longevity, healthspan extension, dementia prevention, or cognitive enhancement**. One modern DB-PCT (`PMID 34990968`) shows modest adjunctive benefit with lithium for acute bipolar I mania and subjective sleep; cognitive, REM, delirium, and geriatric safety signals are neutral to unfavorable.

## 1. Regulatory & Off-Label Status

- **FDA-approved:** Hypertension (IR oral; 7-day transdermal patch), pediatric ADHD 6–17 y (ER tablets), severe cancer pain (epidural).
- **Off-label:** Adjunctive bipolar mania, adult insomnia, PTSD nightmares, substance withdrawal, delirium agitation, cognitive modulation.

## 2. Landmark Human Clinical Evidence

### Acute Bipolar Mania & Sleep
- **Ahmadpanah et al., 2022 (`PMID 34990968`, DB-PCT, 24 d):** 70 bipolar I manic inpatients (mean 37.4 y; 15.7% female) on therapeutic lithium received adjuvant clonidine (**observed regimen:** 0.2–0.6 mg/d) or placebo. YMRS mania and subjective sleep improved more with clonidine (medium between-group effect sizes). Cognitive scores improved equally in both arms (no extra benefit or harm).
- **Singal et al., 2023 (`PMID 37190511`, SR):** 9 studies (n=222; 5 RCTs, n=159). Heterogeneous placebo-controlled results; lithium/valproate outperformed clonidine in individual RCTs. Common AEs: hypotension, depression, somnolence. Rating: **low-grade adjunct evidence**; inconclusive monotherapy.
- **Giannini et al., 1986 (`PMID 3098118`, DB crossover, n=24):** Lithium outperformed clonidine; hypotension (n=8) and depression (n=7) occurred.
- **Cao et al., 2026 (`PMID 43242913`, SR, 16 studies, n=1,313):** Mostly pediatric ADHD; melatonin/ramelteon were better tolerated, while clonidine aided sleep with sedation (**use with caution**; adult data scarce).
- **Sleep physiology (`PMID 6994771`, `21261452`, `21493010`):** Evening oral clonidine (0.15, 0.30 mg) dose-dependently reduced REM sleep in healthy males. Suppressing sleep-period norepinephrine impaired odor-recognition memory consolidation and abolished emotional temporal-order memory superiority during early SWS-rich sleep (n=15).

### Cognition, Delirium & Mortality
- **Jäkälä et al., 1999 (`PMID 10192826`, DB-PCT):** Unlike guanfacine (29 ug/kg), clonidine (0.5, 2, 5 ug/kg) disrupted spatial working memory, increased impulsive planning, and slowed set-shifting.
- **Hall et al., 2001 (`PMID 11575409`, n=8):** IV 4 ug/kg/h (~2 ng/mL) caused sedation, memory impairment, and lower DSST scores.
- **Mohr et al., 1989 (`PMID 2650662`, DB-PCT, n=8 Alzheimer's):** No statistically significant cognitive change at any dose, including side-effect doses.
- **Denolle et al., 2002 (`PMID 12685512`, 15 d crossover, n=15 older hypertensives, mean 63 y):** Deleterious sedative psychometric and EEG shifts (lower alpha, higher delta/theta).
- **Walsh et al., 2025 — A2B (`PMID 40388916`, JAMA, n=1,404 ICU):** Clonidine vs propofol gave no extubation advantage (HR 1.05, 95% CI 0.95–1.17; P=0.34), similar 180-d mortality (HR 1.04, 95% CI 0.82–1.31), and higher severe bradycardia <50 bpm (RR 1.58, 95% CI 1.33–1.88) and agitation (RR 1.55, 95% CI 1.22–1.97).
- **Yan et al., 2026 (`PMID 43127641`, NMA, 39 RCTs, n=8,019 cardiac surgery):** Linked to prolonged postoperative delirium duration (MD 2.2, 95% CI 1.4–2.9).

## 3. PK, Contraindications, Withdrawal & Monitoring

- **PK (DailyMed FDA label; `PMID 3293868`):** Oral bioavailability 70–80%, peak 1–3 h (IR); ~50% hepatic metabolism; **40–60% excreted unchanged in urine (24 h)**. t1/2 is 12–16 h normally, up to **~41 h in severe renal impairment** (minimal hemodialysis removal). Transdermal steady state ~day 4 (7-day patch).
- **Contraindications & cautions:** Hypersensitivity (rash, urticaria, angioedema). Cautions: sick sinus syndrome, AV block, severe bradycardia, hypotension, depression, sleep apnea, coronary/cerebrovascular disease.
- **Rebound HTN (`PMID 760743`):** Abrupt stop (900 ug/d, n=14) triggered BP/HR surges in nearly all (7/14 symptomatic; 3/14 severe rescue within 12–60 h); beta-blockers alone do not block BP spikes.
- **Beers Criteria 2023 (`PMID 37139824`):** Strongly avoid as first-line antihypertensive in >=65 y (CNS effects, bradycardia, orthostasis; low evidence, strong recommendation).
- **Physician-directed monitoring:** Seated/standing BP, HR/ECG, `eGFR`/creatinine, `Na+`/`K+`, **lithium trough** if co-prescribed, baseline `AST`/`ALT`, `HbA1c`/lipids for cardiometabolic baseline, mood, falls, adherence.

```json
{
  "id": "clonidine_adjuvant_dans_la_manie_sommeil_et_cogn",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Clonidine (adjuvant manie, sommeil, cognition)",
  "name_en": "Clonidine (adjunctive mania, sleep, cognition)",
  "subtitle_fr": "Agoniste alpha-2 adrénergique central (Rx hors AMM en psychiatrie/sommeil ; aucun gain cognitif ni longévité)",
  "subtitle_en": "Central alpha-2 adrenergic agonist (off-label Rx in psychiatry/sleep; no cognitive or longevity benefit)",
  "verdict_fr": "Preuve faible et limitée à la manie bipolaire aiguë en adjuvant du lithium (et sommeil subjectif court terme) ; aucun bénéfice cognitif ni de longévité, avec risques gériatriques notables (Critères de Beers 2023). TIER 3.",
  "verdict_en": "Low-grade evidence limited to adjunctive acute bipolar mania with lithium (and short-term subjective sleep); no cognitive or longevity benefit, with notable geriatric risks (2023 AGS Beers Criteria). TIER 3.",
  "profile_fr": "La clonidine est un agoniste central des récepteurs alpha-2 adrénergiques (générique Rx, brevet expiré) réduisant la libération de noradrénaline. Elle est approuvée par la FDA dans l'hypertension, le TDAH pédiatrique (6–17 ans, libération prolongée) et certaines douleurs cancéreuses (voie péridurale). Son usage dans la manie bipolaire aiguë, l'insomnie ou la modulation cognitive est hors AMM. Elle ne dispose d'aucune preuve humaine de longévité ni de neuroprotection et vise surtout à freiner l'hyperactivation noradrénergique à discuter avec un médecin.",
  "profile_en": "Clonidine is an off-patent Rx centrally acting alpha-2 adrenergic agonist that reduces norepinephrine release. FDA-approved indications are hypertension, pediatric ADHD (ages 6–17, extended-release), and severe cancer pain (epidural). Use in acute bipolar mania, insomnia, or cognitive modulation is off-label. It lacks human evidence for longevity, healthspan extension, or neuroprotection; any clinical role centers on short-term modulation of noradrenergic hyperarousal under physician supervision.",
  "dose_form_fr": "Formes Rx existantes : comprimés oraux à libération immédiate (IR) et patchs transdermiques 7 jours (hypertension), comprimés à libération prolongée (ER, TDAH pédiatrique). Schémas observés uniquement dans les essais (aucun conseil de posologie personnelle) : 0,2 à 0,6 mg/j en adjuvant du lithium sur 24 jours dans la manie bipolaire aiguë (PMID 34990968) ; doses uniques vespérales de 0,15 et 0,30 mg dans des études de sommeil chez volontaires sains. Toute initiation ou décroissance progressive relève exclusivement du médecin prescripteur.",
  "dose_form_en": "Available Rx formulations include immediate-release (IR) oral tablets and 7-day transdermal patches (hypertension), plus extended-release (ER) tablets (pediatric ADHD). Regimens strictly as observed in clinical trials (NOT personal dosing advice): 0.2 to 0.6 mg/day adjunct to lithium for 24 days in acute bipolar I mania (PMID 34990968); single evening doses of 0.15 and 0.30 mg in healthy-volunteer sleep studies. Any prescribing or gradual taper requires direct physician supervision.",
  "safety_fr": "Contre-indication : hypersensibilité connue (éruption, urticaire, angio-œdème). Risques majeurs : hypotension orthostatique, bradycardie sévère, sédation, dépression, apnée du sommeil aggravée et hypertension rebond grave à l'arrêt brutal (sevrage médical progressif indispensable). Les critères AGS Beers 2023 (PMID 37139824) recommandent d'éviter la clonidine en 1re ligne de l'hypertension chez les ≥65 ans. Surveillance médicale : PA assise/debout, FC/ECG (bloc AV), eGFR/créatinine, Na+/K+, lithiémie si lithium associé, bilan hépatique, HbA1c/lipides selon risque, humeur et risque de chute.",
  "safety_en": "Contraindication: known hypersensitivity (rash, urticaria, angioedema). Major risks: orthostatic hypotension, severe bradycardia, sedation, depression, worsened sleep-disordered breathing, and potentially dangerous rebound hypertension upon abrupt discontinuation (requires gradual medical taper). 2023 AGS Beers Criteria (PMID 37139824) strongly recommend avoiding clonidine as first-line hypertension therapy in adults ≥65 y. Monitoring to discuss with a physician: seated/standing BP, HR/ECG (AV block), eGFR/creatinine, Na+/K+, lithium trough levels if co-prescribed, baseline LFTs, HbA1c/lipids if cardiometabolic risk, mood, and fall risk.",
  "human_evidence_fr": "ECR double aveugle (n=70, manie bipolaire I aiguë, 24 j, PMID 34990968) : en adjuvant du lithium, amélioration modérée vs placebo de la manie (YMRS) et du sommeil subjectif, sans gain ni perte cognitive. Revue systématique (9 études, n=222 ; 5 ECR, n=159, PMID 37190511) : preuve faible en adjuvant, non concluante en monothérapie ; le lithium surpassait la clonidine (n=24, PMID 3098118). Cognition : altération mémoire de travail/planification vs guanfacine (PMID 10192826) et nul dans Alzheimer (n=8, PMID 2650662). Essai A2B (n=1404, JAMA 2025, PMID 40388916) : aucun gain d'extubation ni de mortalité 180 j (HR 1,04), mais plus de bradycardie <50 bpm (RR 1,58) et d'agitation (RR 1,55). NMA 2026 (n=8019, PMID 43127641) : délirium post-opératoire prolongé (DM 2,2 ; IC 95% 1,4–2,9).",
  "human_evidence_en": "In a 24-day DB-PCT (n=70, bipolar I acute mania, PMID 34990968), adjuvant clonidine with lithium improved mania (YMRS) and subjective sleep over placebo (medium effects), with neutral cognition. Systematic review (9 studies, n=222; 5 RCTs, n=159, PMID 37190511): low-grade adjunctive evidence, inconclusive monotherapy; lithium outperformed clonidine (n=24, PMID 3098118). Cognition: disrupted working memory/planning vs guanfacine (PMID 10192826); null in Alzheimer's (n=8, PMID 2650662). A2B ICU trial (n=1404, JAMA 2025, PMID 40388916): no extubation or 180-d mortality benefit (HR 1.04); higher bradycardia <50 bpm (RR 1.58) and agitation (RR 1.55). 2026 NMA (n=8019, PMID 43127641): prolonged post-cardiac-surgery delirium (MD 2.2, 95% CI 1.4–2.9).",
  "pk_liver_fr": "Selon la notice FDA (DailyMed), la biodisponibilité orale est de 70–80 % (pic plasmatique 1–3 h en comprimé IR). Environ 50 % de la dose absorbée est métabolisée par le foie et 40–60 % est excrétée sous forme inchangée dans les urines en 24 h. La demi-vie plasmatique est de 12–16 h si la fonction rénale est normale, mais peut atteindre ~41 h en insuffisance rénale sévère (épuration minimale en hémodialyse), justifiant prudence et suivi de l'eGFR. La forme transdermique atteint l'état d'équilibre vers le 4e jour (diffusion sur 7 jours). Aucun signal majeur d'hépatotoxicité idiosyncratique dans l'étiquetage standard, mais la clairance hépatique justifie un bilan initial AST/ALT.",
  "pk_liver_en": "Per FDA labeling (DailyMed), oral bioavailability is 70–80% with IR peak plasma concentrations in 1–3 h. About 50% of the absorbed dose undergoes hepatic metabolism and 40–60% is excreted unchanged in urine within 24 h. Elimination half-life is 12–16 h with normal renal function but prolongs up to ~41 h in severe renal impairment (minimal hemodialysis clearance), warranting caution and eGFR monitoring. Transdermal patches reach steady state around day 4 (7-day release). Major idiosyncratic hepatotoxicity is not a prominent label warning, yet hepatic clearance supports baseline AST/ALT monitoring.",
  "pmids": [
    "34990968",
    "37190511",
    "3098118",
    "10192826",
    "2650662",
    "40388916",
    "43127641",
    "37139824"
  ],
  "refs": [
    {
      "label": "PubMed — Ahmadpanah et al. (2022), J Psychiatr Res (PMID 34990968)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34990968/"
    },
    {
      "label": "PubMed — Singal et al. (2023), Brain Sci (PMID 37190511)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37190511/"
    },
    {
      "label": "PubMed — Walsh et al. (2025), JAMA A2B Trial (PMID 40388916)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40388916/"
    },
    {
      "label": "PubMed — Yan et al. (2026), Perioper Med NMA (PMID 43127641)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43127641/"
    },
    {
      "label": "PubMed — 2023 AGS Beers Criteria (PMID 37139824)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37139824/"
    },
    {
      "label": "DailyMed (NLM/FDA) — Clonidine Hydrochloride Tablets Label",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=f30324be-47b6-7f54-e053-2995a90a3ad4"
    }
  ]
}
```