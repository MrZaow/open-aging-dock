<!-- task_key=generics_evidence_audit:arotinolol | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Arotinolol — Translational Clinical Evidence Audit (Rx-Only)

> **Doctor-discussion summary only (`rx: true`).** No personal dosing, procurement, or self-medication advice.

## 1. Verdict & Regulatory Status
- **Verdict:** `TIER_3` (tier `3`) — Clinically active vasodilating alpha-1/beta-blocker with Asian surrogate RCTs, **but zero human longevity trials, zero hard-mortality CVOTs, low-quality CHF meta-analysis data, and no FDA/EMA approval.**
- **Regulatory Status:** Off-patent dual non-selective beta- and alpha-1 blocker without intrinsic sympathomimetic activity (historically *Almarl*, Japan). PMDA-approved (1986) and used in Asia for essential hypertension, angina, tachyarrhythmias, and essential tremor. **Not approved by FDA or EMA.** Any aging/longevity use is strictly off-label.

## 2. Landmark Human Trials & Meta-Analyses (NCBI `esummary`-verified)
- **Chronic Heart Failure Meta-Analysis (PMID 36588575, 2022):** 17 RCTs (n=1,717). Improved effective rate (SMD 4.07, 95% CI [2.89, 5.72]), LVEF (SMD 1.59, [0.99, 2.19]), cardiac index (SMD 0.32, [0.11, 0.53]), SV (SMD 2.00, [1.57, 2.34]), BNP (SMD -0.804, [-0.97, -0.64]), and LVEDV (SMD -0.25, [-0.45, -0.05]); no significant change in BP, HR, hs-CRP, or LVEDD. **Caveats:** Low overall trial quality (unclear randomization/allocation/blinding), extreme heterogeneity (I² up to 95.8%–98.3%), and **no pooled mortality outcome.**
- **Essential Tremor RCT (PMID 12853233, 2003):** Multicenter randomized crossover trial (n=175 enrolled, 161 completed; 6-week phases) vs propranolol. Comparable tremor reduction with superior motor-task performance scores.
- **Hypertension + CCB 1-Year RCT (PMID 24678807, 2014):** Randomized n=152 to nifedipine, amlodipine, or felodipine + arotinolol. Effective rate 51/53 with nifedipine (p<0.05); morning-peak BP control favored nifedipine/amlodipine vs felodipine (p<0.01).
- **ABPM Dippers vs Non-Dippers (PMID 11675958, 2001):** Single-blind trial (n=47, 4 weeks); effective in 78.2% dippers vs 54.2% non-dippers (NS), lowering nocturnal BP mainly in non-dippers.
- **CKD + LVH 2-Year RCT (PMID 11325074, 2001):** Randomized n=65 (SCr >1.5 mg/dL, LVH) to amlodipine + benazepril vs amlodipine + arotinolol. SCr rose in the benazepril arm (1.8 to 2.0 mg/dL) but remained stable with arotinolol, with reduced LV posterior wall thickness (abstract printed "cm" instead of mm). Smaller cohorts confirmed renal stability in elderly HTN (n=42, 24 wk, PMID 10554561) and CRF (n=10, 18.4 mo, PMID 7686085).
- **Metabolic & Tolerance Profile:** Euglycemic clamp (n=7 obese HTN vs 9 controls, 12 wk, PMID 7535191) showed unchanged insulin sensitivity. Lipids were neutral with lower ApoB/ApoA-I (n=19, 12 wk, PMID 2478285). Non-ISA profile avoided cramps/CPK rises vs pindolol/carteolol (n=78 RCT, PMID 7621844).
- **Negative Comparator RCT (PMID 9809926, 1998):** Double-blind RCT (n=24) vs carvedilol/placebo. Unlike antioxidant carvedilol, arotinolol **did not prevent nitrate tolerance**.

## 3. Observed Trial Regimens (NOT Personal Dosing)
- 10 mg/day divided BID (24 wk, older HTN, PMID 10554561) or mostly 10 mg/day (12 wk, clamp, PMID 7535191).
- 20 mg/day (1-yr CCB combos, PMID 24678807; 2-yr CKD+LVH, PMID 11325074; lipids, PMID 2478285).
- 10–20 mg BID (4-wk ABPM, PMID 11675958; 3-day comparator, PMID 9809926).
- 10, 20, or 30 mg/day vs propranolol 40, 80, or 160 mg/day in 6-wk crossover steps (tremor, PMID 12853233).

## 4. PK, Contraindications & Monitoring
- **PK & Biliary Risk:** Secondary references cite Tmax ~2 h, high protein binding, t1/2 ~7–10 h, hepatic metabolism, and predominant biliary/fecal elimination with secondary renal excretion. A **2025 *BMJ Case Rep* (PMID 39753273)** documented **cardiogenic shock with bradycardia** from delayed arotinolol clearance in biliary obstruction/cholestasis (stabilized with isoproterenol; t1/2 fell post-ERCP).
- **Contraindications:** Asthma/severe bronchospasm, severe bradycardia, 2nd/3rd-degree AV block or unpaced sick sinus syndrome, decompensated HF, cardiogenic shock, hypersensitivity. Caution in diabetes (hypoglycemia masking), abrupt cessation (rebound), and hepatic/biliary disease.
- **Physician Monitoring:** HR, BP, ECG, eGFR/creatinine, K+, AST/ALT/ALP/bilirubin, HbA1c/glucose, and lipids.

## 5. Longevity Assessment
No human longevity/lifespan trial supports arotinolol. Where FDA/EMA-approved vasodilating beta-blockers with mortality CVOTs exist (e.g., carvedilol, nebivolol, bisoprolol, metoprolol succinate), arotinolol offers no validated aging advantage.

```json
{
  "id": "arotinolol",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Arotinolol",
  "name_en": "Arotinolol",
  "subtitle_fr": "Bêta-bloquant non sélectif et alpha-1 bloquant vasodilatateur (Rx hors UE/US)",
  "subtitle_en": "Non-selective beta-blocker with alpha-1 vasodilating blockade (Rx, non-FDA/EMA)",
  "verdict_fr": "Niveau 3 — Actif sur des critères cardiovasculaires intermédiaires et le tremblement essentiel, mais aucune preuve humaine de longévité ni d’essai de mortalité ; discussion médicale uniquement.",
  "verdict_en": "Tier 3 — Active on surrogate cardiovascular and essential tremor endpoints, but zero human longevity or hard-mortality trials; physician discussion only.",
  "profile_fr": "L’arotinolol est un antagoniste mixte bêta-adrénergique non sélectif et alpha-1 adrénergique (générique hors brevet développé au Japon, nom commercial historique Almarl). Il réduit la fréquence cardiaque et les résistances périphériques sans activité sympathomimétique intrinsèque. Autorisé par la PMDA au Japon (depuis 1986) et utilisé dans certains pays d’Asie pour l’hypertension artérielle essentielle, l’angor, les tachyarythmies et le tremblement essentiel. Il n’est approuvé ni par la FDA (États-Unis) ni par l’EMA (UE) : toute utilisation pour la longévité ou le vieillissement vasculaire est purement hors AMM et sans fondement clinique direct.",
  "profile_en": "Arotinolol is an off-patent dual non-selective beta-adrenergic and alpha-1 adrenergic blocker (historically marketed in Japan as Almarl) without intrinsic sympathomimetic activity. It lowers heart rate and peripheral vascular resistance while largely preserving peripheral perfusion and metabolic neutrality. Approved by Japan’s PMDA (1986) and used regionally in Asia for mild-to-moderate essential hypertension, angina pectoris, tachyarrhythmias, and essential tremor. It is NOT approved by the FDA or EMA; any use targeting longevity, healthspan, or geroscience endpoints is strictly off-label and unsupported by dedicated human aging trials.",
  "dose_form_fr": "Forme pharmaceutique observée : comprimés oraux de chlorhydrate d’arotinolol (ex. comprimés de 10 mg sur le marché japonais ; hors FDA/EMA). Schémas observés dans les essais cliniques uniquement (aucun conseil posologique personnel) : 10 mg/j en deux prises pendant 24 semaines chez le sujet âgé hypertendu (PMID 10554561), 20 mg/j en association avec un inhibiteur calcique ou en MRC+HVG (PMID 24678807 ; 11325074), 10 à 20 mg deux fois/j en MAPA sur 4 semaines (PMID 11675958), et 10 à 30 mg/j sur 6 semaines dans le tremblement essentiel (PMID 12853233). Toute prescription ou adaptation relève exclusivement d’un médecin.",
  "dose_form_en": "Formulation observed: oral arotinolol hydrochloride tablets (e.g., 10 mg tablets in Japan; unavailable as an FDA/EMA-approved generic). Regimens observed in published clinical trials ONLY (NOT personal dosing advice): 10 mg/day divided BID for 24 weeks in older hypertensive adults (PMID 10554561), 20 mg/day paired with a CCB or in CKD+LVH (PMID 24678807; 11325074), 10–20 mg BID for 4 weeks in ABPM trials (PMID 11675958), and 10–30 mg/day across 6-week periods in essential tremor (PMID 12853233). All clinical decisions, titration, and tapering belong strictly to a supervising physician.",
  "safety_fr": "Contre-indications de classe : asthme/BPCO sévère (bronchospasme bêta-2), bradycardie sévère, bloc AV du 2e/3e degré ou maladie du sinus non appareillée, insuffisance cardiaque décompensée, choc cardiogénique et hypersensibilité. Précautions : masquage des hypoglycémies (diabète), effet rebond en cas d’arrêt brutal, et cholestase/obstruction biliaire pouvant provoquer un choc cardiogénique bradycardisant par défaut d’élimination (PMID 39753273). Suivi médical typique : FC, PA, ECG, fonction rénale (DFGe/créatinine), ionogramme (K+), bilan hépatique/biliaire (AST/ALT, bilirubine), HbA1c/glycémie et bilan lipidique. Usage sous prescription stricte.",
  "safety_en": "Class contraindications: asthma/severe bronchospastic disease (beta-2 blockade), severe bradycardia, 2nd/3rd-degree AV block or sick sinus syndrome without a pacemaker, decompensated heart failure, cardiogenic shock, and hypersensitivity. Key warnings: masks hypoglycemia symptoms in diabetes, abrupt withdrawal rebound risk, and biliary obstruction/cholestasis triggering cardiogenic shock with bradycardia via delayed elimination (PMID 39753273). Typical physician-led monitoring: HR, BP, ECG, eGFR/creatinine, K+, liver/biliary labs (AST, ALT, bilirubin), HbA1c/fasting glucose, and lipids. Rx-only; discuss alternatives where FDA/EMA drugs exist.",
  "human_evidence_fr": "Aucune étude humaine de longévité ni grand essai de mortalité cardiovasculaire (CVOT). Une méta-analyse de 17 ECR dans l’insuffisance cardiaque chronique (n=1 717, PMID 36588575) rapporte une amélioration de la FEVG (DMS 1,59), du volume d’éjection (DMS 2,00), de l’index cardiaque (DMS 0,32) et du BNP (DMS -0,804), mais sans gain démontré sur la mortalité et avec une faible qualité globale et forte hétérogénéité (I² jusqu’à 95,8 %). Dans le tremblement essentiel (n=175, ECR croisé, PMID 12853233), efficacité comparable au propranolol et meilleure sur les tâches motrices. Des essais en HTA (PMID 24678807 ; 11675958), MRC+HVG (PMID 11325074) et sensibilité à l’insuline (PMID 7535191) montrent des critères intermédiaires favorables/neutres. Contrairement au carvédilol, il ne prévient pas la tolérance aux dérivés nitrés (PMID 9809926).",
  "human_evidence_en": "Zero human longevity or hard-mortality CVOTs exist. A meta-analysis of 17 RCTs in chronic heart failure (n=1,717, PMID 36588575) showed surrogate gains in effective rate (SMD 4.07), LVEF (SMD 1.59), cardiac index (SMD 0.32), SV (SMD 2.00), BNP (SMD -0.804), and LVEDV (SMD -0.25), but authors warned of low overall trial quality, high heterogeneity (I² up to 95.8%), and no pooled mortality endpoint. In essential tremor (n=175 crossover RCT, PMID 12853233), it matched propranolol and scored better on motor-task performance. Smaller RCTs/studies in HTN (PMID 24678807; 11675958), CKD+LVH (PMID 11325074), and clamp insulin sensitivity (PMID 7535191) show surrogate BP/renal neutrality. Unlike carvedilol, it failed to prevent nitrate tolerance (PMID 9809926).",
  "pk_liver_fr": "Données pharmacocinétiques issues de la littérature secondaire (pas de dossier FDA/EMA public) : absorption orale rapide (Tmax ~2 h), forte liaison aux protéines plasmatiques, demi-vie d’élimination d’environ 7 à 10 h justifiant classiquement deux prises quotidiennes dans les essais. Métabolisme hépatique avec élimination principalement biliaire/fécale et fraction urinaire secondaire. Alerte clinique majeure : une obstruction biliaire/cholestase peut prolonger nettement sa demi-vie et induire un choc cardiogénique bradycardisant réfractaire aux vasopresseurs classiques, résolutif après drainage/ERCP (PMID 39753273). En MRC légère à modérée et chez le sujet âgé, aucune dégradation rénale n’a été observée sur 24 semaines à 2 ans (PMID 10554561 ; 11325074).",
  "pk_liver_en": "Pharmacokinetics from secondary pharmacology literature (no public FDA/EMA NDA dossier): rapid oral absorption (Tmax ~2 h), high plasma protein binding, and elimination half-life roughly 7–10 h, supporting twice-daily regimens used in clinical trials. Hepatic biotransformation with predominant biliary/fecal elimination and a secondary renal/urinary pathway. Critical safety signal: biliary obstruction/cholestasis markedly prolongs elimination half-life and precipitated bradycardic cardiogenic shock responsive to isoproterenol and ERCP decompression (PMID 39753273). Renal biomarkers remained stable over 24 weeks to 2 years in elderly and moderate CKD cohorts (PMID 10554561; 11325074), yet hepatic/biliary disease demands major caution.",
  "pmids": [
    "36588575",
    "12853233",
    "24678807",
    "11325074",
    "11675958",
    "7535191",
    "9809926",
    "39753273"
  ],
  "refs": [
    {
      "label": "PubMed 36588575 — Huang et al. (2022) CHF meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36588575/"
    },
    {
      "label": "PubMed 12853233 — Lee et al. (2003) Essential tremor RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12853233/"
    },
    {
      "label": "PubMed 24678807 — Fang et al. (2014) HTN 1-year RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24678807/"
    },
    {
      "label": "PubMed 11325074 — Suzuki et al. (2001) CKD+LVH RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11325074/"
    },
    {
      "label": "PubMed 9809926 — Watanabe et al. (1998) Nitrate tolerance RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9809926/"
    },
    {
      "label": "PubMed 39753273 — Iizuka et al. (2025) Biliary obstruction PK",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39753273/"
    }
  ]
}
```