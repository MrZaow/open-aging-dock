<!-- task_key=generics_evidence_audit:temocapril | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Temocapril — Translational Clinical Evidence Audit

**Verdict:** TIER_3 (Exploratory / Regional Rx-Only — Surrogate Endpoints Only)
**Regulatory:** Off-patent generic approved in **Japan** (PMDA; ex-*Acecol*) and **South Korea** for hypertension. **Not approved by the US FDA or EU EMA.** Doctor-discussion summary only — never personal dosing or self-medication advice.

## 1. Geroprotective Rationale & Evidence Gap
Temocapril (CS-622) is a long-acting prodrug ACE inhibitor converted to *temocaprilat*. Chronic RAS activity promotes vascular oxidative stress, arterial stiffening, endothelial dysfunction, and cardiorenal fibrosis. However, **temocapril has zero standalone human all-cause mortality, MACE, or healthspan RCTs**, and no gold-standard mammalian lifespan data. Longevity relevance relies on ACEi class extrapolation plus small surrogate trials.

## 2. Verified Human Clinical Trials
- **Arterial Stiffness (PMID 16675905):** Pilot RCT, 24 normotensive elderly (86 ± 9 yrs; 7M/17F), 1 mg/day (n=12) vs control (n=12) × 6 mo. Carotid stiffness β fell (7.0 → 4.9, p<0.05) and MDA-LDL fell (73.2 → 61.3 U/L, p<0.05) without BP change (ρ=0.600). Tiny open-label pilot.
- **T2DM + HTN — ATTEST (PMID 18971523):** Open-label RCT (52 wks; azelnidipine 8 mg [n=112] or temocapril 2 mg [n=111], titrated/combined). 53.8% (113/210) reached BP <130/80 mmHg; urine ACR (p=0.0006), hs-CRP (p=0.0073), and urine 8-isoprostane (p=0.0215) declined; no safety-limiting events.
- **Diabetic Nephropathy (PMID 17541211):** 5-arm RCT (96 wks; ACR 100–300 mg/g Cr). Temocapril 2 mg/day (n=34) lowered ACR vs nifedipine-CR (n=18), though less than candesartan 4 mg/day (n=40) or dual ACEi+ARB arms (n=37, n=35).
- **Coronary Flow Reserve (PMID 16569537):** 4-wk RCT in 24 T2DM patients. Temocapril 2 mg/day (n=12) raised CFVR (2.74 → 3.31, p<0.0001) vs candesartan 8 mg/day (n=12; 2.65 → 2.71, NS) at equal BP drop.
- **Elderly Endothelium (PMID 17249520):** 6-mo RCT (n=70, 83 ± 8 yrs; 24 with arteriosclerosis obliterans). Improved reactive hyperemia and attenuated ADL decline vs amlodipine at similar BP drop.
- **1-Yr HTN Equivalence (PMID 9296310):** Phase III RCT (n=472 ITT; 3:1), 10–40 mg/day vs atenolol 25–100 mg/day. DBP fell 15.9 vs 16.6 mmHg (equivalent; 89.9% vs 94.0% responders; 70.9% on 10–20 mg/day).
- **Other Trials:** Reduced UAE vs diuretic at 12 mo in non-diabetic HTN (n=76, PMID 11131271); metabolic neutrality and lower microalbuminuria at 20 mg/day × 6 wks in T2DM (n=30, PMID 10218721).

## 3. Observed Trial Regimens (No Dosing Advice)
Japanese trials typically use **1–4 mg once daily** (PMID 16675905, 18971523, 17541211, 16569537, 11131271); older European trials used **10–40 mg once daily** (PMID 9296310, 10218721). Clinicians must rely strictly on national approved labels. Healthy-aging use is off-label.

## 4. Dual Biliary-Renal Pharmacokinetics
In 6 healthy volunteers (0.5–2.0 mg oral), 48-h active diacid excretion was **36–44% fecal/biliary and 17–24% urinary** (PMID 8427943). At CLCR <30 mL/min, temocaprilat AUC rose only **~2-fold** (Cmax unchanged) vs **13-fold** (Cmax 6-fold) for enalaprilat (PMID 8504625). Impaired liver function mildly delayed bioactivation with preserved AUC and ACE inhibition (PMID 8513851). Repeated dosing in elderly hypertensives (2 mg/day × 8 d) raised AUC without extra hypotension after day 1 (PMID 11294366).

## 5. Safety, Contraindications & Monitoring
- **Contraindications (ACEi/PMDA):** Pregnancy (fetal renal toxicity, oligohydramnios), prior ACEi angioedema, selected apheresis/dialysis membranes (anaphylactoid shock).
- **Warnings:** Hyperkalemia, acute eGFR drop (bilateral renal artery stenosis, dehydration, NSAIDs), dry cough, hypotension. Dual ACEi+ARB elevated K+ and lowered hematocrit in overt T2DM nephropathy (PMID 12484508).
- **Lab Monitoring:** Seated/orthostatic BP, creatinine/eGFR, K+, UACR, HbA1c/lipids in T2DM, CBC in CKD, liver panel as indicated.

## 6. Conclusion
Notable dual biliary-renal PK and encouraging surrogate vascular/renal data, but **no mortality/lifespan RCTs and no FDA/EMA approval** → **TIER_3** (exploratory regional Rx).

```json
{
  "id": "temocapril",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Témocapril",
  "name_en": "Temocapril",
  "subtitle_fr": "IEC prodrogue à double élimination bilio-rénale (Japon/Corée uniquement)",
  "subtitle_en": "Dual biliary-renal excreted ACE inhibitor prodrug (Japan/Korea only)",
  "verdict_fr": "TIER 3 — Exploratoire (Rx régional, biomarqueurs uniquement)",
  "verdict_en": "TIER 3 — Exploratory (regional Rx, surrogate biomarkers only)",
  "profile_fr": "Inhibiteur de l'enzyme de conversion (IEC) de 3e génération (prodrogue CS-622, générique hors brevet), approuvé au Japon (PMDA, ex-Acecol) et en Corée du Sud dans l'hypertension, mais non approuvé par la FDA ni l'EMA. Sa particularité réside dans une double clairance biliaire et rénale. En longévité, l'intérêt repose sur l'extrapolation de la classe IEC (stress oxydatif vasculaire, fibrose cardiorénale) et quelques petits essais cliniques sur biomarqueurs de substitution, sans essai de mortalité dédié.",
  "profile_en": "Off-patent third-generation ACE inhibitor prodrug (CS-622; original brand Acecol) approved in Japan (PMDA) and South Korea for hypertension, but not approved by the US FDA or EU EMA. Its distinguishing feature is dual biliary and renal clearance. Longevity interest rests on ACEi class extrapolation (vascular oxidative stress, cardiorenal remodeling) and small surrogate-biomarker trials rather than dedicated mortality or lifespan RCTs.",
  "dose_form_fr": "Résumé strictement destiné à une discussion médicale (aucun conseil de posologie ni d'automédication). Au Japon, les comprimés génériques de chlorhydrate de témocapril sont approuvés en contexte Rx et les essais observent typiquement 1 à 4 mg/j per os (PMID 16675905, 18971523, 17541211, 16569537). À l'inverse, un essai européen de phase III plus ancien a évalué 10 à 40 mg/j (PMID 9296310). Toute prescription relève exclusivement des RCP nationaux officiels et de l'avis d'un médecin. Usage longévité = hors AMM.",
  "dose_form_en": "Doctor-discussion summary only — NOT personal dosing or self-medication advice. In Japan, off-patent oral temocapril HCl tablets are approved for hypertension and trials typically studied 1–4 mg/day (PMID 16675905, 18971523, 17541211, 16569537). By contrast, an older European phase III RCT evaluated 10–40 mg/day (PMID 9296310). This regional regimen divergence underscores that only approved local labeling and physician judgment apply. Longevity/healthy-aging use is strictly off-label.",
  "safety_fr": "Contre-indications majeures (classe IEC / PMDA) : grossesse ou suspicion (toxicité fœtale rénale, oligohydramnios), antécédent d'angiœdème sous IEC, et certaines membranes d'aphérèse/hémodialyse (risque anaphylactoïde). Risques : hyperkaliémie, baisse aiguë du DFGe (sténose bilatérale des artères rénales, déshydratation, AINS), toux sèche, hypotension. L'association IEC+ARA2 accroît le risque d'hyperkaliémie et de baisse d'hématocrite. Suivi médical : PA/orthostatisme, créatinine/DFGe, K+, UACR, HbA1c/lipides si diabète, NFS et bilan hépatique si risque.",
  "safety_en": "Major contraindications (ACEi class / PMDA): pregnancy or suspected pregnancy (fetal renal toxicity, oligohydramnios), prior ACEi-related angioedema, and specific apheresis/dialysis membranes (anaphylactoid shock risk). Key risks: hyperkalemia, acute eGFR drop (bilateral renal artery stenosis, volume depletion, NSAIDs), dry cough, hypotension; dual ACEi+ARB blockade raises serum K+ and lowers hematocrit. Physician lab monitoring: BP/orthostasis, creatinine/eGFR, K+, UACR, HbA1c/lipids in diabetes, CBC, and liver panel when indicated.",
  "human_evidence_fr": "Aucun essai randomisé de mortalité globale, d'événements CV majeurs (MACE) ou de longévité spécifique au témocapril. Les données humaines reposent sur des critères intermédiaires : rigidité carotidienne et MDA-LDL réduits chez 24 sujets âgés normotendus (86 ans, 1 mg/j, 6 mois, p<0,05 ; PMID 16675905) ; étude ATTEST (n=223, 52 sem.) baissant UACR, hs-CRP et 8-isoprostane sous azelnidipine + témocapril (PMID 18971523) ; réduction d'ACR dans la néphropathie diabétique (PMID 17541211) ; amélioration de la réserve coronaire (PMID 16569537) et de l'hyperhémie réactive (n=70, 83 ans ; PMID 17249520) ; équivalence TA vs aténolol à 1 an (n=472 ; PMID 9296310).",
  "human_evidence_en": "Zero standalone all-cause mortality, MACE, or lifespan RCTs exist for temocapril. Human evidence is surrogate-only: reduced carotid stiffness β and MDA-LDL without BP drop in 24 normotensive elderly residents (86 ± 9 yrs, 1 mg/day, 6 mo, p<0.05; PMID 16675905); ATTEST open-label RCT (n=223, 52 wks) lowering UACR, hs-CRP, and urine 8-isoprostane with azelnidipine + temocapril (PMID 18971523); lower ACR in diabetic nephropathy (PMID 17541211); improved coronary flow velocity reserve (PMID 16569537) and limb reactive hyperemia (n=70, 83 yrs; PMID 17249520); 1-yr DBP equivalence vs atenolol (n=472; PMID 9296310).",
  "pk_liver_fr": "Prodrogue hydrolysée par les estérases hépatiques/intestinales en diacide actif (témocaprilate). Double élimination caractéristique : chez 6 volontaires sains (0,5–2 mg), 36–44 % sont excrétés dans les fèces (voie biliaire) et 17–24 % dans les urines en 48 h (PMID 8427943). Contrairement à l'énalaprilate (ASC ×13 si ClCr <30 mL/min), l'ASC du témocaprilate n'augmente que d'un facteur ~2 en insuffisance rénale sévère, sans hausse de Cmax (PMID 8504625). La fonction hépatique altérée retarde légèrement la bioactivation mais préserve l'exposition active ; prudence clinique requise néanmoins.",
  "pk_liver_en": "Prodrug hydrolyzed by hepatic/intestinal esterases to its active diacid, temocaprilat. Distinctive dual clearance: in 6 healthy volunteers (0.5–2.0 mg), 36–44% was recovered in feces (biliary) and 17–24% in urine within 48 h (PMID 8427943). In severe renal impairment (CLCR <30 mL/min), temocaprilat AUC rose only ~2-fold with unchanged Cmax, versus a 13-fold AUC jump for enalaprilat (PMID 8504625). Impaired liver function may modestly delay bioactivation while broadly preserving active exposure, still warranting cautious monitoring.",
  "pmids": [
    "16675905",
    "18971523",
    "17541211",
    "16569537",
    "17249520",
    "9296310",
    "8504625",
    "8427943"
  ],
  "refs": [
    {
      "label": "Normotensive elderly arterial stiffness RCT (Cardiology 2006, PMID 16675905)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16675905/"
    },
    {
      "label": "ATTEST T2DM+HTN multicenter RCT (Hypertens Res 2008, PMID 18971523)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18971523/"
    },
    {
      "label": "Diabetic nephropathy 96-wk RCT (Hypertens Res 2007, PMID 17541211)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17541211/"
    },
    {
      "label": "Coronary flow velocity reserve in T2DM RCT (Am Heart J 2006, PMID 16569537)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16569537/"
    },
    {
      "label": "1-yr phase III HTN RCT vs atenolol (Blood Press 1997, PMID 9296310)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9296310/"
    },
    {
      "label": "Renal insufficiency PK vs enalapril (Clin Pharmacokinet 1993, PMID 8504625)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8504625/"
    }
  ]
}
```