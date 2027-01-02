<!-- task_key=generics_evidence_audit:nateglinide | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Nateglinide (`nateglinide`) — TIER_4

> **Clinical Scope:** Rx-only (`rx: true`) **doctor-discussion summary ONLY**. Zero personal dosing or self-medication advice. Unapproved for longevity, healthspan, or diabetes prevention.

## 1. Verdict — TIER_4 (Do Not Repurpose for Longevity)

Nateglinide is an off-patent, short-acting D-phenylalanine meglitinide insulin secretagogue approved solely as an adjunct to diet and exercise for glycemic control in adults with type 2 diabetes (T2DM). Evidence for longevity or primary prevention is decisively unfavorable:

- **No longevity trials:** Zero human RCTs or meta-analyses test lifespan, healthspan, or geroprotection.
- **Negative landmark RCT:** NAVIGATOR (n=9,306, PMID 20228402) failed all three coprimary diabetes and CV endpoints over 5 yr while raising hypoglycemia.
- **Conversion risk:** A 2019 meta-analysis (43 RCTs, n=192,156, PMID 31365088) flagged nateglinide alongside statins as increasing biochemical conversion to T2DM.
- **Unfavorable axis:** Closing β-cell ATP-sensitive K⁺ channels triggers prandial insulin release, risking hypoglycemia and modest weight gain rather than insulin sensitization.

## 2. Landmark Human RCTs & Meta-Analyses

| Study (PMID) | Design & Population | Observed Trial Regimen | Key Outcomes |
| :--- | :--- | :--- | :--- |
| **NAVIGATOR** (`20228402`, NCT00097786, *NEJM* 2010) | 2×2 double-blind RCT; n=9,306, IGT + CVD/risk; median 5.0 yr diabetes / 6.5 yr vital status | Up to 60 mg TID pre-meal vs placebo (+ valsartan & lifestyle) | Diabetes: 36% vs 34%, **HR 1.07** (95% CI 1.00–1.15; P=0.05). Core CV: 7.9% vs 8.3%, **HR 0.94** (0.82–1.09; P=0.43). Extended CV: 14.2% vs 15.2%, **HR 0.93** (0.83–1.03; P=0.16). Hypoglycemia: **911 (19.6%) vs 527 (11.3%)**, P<0.001. |
| **Meta-analysis** (`31365088`, *JCEM* 2019) | 43 RCTs, n=192,156 (mean age 60 yr, BMI 30.4 kg/m²) | Drug-class comparison | Acarbose, metformin, ACEi/ARBs, pioglitazone, orlistat, phentermine/topiramate lowered T2DM conversion; **nateglinide & statins increased risk**. |
| **Cochrane** (`17443551`, 2007) | 15 RCTs, n=3,781 T2DM (≥10 wk) | Meglitinides vs placebo, metformin, head-to-head | Nateglinide HbA1c **−0.2% to −0.6%** (weaker than repaglinide, n=342). More weight gain vs metformin (up to 3 kg/3 mo). **No mortality/morbidity data.** |
| **Horton et al.** (`11092289`, *Diabetes Care* 2000) | 24-wk RCT, diet-treated T2DM (HbA1c 6.8–11.0%) | 120 mg pre-meal (n=179), metformin 500 mg TID (n=178), combo (n=172), placebo (n=172) | HbA1c −0.5% (nateglinide), −0.8% (metformin), −1.4% (combo), +0.5% (placebo), P≤0.0001; mealtime AUC₀₋₁₃₀ min −2.1 vs −1.1 mmol·h/L. |
| **Elderly T2DM** (`17941876`, *Diabetes Obes Metab* 2008) | 12-wk (n=66) & 104-wk (n=69) RCTs, ≥65 yr | 120 mg pre-meal alone or + metformin vs glyburide + metformin | HbA1c −0.7% (placebo-diff −0.5%, P=0.004); combo −1.2% vs glyburide, fewer mild hypoglycemias (1 vs 8; 1 severe on glyburide). |

## 3. PK, Pharmacogenomics & Organ Impairment

- **PK (`14748619`):** Rapidly absorbed (0–30 min pre-meal), **73% bioavailability**, linear (60–240 mg), hepatic metabolism, mainly renal excretion; shorter insulin pulse than repaglinide or glyburide.
- **CYP2C9 (`15005635`):** ~70% intrinsic clearance via **CYP2C9** (~30% CYP3A4, minor CYP2D6). In 26 genotyped healthy volunteers (180 mg), median clearance fell from **7.9** (`*1/*1`) to **4.1 L/h** (`*3/*3`, P<0.01), modestly raising hypoglycemia risk above 120 mg in PK/PD modeling.
- **Renal (`12940610`):** Single 90 mg dose in 8 T2DM patients (CrCl 1.8–16.5 mL/min/1.73 m²) matched healthy PK (t½ 1.89 h, Cl/F 10.19 L/h), but repeated 90 mg/day dosing in 8 hemodialysis patients (1–3 mo) accumulated **M1** (modestly hypoglycemic metabolite), cleared by dialysis.
- **Hepatic & regulatory:** FDA Starlix label (NDA 021204): mild hepatic impairment raises Cmax **+37%**, AUC **+30%**; **no moderate-to-severe data** (caution). EMA EPAR **contraindicates severe hepatic impairment** (EU authorization withdrawn Apr 2022 commercially).

## 4. Contraindications, Off-Label & Lab Monitoring

- **Contraindications:** Type 1 diabetes, DKA, hypersensitivity (and severe hepatic impairment per EMA SmPC).
- **Risks & off-label:** Unapproved for IGT/longevity; risks hypoglycemia (skipped meals, exercise, alcohol, `CYP2C9*3`), modest weight gain, and ESRD M1 accumulation.
- **Typical T2DM physician monitoring:** **HbA1c**, fasting/postprandial glucose, **eGFR/creatinine**, **ALT/AST/bilirubin**, **lipids**, **weight**, and **K⁺** (with RAAS blockers).

```json
{
  "id": "nateglinide",
  "tier": 4,
  "category": "cardio",
  "rx": true,
  "name_fr": "Natéglinide",
  "name_en": "Nateglinide",
  "subtitle_fr": "Sécrétagogue prandial d'insuline — essai NAVIGATOR négatif",
  "subtitle_en": "Short-acting prandial insulin secretagogue — negative NAVIGATOR trial",
  "verdict_fr": "Non recommandé en longévité : zéro gain CV/diabète et risque d'hypoglycémie.",
  "verdict_en": "Not supported for longevity: neutral CV/diabetes outcomes and hypoglycemia risk.",
  "profile_fr": "Dérivé de la D-phénylalanine (classe des glinides), le natéglinide ferme les canaux K⁺ ATP-dépendants des cellules β pancréatiques pour déclencher une sécrétion précoce d'insuline lors des repas. Autorisé uniquement sur ordonnance chez l'adulte atteint de diabète de type 2 (DT2) en complément de l'alimentation et de l'exercice, il n'est ni sensibilisateur à l'insuline ni mimétique de restriction calorique. Aucun essai clinique de longévité, de sénothérapie ou de survie sans maladie n'existe chez l'humain. Résumé strictement informatif pour discussion médicale.",
  "profile_en": "A D-phenylalanine derivative in the meglitinide class, nateglinide closes pancreatic β-cell ATP-sensitive K⁺ channels to trigger rapid early-phase insulin release with meals. Approved strictly by prescription as an adjunct to diet and exercise in adults with type 2 diabetes mellitus (T2DM), it acts as an insulin secretagogue rather than an insulin sensitizer or caloric-restriction mimetic. No human clinical trials evaluate longevity, healthspan, or senotherapeutic outcomes. Informational doctor-discussion summary only.",
  "dose_form_fr": "Comprimés oraux de 60 mg et 120 mg (référence FDA Starlix, génériques disponibles). Aucun schéma personnel n'est proposé ici (discussion médicale obligatoire). Régimes observés dans les essais : jusqu'à 60 mg trois fois par jour avant les repas pendant 5 ans dans NAVIGATOR (intolérance au glucose, PMID 20228402) ; 120 mg avant les repas en monothérapie ou associé à la metformine dans le DT2 (PMID 11092289, 17941876). L'étiquette FDA prévoit l'omission de la prise en cas de repas sauté. Hors AMM pour prévention du diabète ou longévité.",
  "dose_form_en": "Oral tablets at 60 mg and 120 mg (FDA Starlix reference; generics available). No personal dosing advice is given here (clinician discussion required). Observed trial regimens include up to 60 mg three times daily before meals for 5 years in NAVIGATOR (impaired glucose tolerance, PMID 20228402), and 120 mg before meals alone or with metformin in T2DM RCTs (PMID 11092289, 17941876). FDA labeling instructs skipping the dose when a meal is missed. Strictly off-label for diabetes prevention or longevity.",
  "safety_fr": "Contre-indications (FDA) : diabète de type 1, acidocétose diabétique, hypersensibilité (+ insuffisance hépatique sévère dans le RCP EMA ; AMM UE retirée en avril 2022 pour motifs commerciaux). Risques principaux : hypoglycémies (19,6 % vs 11,3 % sous placebo dans NAVIGATOR, P < 0,001), prise de poids modeste (vs metformine, PMID 17443551) et accumulation du métabolite M1 en insuffisance rénale terminale. Surveillance biologique clinique typique : HbA1c, glycémies à jeun/postprandiales, eGFR/créatinine, bilan hépatique (ALT/AST), lipides, poids et potassium si co-prescription bloquant du SRAA.",
  "safety_en": "Contraindications (FDA): type 1 diabetes, diabetic ketoacidosis, hypersensitivity (plus severe hepatic impairment in EMA SmPC; EU marketing authorization withdrawn April 2022 for commercial reasons). Principal hazards: hypoglycemia (19.6% vs 11.3% placebo in NAVIGATOR, P < 0.001), modest weight gain relative to metformin (PMID 17443551), and active M1 metabolite accumulation in ESRD. Typical clinical monitoring includes HbA1c, fasting/postprandial glucose, eGFR/creatinine, liver enzymes (ALT/AST), lipids, body weight, and serum potassium if co-prescribed with RAAS blockers.",
  "human_evidence_fr": "Dans l'essai pivot NAVIGATOR (n = 9 306, IGT + risque CV, suivi 5,0/6,5 ans, PMID 20228402), le natéglinide n'a réduit aucun des trois critères coprimaires : diabète incident 36 % vs 34 % (HR 1,07 ; IC 95 % 1,00–1,15 ; P = 0,05), composite CV central 7,9 % vs 8,3 % (HR 0,94 ; 0,82–1,09 ; P = 0,43) ni étendu 14,2 % vs 15,2 % (HR 0,93 ; 0,83–1,03 ; P = 0,16). Méta-analyse 2019 (43 ECR, n = 192 156, PMID 31365088) : risque accru de conversion biochimique vers le DT2. Revue Cochrane 2007 (PMID 17443551) : baisse modeste d'HbA1c (−0,2 % à −0,6 %), zéro donnée mortalité. Chez le sujet ≥65 ans DT2 (PMID 17941876), efficacité glycémique modérée et moins d'hypoglycémies que le glibenclamide.",
  "human_evidence_en": "In the landmark NAVIGATOR RCT (n = 9,306, IGT plus CV disease/risk, 5.0/6.5 yr follow-up, PMID 20228402), nateglinide failed all three coprimary outcomes: incident diabetes 36% vs 34% (HR 1.07; 95% CI 1.00–1.15; P = 0.05), core CV composite 7.9% vs 8.3% (HR 0.94; 0.82–1.09; P = 0.43), and extended CV composite 14.2% vs 15.2% (HR 0.93; 0.83–1.03; P = 0.16). A 2019 meta-analysis (43 RCTs, n = 192,156, PMID 31365088) linked nateglinide to higher biochemical conversion to T2DM. Cochrane 2007 (PMID 17443551) showed modest HbA1c drops (−0.2% to −0.6%) with no mortality data; elderly T2DM trials (PMID 17941876) showed glycemic control with less hypoglycemia than glyburide.",
  "pk_liver_fr": "Absorption rapide (administration 0–30 min avant repas), biodisponibilité de 73 %, cinétique linéaire (60–240 mg) et élimination principalement rénale après métabolisme hépatique (PMID 14748619) : ~70 % via CYP2C9 et ~30 % via CYP3A4. Chez les porteurs CYP2C9*3/*3 (PMID 15005635), la clairance médiane chute de 7,9 à 4,1 L/h (P < 0,01), majorant légèrement le risque d'hypoglycémie au-delà de 120 mg. Insuffisance hépatique légère : Cmax +37 %, AUC +30 % (label FDA) ; aucune donnée modérée/sévère. En insuffisance rénale (t½ 1,89 h en dose unique), des doses répétées sous hémodialyse accumulent le métabolite M1 actif, épuré par dialyse (PMID 12940610).",
  "pk_liver_en": "Rapid absorption (0–30 min pre-meal), 73% oral bioavailability, linear PK across 60–240 mg, and primarily renal excretion after extensive hepatic metabolism (PMID 14748619): ~70% via CYP2C9 and ~30% via CYP3A4. In CYP2C9*3/*3 carriers (PMID 15005635), median oral clearance fell from 7.9 to 4.1 L/h (P < 0.01), modestly increasing hypoglycemia risk above 120 mg. Mild hepatic impairment raises Cmax by 37% and AUC by 30% (FDA label); moderate-to-severe hepatic data are absent. Single-dose t½ was 1.89 h in renal failure, but repeated dosing in hemodialysis accumulates the mildly active M1 metabolite, which dialysis clears (PMID 12940610).",
  "pmids": [
    "20228402",
    "31365088",
    "17443551",
    "11092289",
    "17941876",
    "14748619",
    "12940610",
    "15005635"
  ],
  "refs": [
    {
      "label": "NAVIGATOR Trial — N Engl J Med (2010, PMID 20228402)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20228402/"
    },
    {
      "label": "ClinicalTrials.gov — NAVIGATOR (NCT00097786)",
      "url": "https://clinicaltrials.gov/study/NCT00097786"
    },
    {
      "label": "T2DM Conversion Meta-Analysis — JCEM (2019, PMID 31365088)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31365088/"
    },
    {
      "label": "Cochrane Review — Meglitinides (2007, PMID 17443551)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17443551/"
    },
    {
      "label": "FDA Prescribing Information — Starlix (NDA 021204)",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2008/021204s011lbl.pdf"
    },
    {
      "label": "EMA EPAR — Starlix (withdrawn Apr 2022)",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/starlix"
    }
  ]
}
```