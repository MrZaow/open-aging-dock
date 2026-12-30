<!-- task_key=generics_evidence_audit:diacerein | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Diacerein — Translational Clinical Evidence Audit (Rx-Only)

**Scope:** Off-patent Rx generic (`rx: true`), doctor-discussion summary ONLY — no personal dosing or self-medication advice.

## Verdict: TIER_3 — Mixed Exploratory Evidence; Not Recommended for Longevity

Diacerein is an oral anthraquinone prodrug fully deacetylated pre-systemically to **rhein**, inhibiting IL-1β, NLRP3 inflammasome activation, and NF-κB/TNF-α signaling. Despite ties to *inflammaging*, **no** human RCTs test lifespan, mortality, MACE, frailty, sarcopenia, or cognition. The flagship 2026 knee OA RCT failed its primary endpoint, diarrhea is frequent, acute liver injury prompted EMA restrictions, and the EMA advises **against use at age ≥65 years**.

## 1. Landmark Human RCTs & Meta-Analyses

### Osteoarthritis (Licensed in Selected EU/Asian Countries)
- **Multicenter DB-RCT — *JAMA Intern Med* 2026 (PMID 41770553):** 262 adults with knee OA and MRI effusion-synovitis (mean age 54.9 y; 231 completed), 50 mg QD × 2 wk then 50 mg BID to 24 wk vs placebo. **Negative:** pain VAS −19.9 vs −18.6 mm (MD −1.3 mm; 95% CI −9.8 to 7.3; MCII 15 mm). GI AEs 41.7% vs 25.4% (diarrhea **38.6% vs 22.3%**); urine color change 9.8%.
- **Cochrane Review 2014 (PMID 24515444):** 10 OA RCTs (n=2,210). Low-certainty evidence for modest pain reduction (6 trials, n=1,283; 3–36 mo): MD −8.65 mm/100 mm (95% CI −15.62 to −1.68); high/unclear bias (incomplete data ~80%, unclear concealment 90%).
- **Contrast (*Medicine* 2025, PMID 41261710):** Single-blind, noncontrolled trial (n=256, 50 vs 100 mg/d, 8 wk, odd/even allocation) lacked placebo control and true randomization.

### Off-Label Metabolic, Hepatic & Inflammatory RCTs (Surrogates Only)
- **T2D 48-wk DB-RCT — *Diabetes Care* 2017 (PMID 28818994):** n=84, 100 mg/d vs placebo. HbA1c Δ −0.35% ITT (P=0.038; PP −0.41%, P=0.023), peaking at 24 wk (−0.61% ITT / −0.78% PP), then attenuating by 48 wk. Diarrhea **65%** (16% stopped).
- **T2D Meta-Analysis + TSA — *J Diabetes Res* 2020 (PMID 32104712):** 5 RCTs (n=278). Lower FBG (MD −0.52; 95% CI −0.89 to −0.14), weight, and CRP, with more GI events; needs verification. Earlier drug-naïve T2D RCT (PMID 21610123; n=40, 2 mo) raised insulin secretion and cut HbA1c (8.3%→7.0%).
- **T2D + NAFLD DB-RCT — *Diabetes Obes Metab* 2019 (PMID 30687994):** n=69, 100 mg/d, 24 mo. Liver stiffness fell −1.6 kPa vs placebo (95% CI −2.6 to −0.5; p=0.003); steatosis unchanged; 7/8 fibrosis-stage regressions in diacerein (p=0.020). Contrasts with post-marketing liver-injury signals; needs replication.
- **Obesity DB-RCT — *Diabetes Obes Metab* 2024 (PMID 39192530):** n=42, 14 wk + lifestyle. Weight −6.56% vs −0.59% placebo; lower visceral fat and visfatin; small/short.
- **T2D + CKD DB-RCT — *PLoS One* 2017 (PMID 29049415):** n=72, 90 d. No ACR or GFR benefit; modest glycemic stabilization and lower nighttime BP.

## 2. Observed Trial Regimens (NOT Personal Dosing Advice)

Published RCTs and EMA labeling typically initiated **50 mg once daily with a meal for 2–4 weeks**, escalating to **50 mg twice daily (100 mg/day)** for 8–48 weeks (24 mo in NAFLD). Food delays absorption but raises rhein AUC ~25% (PMID 9839088). Any prescribing rests strictly with a licensed physician.

## 3. PK, Safety, Contraindications & Lab Monitoring

- **PK (PMID 9839088):** Complete pre-systemic conversion to **rhein**; ~99% protein-bound (non-saturable); hepatic conjugation to glucuronide (60%) and sulfate (20%); ~20% unchanged renal excretion. Steady-state by dose 3; t½ ~7–8 h. Child-Pugh B–C cirrhosis minimally alters PK; renal impairment (CrCl <2.4 L/h ≈ 40 mL/min; SmPC severe <30 mL/min) causes accumulation.
- **Safety & EMA 2014 Restrictions (PMID 25652235, PMID 40095377):** Post-marketing cohorts highlight GI AEs and benign reddish urine (chromuria). Due to severe diarrhea (dehydration/hypokalemia) and acute liver injury, EMA restricts use: **not recommended ≥65 years**, **contraindicated in current or prior liver disease**, stop immediately if diarrhea occurs, avoid in rapidly progressive hip OA.
- **Monitoring (Physician-Directed):** Baseline/periodic **LFTs** (ALT, AST, ALP, bilirubin) plus liver warning signs (pruritus, jaundice, RUQ pain); **electrolytes (K+)** and **eGFR/creatinine** with GI losses or reduced renal reserve; **HbA1c/glucose** (hypoglycemia check if on insulin/secretagogues); **lipids/hs-CRP** only in research settings.

## 4. Off-Label Status

Licensed in selected EU and Asian countries solely for symptomatic knee/hip OA (restricted). All metabolic, NAFLD, obesity, and longevity/anti-aging uses are **off-label** and unsupported by hard outcomes.

```json
{
  "id": "diacerein",
  "tier": 3,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Diacéréine",
  "name_en": "Diacerein",
  "subtitle_fr": "Prodrogue anthraquinonique (rhéine), inhibiteur IL-1β/NLRP3 — usage Rx restreint",
  "subtitle_en": "Anthraquinone prodrug (rhein), IL-1β/NLRP3 inhibitor — restricted Rx generic",
  "verdict_fr": "Tier 3 — Preuves exploratoires mixtes ; déconseillé en longévité (diarrhée fréquente, restriction EMA ≥65 ans).",
  "verdict_en": "Tier 3 — Mixed exploratory evidence; not recommended for longevity (frequent diarrhea, EMA ≥65 restriction).",
  "profile_fr": "La diacéréine est une prodrogue anthraquinonique de synthèse convertie intégralement en rhéine, son métabolite actif. Elle module l'inflammation via l'inhibition de l'IL-1β, de l'inflammasome NLRP3 et des voies NF-κB/TNF-α, cibles biologiques liées à l'inflammaging. Hors AMM pour la longévité, elle est autorisée dans certains pays européens et asiatiques uniquement dans la prise en charge symptomatique de l'arthrose du genou ou de la hanche (hors hanche à progression rapide). Aucun essai humain n'a évalué la mortalité, la longévité, la fragilité ou les événements cardiovasculaires majeurs.",
  "profile_en": "Diacerein is a semi-synthetic anthraquinone prodrug completely converted to its active metabolite rhein. It dampens inflammatory signaling via IL-1β, NLRP3 inflammasome, and downstream NF-κB/TNF-α pathways relevant to inflammaging. Off-label for longevity, it is licensed only in selected EU and Asian countries for symptomatic knee or hip osteoarthritis (excluding rapidly progressive hip OA). No human trials have evaluated lifespan, all-cause mortality, major cardiovascular events, frailty, or cognitive aging outcomes.",
  "dose_form_fr": "Synthèse destinée au dialogue médical uniquement — aucun conseil de posologie personnelle ni d'automédication. Forme étudiée : gélules orales de diacéréine. Schémas observés dans les essais cliniques (et restrictions EMA d'initiation) : phase initiale de 50 mg une fois par jour au cours d'un repas pendant 2 à 4 semaines pour évaluer la tolérance digestive, puis passage éventuel à 50 mg deux fois par jour (100 mg/j) sur 8 à 48 semaines (jusqu'à 24 mois dans un essai NAFLD). La prise alimentaire augmente l'absorption systémique (ASC) d'environ 25 %. Toute prescription relève exclusivement d'un médecin habilité.",
  "dose_form_en": "Doctor-discussion summary only — no personal dosing or self-medication advice. Studied formulation: oral diacerein capsules. Observed clinical trial regimens (and EMA initiation guidance) typically used 50 mg once daily with a meal for 2 to 4 weeks to assess gastrointestinal tolerance, escalating to 50 mg twice daily (100 mg/day) for 8 to 48 weeks (up to 24 months in one NAFLD trial). Food delays absorption rate but increases systemic exposure (AUC) by ~25%. Any prescribing decision belongs solely to a licensed physician.",
  "safety_fr": "Effet indésirable majeur : diarrhée fréquente (38,6 % vs 22,3 % dans JAMA Intern Med 2026 ; 65 % avec 16 % d'arrêts dans Diabetes Care 2017) exposant à déshydratation et hypokaliémie. Risque rare d'atteinte hépatique aiguë et élévation des transaminases. Restrictions EMA 2014 : non recommandé dès 65 ans, contre-indiqué en cas d'atteinte hépatique actuelle ou antérieure, arrêt immédiat si diarrhée. Coloration rouge-orangée bénigne des urines (9,8 % dans l'essai 2026). Suivi médical : bilan hépatique (ALAT/ASAT/PAL/bilirubine), ionogramme (K+), créatinine/DFGe si pertes digestives, glycémie/HbA1c si diabète traité.",
  "safety_en": "Primary toxicity: frequent diarrhea (38.6% vs 22.3% in JAMA Intern Med 2026; 65% with 16% discontinuation in Diabetes Care 2017), risking dehydration and hypokalemia. Rare symptomatic acute liver injury and transaminase elevations. EMA 2014 restrictions: not recommended at age ≥65 years, contraindicated in current or prior liver disease, immediate discontinuation if diarrhea occurs. Benign reddish-orange urine discoloration is common (9.8% in the 2026 trial). Physician monitoring: LFTs (ALT/AST/ALP/bilirubin), electrolytes (K+), creatinine/eGFR if GI losses occur, and glucose/HbA1c in treated diabetes.",
  "human_evidence_fr": "Arthrose : l'essai multicentrique randomisé en double aveugle JAMA Intern Med 2026 (n=262, genou avec épanchement-synovite IRM, 24 sem.) est négatif sur la douleur (EVA −19,9 vs −18,6 mm ; Δ −1,3 mm, IC 95 % −9,8 à 7,3). La revue Cochrane 2014 (10 essais, n=2 210) ne trouve qu'un faible effet antalgique (Δ −8,65 mm) de faible certitude avec risque de biais élevé. Surrogates métaboliques hors AMM : méta-analyse DT2 2020 (5 essais, n=278) montrant une baisse modeste de la glycémie à jeun (Δ −0,52) et de la CRP ; essai DT2 48 sem. (n=84) avec effet HbA1c maximal à 24 sem. atténué à 48 sem. ; essai NAFLD 24 mois (n=69) réduisant la rigidité hépatique (−1,6 kPa, p=0,003). Aucun critère clinique dur de vieillissement.",
  "human_evidence_en": "Osteoarthritis: the landmark 2026 JAMA Intern Med DB-RCT (n=262, knee OA with MRI effusion-synovitis, 24 weeks) was negative for pain (VAS −19.9 vs −18.6 mm; Δ −1.3 mm, 95% CI −9.8 to 7.3). Cochrane 2014 (10 trials, n=2,210) found only a small pain reduction (MD −8.65 mm) with low-certainty evidence and high risk of bias. Off-label metabolic surrogates: 2020 T2D meta-analysis (5 RCTs, n=278) lowered FBG (MD −0.52) and CRP; 48-week T2D RCT (n=84) peaked in HbA1c at week 24 then attenuated by week 48; 24-month NAFLD RCT (n=69) cut liver stiffness (−1.6 kPa, p=0.003). No hard aging or mortality endpoints exist.",
  "pk_liver_fr": "Après prise orale, la diacéréine est intégralement désacétylée en rhéine avant d'atteindre la circulation systémique (diacéréine inchangée indétectable). La rhéine est liée à ~99 % aux protéines plasmatiques (liaison non saturable, faible risque d'interaction par déplacement). Métabolisme hépatique de phase II : glucuronoconjugaison (~60 %) et sulfoconjugaison (~20 %), avec élimination rénale prédominante (~20 % inchangée). État d'équilibre atteint dès la 3e prise, demi-vie d'élimination ~7–8 h. La cirrhose (Child-Pugh B–C) modifie peu la cinétique, mais l'hépatotoxicité clinique justifie la contre-indication hépatique. Accumulation en insuffisance rénale (ClCr <2,4 L/h soit 40 mL/min ; seuil SmPC sévère <30 mL/min).",
  "pk_liver_en": "After oral dosing, diacerein is completely deacetylated to active rhein before entering systemic circulation (unchanged diacerein is undetectable). Rhein is ~99% plasma-protein bound (non-saturable, minimal displacement-interaction risk). Hepatic phase II metabolism yields rhein glucuronide (~60%) and rhein sulfate (~20%), eliminated predominantly via the kidneys (~20% unchanged). Steady-state is reached by the third dose with an elimination half-life of ~7–8 h. Cirrhosis (Child-Pugh B–C) minimally alters kinetics, yet clinical hepatotoxicity underpins contraindication in liver disease. Rhein accumulates in renal impairment (CrCl <2.4 L/h ≈ 40 mL/min; SmPC severe cutoff <30 mL/min).",
  "pmids": [
    "41770553",
    "24515444",
    "40095377",
    "25652235",
    "28818994",
    "32104712",
    "30687994",
    "9839088"
  ],
  "refs": [
    {
      "label": "JAMA Intern Med 2026 — Knee OA RCT (PMID 41770553)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41770553/"
    },
    {
      "label": "Cochrane Review 2014 — Diacerein for OA (PMID 24515444)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24515444/"
    },
    {
      "label": "Drugs 2025 — Post-marketing Safety SLR (PMID 40095377)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40095377/"
    },
    {
      "label": "Drug Safety 2015 — EMA Benefit-Risk Assessment (PMID 25652235)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25652235/"
    },
    {
      "label": "Diabetes Care 2017 — 48-Week T2D RCT (PMID 28818994)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28818994/"
    },
    {
      "label": "Clin Pharmacokinet 1998 — Diacerein PK (PMID 9839088)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9839088/"
    }
  ]
}
```