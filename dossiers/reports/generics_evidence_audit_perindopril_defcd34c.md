<!-- task_key=generics_evidence_audit:perindopril | type=generics_evidence_audit | verdict=TIER_1 | by=@MrZaow (gemini-pro) -->

# Perindopril — Off-Patent Rx Longevity Evidence Audit

> **Safety Notice:** Physician-discussion summary **only** — no personal dosing, prescribing, or self-medication advice. Longevity, anti-aging, and sarcopenia uses are **strictly off-label**.

## 1. Verdict: **TIER_1** (`tier: 1`, `category: cardio`, `rx: true`)

Perindopril-based regimens carry one of the strongest **replicated hard-endpoint mortality/morbidity records** among off-patent cardiovascular generics: five landmark RCTs (n=52,565), an IPD meta-analysis (n=29,463), and a hypertension class meta-analysis (n=158,998).

**Red-Team Caveats:** All-cause mortality gains in ADVANCE, HYVET, ASCOT-BPLA, and Brugts 2009 relied primarily on **combination regimens** (indapamide or amlodipine), not monotherapy. Zero RCTs test lifespan extension in healthy normotensive adults, and sarcopenia/exercise RCTs are **negative**.

## 2. Landmark RCTs & Meta-Analyses (Hard Endpoints)

| Study (Year, PMID) | Population & Follow-up | Regimen Studied | Key Outcomes |
| :--- | :--- | :--- | :--- |
| **EUROPA** (2003, `13678872`) | 12,218 stable CAD, no HF; 4.2 yrs | Perindopril 8 mg/d vs placebo | CV death/MI/cardiac arrest: **−20% RRR** (8% vs 10%, 95% CI 9–29%, p=0.0003; NNT≈50/4 yrs) |
| **PROGRESS** (2001, `11589932`) | 6,105 prior stroke/TIA; 4 yrs | Perindopril 4 mg/d ± indapamide | Stroke **−28%** (p<0.0001); major vascular events **−26%**. Combo: **−43% stroke**; monotherapy: null |
| **ADVANCE** (2007, `17765963`) | 11,140 T2DM; 4.3 yrs | Fixed perindopril + indapamide | Macro/microvascular **HR 0.91** (0.83–1.00, p=0.04); CV death **HR 0.82** (p=0.03); **all-cause death HR 0.86** (p=0.03; NNT 79/5 yrs) |
| **HYVET** (2008, `18378519`) | 3,845 age ≥80 (mean 83.6), SBP ≥160; 1.8 yrs | Indapamide SR 1.5 mg + perindopril 2–4 mg | **All-cause death −21%** (p=0.02); fatal stroke **−39%** (p=0.05); total stroke −30% (p=0.06); HF **−64%** (p<0.001); fewer SAEs (358 vs 448) |
| **ASCOT-BPLA** (2005, `16154016`) | 19,257 HTN + ≥3 risk factors; 5.5 yrs | Amlodipine 5–10 mg + perindopril 4–8 mg vs atenolol+thiazide | Primary CHD NS (HR 0.90, p=0.105); stroke **HR 0.77** (p=0.0003); CV events **HR 0.84**; **all-cause death HR 0.89** (p=0.025); new T2DM **HR 0.70** |
| **Brugts IPD** (2009, `19346520`) | 29,463 (ADVANCE+EUROPA+PROGRESS); ~4 yrs | Perindopril-based vs placebo | **All-cause death HR 0.89** (0.82–0.96, p=0.006); CV death **HR 0.85**; MI **HR 0.80**; stroke **HR 0.82**; HF **HR 0.84** |
| **van Vark** (2012, `22511654`) | 158,998 (20 HTN RCTs) | RAASi (ACEi vs ARB) | **ACEi all-cause death HR 0.90** (0.84–0.97, p=0.004) vs ARB HR 0.99 (p=0.683); *p*-het=0.036 |

## 3. Cognition, HFpEF & Sarcopenia

- **Cognition (PROGRESS, `12742805`, 3.9 yrs):** Cognitive decline (≥3-pt MMSE drop) fell **19%** (p=0.01); overall dementia was NS (−12%, p=0.2), while dementia with recurrent stroke fell **34%** (p=0.03)—reflecting stroke prevention, not direct neuroprotection.
- **HFpEF (PEP-CHF, `16963472`, n=850, ≥70 yrs):** Neutral overall (HR 0.919, p=0.545; 35% power, high open-label crossover); 1-yr HF hospitalization improved (HR 0.628, p=0.033).
- **Sarcopenia / Frailty:** Pilot **Sumukadas 2007** (`17923654`, n=130, 95 completers) showed +31.4 m 6MWD (p=0.003), but **Sumukadas 2014** (`24201696`, n=170, exercise+4 mg/d: −8.6 m, p=0.43) and **LACE 2022** (`35174663`, n=145, age ≥70, 12 mos: SPPB −0.1 pts, p=0.89; muscle mass −0.4 kg, p=0.27; adherence 76% vs 96%; AEs 218 vs 165) were **negative**.

## 4. PK, Interactions & Monitoring

- **PK:** Oral prodrug (65–75% bioavailability, lowered by food); hepatic esterase cleavage (**non-CYP450**) to active **perindoprilat** (20–27% of dose, Tmax 3–4 h; effective t1/2 3–10 h; terminal t1/2 30–120 h via tight ACE binding). Salt equivalence: **erbumine 2/4/8 mg ≈ arginine 2.5/5/10 mg**.
- **Renal Clearance:** Perindoprilat clearance is almost exclusively renal; AUC/Cmax roughly double in age >70 or HF; adjust in CKD and avoid/restrict if CrCl <30 mL/min.
- **Contraindications & DDIs:** Pregnancy (FDA boxed warning), prior ACEi/hereditary/idiopathic angioedema, **sacubitril/valsartan** (36-h washout), aliskiren in diabetes. Avoid NSAIDs/COX-2 (AKI), monitor lithium, watch K+-sparing diuretics/supplements.
- **Monitoring:** Baseline/post-titration **eGFR, creatinine, K+, blood pressure**, pregnancy status (plus HbA1c/lipids per risk profile). Dry cough (~4–11% withdrawal) merits physician review (often ARB switch). Recent 2026 reviews (`43043764`, `43090843`) keep ACEi foundational in older and resistant hypertension.

```json
{
  "id": "perindopril",
  "tier": 1,
  "category": "cardio",
  "rx": true,
  "name_fr": "Périndopril",
  "name_en": "Perindopril",
  "subtitle_fr": "IEC générique de référence : baisse démontrée de la mortalité cardiovasculaire et totale chez les profils à risque (hors AMM longévité)",
  "subtitle_en": "Off-patent ACE inhibitor: replicated mortality and MACE reductions in high-risk vascular cohorts (off-label for aging)",
  "verdict_fr": "Palier 1 (preuves solides sur critères durs, médicament sur ordonnance uniquement) pour les populations cibles à risque cardiovasculaire, diabétiques ou hypertendues très âgées (≥ 80 ans). Cinq grands essais randomisés (EUROPA, PROGRESS, ADVANCE, HYVET, ASCOT-BPLA) et une méta-analyse sur données individuelles (n = 29 463) montrent une baisse reproductible des événements majeurs et de la mortalité totale (HR 0,89). Nuance majeure : la mortalité totale provient surtout d'associations (indapamide ou amlodipine), et l'usage en prévention du vieillissement chez l'adulte sain normotendu reste hors AMM sans preuve. Pour la sarcopénie (essai LACE), le résultat est négatif.",
  "verdict_en": "Tier 1 (replicated hard-endpoint RCT and meta-analysis evidence, Rx-only) in target populations with stable CAD, prior stroke/TIA, T2DM, or hypertension (including age ≥80). Five landmark RCTs (EUROPA, PROGRESS, ADVANCE, HYVET, ASCOT-BPLA) and an IPD meta-analysis (n=29,463) demonstrate consistent reductions in MACE and all-cause mortality (HR 0.89). Key caveat: most all-cause mortality gains arose from perindopril-based combinations (indapamide or amlodipine), not standalone monotherapy in healthy normotensive adults. Anti-aging use is strictly off-label with no healthy-adult mortality trial, and sarcopenia efficacy is refuted (LACE 2022).",
  "profile_fr": "Inhibiteur de l'enzyme de conversion (IEC) lipophile hors brevet, promédicament transformé en périndoprilate actif. Il bloque l'axe rénine-angiotensine-aldostérone et freine la dégradation de la bradykinine, réduisant la pression artérielle, le remodelage vasculaire et myocardique, et le stress oxydatif endothélial. Son intérêt en géroscience découle de la protection cardiovasculaire et cérébrovasculaire durable, distincte de celle des sartans dans la méta-analyse de van Vark (HR mortalité IEC 0,90 contre 0,99 sous ARA-II). En revanche, ses effets directs sur le muscle squelettique âgé ne se sont pas confirmés dans les essais randomisés récents. Ce résumé vise uniquement la discussion médicale.",
  "profile_en": "Off-patent, lipophilic ester prodrug ACE inhibitor converted hepatically to active perindoprilat. By inhibiting ACE (kininase II), it attenuates angiotensin II signaling and preserves bradykinin, lowering arterial pressure, improving endothelial function, and attenuating vascular and myocardial remodeling. Its longevity relevance centers on replicated vascular and cerebrovascular protection; pooled hypertension trials show ACE inhibitors lower all-cause mortality whereas ARBs do not (van Vark 2012: HR 0.90 vs 0.99, p-heterogeneity 0.036). Hypothesized direct anti-sarcopenia benefits failed in modern RCTs. For physician discussion only.",
  "dose_form_fr": "Protocoles étudiés dans les essais cliniques (à discuter avec un médecin — aucun conseil de posologie personnelle) : comprimés oraux de sel d'erbumine (2, 4, 8 mg ; équivalents à 2,5, 5, 10 mg de sel d'arginine), administrés en une prise matinale à jeun. Dans EUROPA (coronaropathie stable), le schéma cible était 8 mg/j d'erbumine seul. Dans PROGRESS (AVC/AIT) : 4 mg/j ± indapamide. Dans ADVANCE (DT2) : association fixe périndopril/indapamide. Dans HYVET (≥ 80 ans) : indapamide LP 1,5 mg + ajout de 2 à 4 mg/j. Dans ASCOT-BPLA : amlodipine 5–10 mg + ajout de 4 à 8 mg/j. Dans LACE et Sumukadas 2014 (sarcopénie/exercice) : 4 mg/j. Prescription médicale stricte requise.",
  "dose_form_en": "Regimens studied in published clinical trials (for physician discussion only — not personal dosing advice): oral erbumine salt tablets (2, 4, 8 mg; chemically equivalent to 2.5, 5, 10 mg arginine salt), taken once daily in the morning before food. EUROPA (stable CAD) targeted 8 mg/day erbumine monotherapy. PROGRESS (stroke/TIA) evaluated 4 mg/day ± indapamide. ADVANCE (T2DM) used fixed-dose perindopril plus indapamide. HYVET (age ≥80) stepped up 2–4 mg/day onto indapamide SR 1.5 mg. ASCOT-BPLA added 4–8 mg/day onto amlodipine 5–10 mg. LACE and Sumukadas 2014 (sarcopenia/exercise) studied 4 mg/day. Strict Rx supervision required.",
  "safety_fr": "Usage longévité/vieillissement strictement hors AMM. Contre-indications absolues : grossesse (toxicité fœtale encadrée FDA — arrêt immédiat), antécédent d'angiœdème (lié aux IEC, héréditaire ou idiopathique), association avec sacubitril/valsartan (délai de 36 h obligatoire) et aliskirène chez le diabétique. Risques majeurs : hyperkaliémie, insuffisance rénale aiguë (surtout sténose bilatérale des artères rénales ou déshydratation), hypotension orthostatique/syncope, toux sèche liée à la bradykinine (env. 4–11 % d'arrêts) et angiœdème potentiellement mortel. Surveillance indispensable avant et après initiation/titration : DFGe, créatinine sérique, potassium (K+), pression artérielle et statut de grossesse (HbA1c/lipides selon risque métabolique).",
  "safety_en": "Strictly off-label for aging/longevity without established vascular or hypertensive indication. Absolute contraindications: pregnancy (FDA boxed warning for fetal toxicity—discontinue immediately), prior ACEi/hereditary/idiopathic angioedema, concomitant sacubitril/valsartan (mandatory 36-hour washout), and aliskiren in diabetes. Major risks: hyperkalemia, acute kidney injury (volume depletion or bilateral renal artery stenosis), symptomatic/orthostatic hypotension, bradykinin-mediated dry cough (~4–11% discontinuation), and life-threatening angioedema. Required clinical/lab monitoring at baseline and after titration: eGFR, serum creatinine, potassium (K+), blood pressure, and pregnancy status (plus HbA1c/lipids per cardiometabolic risk).",
  "human_evidence_fr": "EUROPA (n=12 218, 4,2 ans, 8 mg seul) : −20 % de décès CV/IDM/arrêt cardiaque (p=0,0003, NNT≈50 sur 4 ans). PROGRESS (n=6 105, 4 ans) : −28 % d'AVC (p<0,0001 ; −43 % en association, nul en monothérapie) et −19 % de déclin cognitif MMSE (p=0,01). ADVANCE (n=11 140 DT2, 4,3 ans) : −9 % composite macro/microvasculaire (p=0,04), −18 % décès CV (p=0,03) et −14 % mortalité totale (HR 0,86, p=0,03 ; NNT 79 sur 5 ans). HYVET (n=3 845, ≥80 ans) : −21 % mortalité totale (p=0,02) et −64 % insuffisance cardiaque (p<0,001). Brugts 2009 (IPD n=29 463) : mortalité totale HR 0,89 (p=0,006). Limites : PEP-CHF (IC-FEp) neutre à long terme (HR 0,92) ; sarcopénie négative dans LACE (SPPB −0,1 pt, p=0,89) et Sumukadas 2014.",
  "human_evidence_en": "EUROPA (n=12,218, 4.2 yrs, 8 mg monotherapy): 20% RRR in CV death/MI/cardiac arrest (p=0.0003; NNT≈50 over 4 yrs). PROGRESS (n=6,105, 4 yrs): 28% stroke RRR (p<0.0001; 43% combination, null monotherapy) and 19% lower MMSE cognitive decline (p=0.01). ADVANCE (n=11,140 T2DM, 4.3 yrs): 9% composite reduction (p=0.04), 18% CV death (p=0.03), and 14% all-cause death (HR 0.86, p=0.03; NNT 79/5 yrs). HYVET (n=3,845, age ≥80): 21% lower all-cause mortality (p=0.02) and 64% lower HF (p<0.001). Brugts 2009 IPD (n=29,463): all-cause mortality HR 0.89 (p=0.006). Caveats: PEP-CHF (HFpEF) neutral overall (HR 0.92); negative sarcopenia RCTs (LACE SPPB −0.1, p=0.89; Sumukadas 2014 −8.6 m, p=0.43).",
  "pk_liver_fr": "Absorption orale rapide (biodisponibilité 65–75 %, pic à 1 h), réduite par les repas (prise avant le petit-déjeuner). Hydrolyse hépatique par estérases — sans passer par le CYP450 — en périndoprilate actif (20–27 % de la dose, pic 3–4 h) et métabolites inactifs. Demi-vie du parent : ~0,8–1 h ; demi-vie effective du périndoprilate : 3–10 h (phase terminale prolongée de 30–120 h par liaison à l'ECA). Liaison protéique faible du métabolite actif (10–20 %). Élimination presque exclusivement rénale : exposition doublée chez le sujet >70 ans ou insuffisant cardiaque ; ajustement requis si ClCr réduite et prudence/évitement si <30 mL/min. Pas d'interaction CYP majeure, mais interactions critiques : AINS/COX-2 (triple whammy rénal), lithium (toxicité), diurétiques épargneurs de K+/suppléments K+, sacubitril/valsartan.",
  "pk_liver_en": "Rapid oral absorption (bioavailability 65–75%, Tmax 1 h), decreased by food (taken pre-meal). Hepatocytes cleave the prodrug via esterases—NOT CYP450—into active perindoprilat (20–27% of dose, Tmax 3–4 h) plus inactive metabolites. Parent half-life is ~0.8–1 h; perindoprilat shows an effective half-life of 3–10 h and terminal phase of 30–120 h from tight ACE dissociation (steady state 3–6 days). Low active protein binding (10–20%). Almost exclusive renal elimination: AUC/Cmax roughly double in age >70 or heart failure; dose adjustment required in CKD and avoided/restricted if CrCl <30 mL/min (dialyzable). Minimal CYP interactions, but major DDI risks: NSAIDs/COX-2 (AKI), lithium (toxicity), K+-sparing diuretics/K+ supplements, sacubitril/valsartan.",
  "pmids": [
    "13678872",
    "11589932",
    "17765963",
    "18378519",
    "16154016",
    "19346520",
    "22511654",
    "35174663"
  ],
  "refs": [
    {
      "label": "Brugts et al. (2009) IPD Meta-Analysis: ADVANCE, EUROPA, PROGRESS (Eur Heart J)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19346520/"
    },
    {
      "label": "Fox et al. (2003) EUROPA Trial — Stable CAD (Lancet)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/13678872/"
    },
    {
      "label": "Patel et al. (2007) ADVANCE Trial — Type 2 Diabetes (Lancet)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17765963/"
    },
    {
      "label": "Beckett et al. (2008) HYVET Trial — Hypertension Aged ≥80 (N Engl J Med)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18378519/"
    },
    {
      "label": "van Vark et al. (2012) ACEi vs ARB Mortality Meta-Analysis (Eur Heart J)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22511654/"
    },
    {
      "label": "LACE Trial (2022) Perindopril for Sarcopenia (J Cachexia Sarcopenia Muscle)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35174663/"
    }
  ]
}
```