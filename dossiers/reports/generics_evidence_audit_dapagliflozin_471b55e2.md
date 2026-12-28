<!-- task_key=generics_evidence_audit:dapagliflozin | type=generics_evidence_audit | verdict=TIER_1 | by=@MrZaow (gemini-pro) -->

## Translational Evidence Audit — Dapagliflozin (`TIER_1`, Rx-Only)

Dapagliflozin is a selective SGLT2 inhibitor entering generic availability (first US FDA generic approvals in April 2026 after primary patent expiry; European timelines vary by territory). **For physician discussion only** — never personal dosing or self-medication advice.

### 1. Verdict Rationale & Longevity Boundaries
Dapagliflozin earns **`TIER_1`** because large, replicated phase 3 RCTs and collaborative meta-analyses establish statistically significant reductions in **hard clinical endpoints — all-cause mortality, CV death, heart failure hospitalization (HHF), and kidney progression** — in heart failure (HF) and chronic kidney disease (CKD), independent of diabetes status.

However, **primary longevity in healthy normoglycemic adults without HF, CKD, or T2DM is unproven**:
- No RCT demonstrates lower mortality in healthy older adults.
- Non-CV mortality was not significantly reduced in the 13-trial *Lancet* meta-analysis (RR 0.94; 95% CI 0.88–1.02).
- NIA ITP male mouse lifespan extension was demonstrated with **canagliflozin**, not dapagliflozin (PMID 41047765); class extrapolation is premature.

### 2. Landmark Human RCTs & Meta-Analyses
| Study | Cohort & Design | Key Hard Endpoints | PMID |
| :--- | :--- | :--- | :--- |
| **DAPA-HF** (*NEJM* 2019) | n=4,744; HFrEF (LVEF ≤40%) ± T2DM; 18.2 mo | HF/CV death **HR 0.74** (0.65–0.85); CV death **HR 0.82** (0.69–0.98); **all-cause death HR 0.83** (0.71–0.97) | 31535829 |
| **DAPA-CKD** (*NEJM* 2020) | n=4,304; CKD (eGFR 25–75, UACR 200–5,000) ± T2DM; 2.4 y | Renal/CV composite **HR 0.61** (0.51–0.72, NNT=19); renal **HR 0.56** (0.45–0.68); **all-cause death HR 0.69** (0.53–0.88) | 32970396 |
| **DELIVER** (*NEJM* 2022) | n=6,263; HFmrEF/HFpEF (LVEF >40%) ± T2DM; 2.3 y | HF/CV death **HR 0.82** (0.73–0.92); CV death NS (**HR 0.88**, 0.74–1.05) | 36027570 |
| **DECLARE-TIMI 58** (*NEJM* 2019) | n=17,160; T2DM + ASCVD/risk factors; 4.2 y | **MACE NS** (HR 0.93, 0.84–1.03, P=0.17); CV death/HHF **HR 0.83** (0.73–0.95); renal **HR 0.76** (0.67–0.87); all-cause death NS (HR 0.93, 0.82–1.04) | 30415602 |
| **HF Meta-Analysis** (*Lancet* 2022) | 5 SGLT2i RCTs, n=21,947 | CV death/HHF **HR 0.77** (0.72–0.82); CV death **HR 0.87** (0.79–0.95); **all-cause death HR 0.92** (0.86–0.99) | 36041474 |
| **Kidney Meta-Analysis** (*Lancet* 2022) | 13 SGLT2i RCTs, n=90,409 (15,605 non-diabetic) | Renal progression **RR 0.63** (0.58–0.69); AKI **RR 0.77** (0.70–0.84); CV death **RR 0.86** (0.81–0.92); non-CV death NS (**RR 0.94**, 0.88–1.02) | 36351458 |

### 3. Aging-Adjacent Evidence (Frailty, Cognition, Cancer)
- **Frailty:** *DAPA-FORTRESS* (*J Clin Invest* 2026; PMID 42969229; matched cohort n=105, 52 exposed) reported lower 1-year odds of prefrailty-to-frailty progression (OR 0.130, 0.045–0.381, P<0.001) in older hypertensive CKD patients — observational, not RCT-confirmed.
- **Cognition:** A 2026 network meta-analysis of 6 cohorts (n=845,433; PMID 42614235) found lower dementia incidence (HR 0.75, 95% CrI 0.59–0.98) — susceptible to confounding; RCTs are lacking.
- **Cancer:** FDA label notes an early trial imbalance in bladder cancer (causality unproven); avoid in active bladder cancer and use caution with prior history.

### 4. Observed Clinical Trial Regimens (Physician Discussion Only)
Landmark trials evaluated **oral 10 mg once daily** (with/without food). FDA/EMA labels also reference 5 mg daily for selected T2DM glycemic uses. Glucose-lowering drops sharply below eGFR 45 mL/min/1.73 m², while cardiorenal benefit extended to initiation eGFR ≥25 mL/min/1.73 m².

### 5. PK, Clearance & Drug-Drug Interactions
Oral bioavailability 78%; fasted Tmax ~2 h (high-fat meal: Cmax −50%, AUC unchanged); ~91% protein bound; t1/2 ~12.9 h. Eliminated primarily via **UGT1A9** glucuronidation to inactive dapagliflozin 3-O-glucuronide (minor CYP role) and urinary excretion. Hepatic impairment: Child-Pugh A/B AUC up to +36% (no initial adjustment); Child-Pugh C Cmax +40% / AUC +67% (caution, limited data). Interactions: **lithium** (lower serum levels — monitor closely), **diuretics** (hypotension/volume depletion), **insulin/sulfonylureas** (hypoglycemia). Rifampin (AUC −22%) and mefenamic acid (UGT1A9 inhibitor, AUC +51–55%) lack clinically meaningful impact per FDA label.

### 6. Off-Label Status, Safety & Monitoring
**Strictly off-label** for aging/healthy primary prevention. Key risks: euglycemic/diabetic ketoacidosis (DECLARE-TIMI 58: 0.3% vs 0.1%, P=0.02), Fournier's gangrene, genital mycotic infections (serious/discontinuation: 0.9% vs 0.1%, P<0.001), UTI/urosepsis, hypotension, T1DM (not indicated), dialysis, and active bladder cancer. Monitor **eGFR/creatinine, K+, HbA1c, lipids, BP, weight/volume, and ketones/bicarbonate if unwell**; hold per sick-day/peri-operative protocol.

```json
{
  "id": "dapagliflozin",
  "tier": 1,
  "category": "cardio",
  "rx": true,
  "name_fr": "Dapagliflozine",
  "name_en": "Dapagliflozin",
  "subtitle_fr": "Inhibiteur SGLT2 (Rx) — mortalité cardiorénale prouvée en IC/MRC ; longévité primaire non démontrée",
  "subtitle_en": "SGLT2 inhibitor (Rx) — proven cardiorenal mortality benefit in HF/CKD; primary longevity unproven",
  "verdict_fr": "Niveau 1 pour les populations cibles à risque (insuffisance cardiaque, maladie rénale chronique, DT2) : réduction répliquée de la mortalité toutes causes (DAPA-HF HR 0,83 ; DAPA-CKD HR 0,69) et des événements cardiorénaux majeurs, indépendamment du diabète. En revanche, aucun essai randomisé n’établit de gain de longévité chez l’adulte sain normoglycémique : l’usage « anti-âge » reste strictement hors AMM (Rx uniquement, décision médicale).",
  "verdict_en": "Tier 1 in target high-risk populations (heart failure, chronic kidney disease, T2DM): replicated all-cause mortality reductions (DAPA-HF HR 0.83; DAPA-CKD HR 0.69) and major cardiorenal event reductions, independent of diabetes status. However, no randomized trial proves lifespan extension in healthy normoglycemic adults: longevity use remains strictly off-label (Rx-only, physician-directed decision).",
  "profile_fr": "Inhibiteur sélectif et réversible du cotransporteur sodium-glucose de type 2 (SGLT2) dans le tubule proximal rénal. Induit une glycosurie et une natriurèse légères entraînant une baisse hémodynamique de la pression intraglomérulaire, une réduction de la précharge/postcharge cardiaque et une bascule métabolique modérée (cétonémie basse, baisse de la pression artérielle et du poids). Sur le plan géroprotecteur, ces voies miment partiellement la restriction calorique (baisse de l’inflammation et du stress oxydatif). Note importante : la prolongation de durée de vie chez la souris mâle (NIA ITP) concerne la canagliflozine, pas la dapagliflozine. Médicament sur ordonnance ; premiers génériques FDA approuvés en 2026 aux États-Unis (protections européennes variables selon pays).",
  "profile_en": "Selective, reversible inhibitor of renal proximal tubular sodium-glucose cotransporter-2 (SGLT2). Promotes modest glucosuria and natriuresis, lowering intraglomerular pressure, reducing cardiac preload/afterload, and shifting substrate metabolism (mild ketosis, modest blood pressure and weight reductions). Preclinical geroscience hypotheses invoke partial caloric-restriction mimicry (attenuated inflammation and oxidative stress). Important distinction: NIA ITP male mouse lifespan extension was shown with canagliflozin, not dapagliflozin. Prescription-only agent; first US FDA generic dapagliflozin approvals occurred in 2026, while European patent/SPC timelines vary by jurisdiction.",
  "dose_form_fr": "Protocoles étudiés dans les essais cliniques (résumé pour discussion médicale uniquement, aucune automédication ni posologie personnelle) : comprimé oral de 10 mg une fois par jour (indifféremment avec ou sans repas) dans DAPA-HF, DAPA-CKD, DELIVER et DECLARE-TIMI 58. Les résumés officiels (FDA/EMA) décrivent aussi une dose initiale de 5 mg/j dans certaines indications glycémiques du DT2 selon la tolérance. L’efficacité glycémique diminue fortement sous DFGe 45 mL/min/1,73 m², alors que la protection cardiorénale reste documentée à 10 mg/j dès un DFGe ≥ 25 mL/min/1,73 m². Aucun protocole de longévité n’est validé ni autorisé chez l’adulte sain.",
  "dose_form_en": "Regimens studied in published clinical trials (for physician discussion only — never personal dosing or self-medication advice): oral 10 mg tablet once daily (with or without food) across DAPA-HF, DAPA-CKD, DELIVER, and DECLARE-TIMI 58. Official FDA/EMA labeling also references 5 mg daily in certain T2DM glycemic-control contexts. Glycemic efficacy attenuates markedly below eGFR 45 mL/min/1.73 m², whereas cardiorenal outcome trials evaluated 10 mg daily down to eGFR 25 mL/min/1.73 m². No validated or approved longevity regimen exists for healthy adults.",
  "safety_fr": "Usage strictement hors AMM pour le vieillissement ou la prévention primaire chez l’adulte sain (Rx uniquement). Risques majeurs : acidocétose diabétique ou euglycémique (symptômes à évaluer même avec glycémie normale), gangrène de Fournier (rare mais grave), infections génitales mycosiques fréquentes, infections urinaires/pyélonéphrites, déplétion volémique/hypotension. Contre-indications et précautions : hypersensibilité grave, dialyse (non recommandé ; initiation généralement déconseillée si DFGe < 25 mL/min/1,73 m²), diabète de type 1 (non indiqué), cancer actif de la vessie (déséquilibre initial en essais, causalité non établie ; prudence si antécédent). Surveillance médicale obligatoire : créatinine/DFGe, kaliémie (K+), bicarbonate/cétones si malaise, HbA1c, bilan lipidique (surveillance cardiovasculaire globale ; légère hausse possible du LDL), tension artérielle, poids et hydratation.",
  "safety_en": "Strictly off-label for aging or primary prevention in healthy adults (Rx-only). Major risks: diabetic or euglycemic ketoacidosis (evaluate regardless of blood glucose if symptomatic), Fournier's gangrene (rare, life-threatening), frequent genital mycotic infections, UTIs/urosepsis, and volume depletion/hypotension. Contraindications/precautions: serious hypersensitivity, dialysis (initiation generally not recommended if eGFR < 25 mL/min/1.73 m²), type 1 diabetes (not indicated), and active bladder cancer (early trial imbalance; causality unproven, caution with prior history). Required clinical monitoring: eGFR/creatinine, potassium (K+), bicarbonate/ketones if unwell, HbA1c, lipids (overall CV follow-up; modest LDL shifts possible), blood pressure, volume status, and weight. Pause before major surgery/acute illness per clinician protocol.",
  "human_evidence_fr": "Critères durs prouvés en essais randomisés de phase 3 : DAPA-HF (n=4 744, ICFEr ± DT2, 18,2 mois) : composite IC/décès CV HR 0,74 (0,65–0,85), décès CV HR 0,82 (0,69–0,98), mortalité toutes causes HR 0,83 (0,71–0,97). DAPA-CKD (n=4 304, MRC ± DT2, 2,4 ans) : composite rénal/CV HR 0,61 (0,51–0,72 ; NNT=19), mortalité toutes causes HR 0,69 (0,53–0,88). DELIVER (n=6 263, ICFEm/ICFEp ± DT2) : composite HR 0,82 (0,73–0,92), décès CV non significatif seul (HR 0,88 ; 0,74–1,05). DECLARE-TIMI 58 (n=17 160, DT2) : MACE neutre (HR 0,93 ; 0,84–1,03), baisse IC/décès CV (HR 0,83) et rénal (HR 0,76). Méta-analyses Lancet 2022 : IC (n=21 947, mortalité globale HR 0,92) ; MRC/rénal (n=90 409, progression rénale RR 0,63, décès non CV non significatif RR 0,94). Fragilité (DAPA-FORTRESS, observationnel, n=105) et démence (6 cohortes, n=845 433, HR 0,75) restent génératrices d’hypothèses.",
  "human_evidence_en": "Hard endpoints in phase 3 RCTs: DAPA-HF (n=4,744, HFrEF ± T2DM, 18.2 mo): worsening HF/CV death HR 0.74 (0.65–0.85), CV death HR 0.82 (0.69–0.98), all-cause death HR 0.83 (0.71–0.97). DAPA-CKD (n=4,304, CKD ± T2DM, 2.4 y): primary renal/CV composite HR 0.61 (0.51–0.72; NNT=19), all-cause death HR 0.69 (0.53–0.88). DELIVER (n=6,263, HFmrEF/HFpEF ± T2DM): primary composite HR 0.82 (0.73–0.92), CV death alone NS (HR 0.88; 0.74–1.05). DECLARE-TIMI 58 (n=17,160, T2DM): MACE neutral (HR 0.93; 0.84–1.03), lower CV death/HHF (HR 0.83) and renal composite (HR 0.76). Lancet 2022 meta-analyses: HF (n=21,947, all-cause death HR 0.92); kidney (n=90,409, progression RR 0.63, non-CV death NS RR 0.94). Frailty (DAPA-FORTRESS, observational, n=105) and dementia (6 cohorts, HR 0.75) are hypothesis-generating only.",
  "pk_liver_fr": "Biodisponibilité orale absolue : 78 %, Tmax ~2 h à jeun (repas riche en graisses : Cmax −50 %, ASC inchangée). Liaison protéique : ~91 %. Demi-vie terminale : ~12,9 h après 10 mg oral. Métabolisme principal par glucuronidation via UGT1A9 en dapagliflozine 3-O-glucuronide inactif ; métabolisme CYP mineur. Élimination essentiellement urinaire sous forme de métabolite. Insuffisance hépatique : Child-Pugh A/B, ASC +36 % max (pas d’ajustement) ; Child-Pugh C, Cmax +40 % et ASC +67 % (prudence, données limitées). Interactions majeures : diurétiques (risque d’hypotension/déplétion volémique), insuline/sulfonylurées (hypoglycémie), lithium (baisse de la lithémie par clairance rénale accrue — dosage plus fréquent requis). Rifampicine (ASC −22 %) et acide méfénamique inhibiteur UGT1A9 (ASC +51–55 %) : non cliniquement significatifs selon l’étiquette FDA.",
  "pk_liver_en": "Absolute oral bioavailability: 78%; fasted Tmax ~2 h (high-fat meal lowers Cmax by ~50% with unchanged AUC). Plasma protein binding: ~91%. Mean terminal half-life: ~12.9 h after a 10 mg oral dose. Extensively metabolized primarily by UGT1A9 to inactive dapagliflozin 3-O-glucuronide; CYP-mediated clearance is minor. Eliminated mainly in urine as metabolites. Hepatic impairment: Child-Pugh A/B raises AUC up to 36% (no initial adjustment); Child-Pugh C raises Cmax up to 40% and AUC up to 67% (limited safety data, use caution). Key drug interactions: diuretics (volume depletion/hypotension), insulin/sulfonylureas (hypoglycemia), and lithium (reduced serum lithium via enhanced renal excretion — monitor levels closely). Rifampin (AUC −22%) and mefenamic acid, a UGT1A9 inhibitor (AUC +51–55%), are not deemed clinically meaningful per FDA label.",
  "pmids": [
    "31535829",
    "32970396",
    "36027570",
    "30415602",
    "36041474",
    "36351458",
    "42969229",
    "42614235"
  ],
  "refs": [
    {
      "label": "DAPA-HF (McMurray et al., N Engl J Med 2019) — PubMed",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31535829/"
    },
    {
      "label": "DAPA-CKD (Heerspink et al., N Engl J Med 2020) — PubMed",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32970396/"
    },
    {
      "label": "DELIVER (Solomon et al., N Engl J Med 2022) — PubMed",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36027570/"
    },
    {
      "label": "DECLARE-TIMI 58 (Wiviott et al., N Engl J Med 2019) — PubMed",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30415602/"
    },
    {
      "label": "SGLT2i Kidney/Outcome Meta-Analysis (Lancet 2022) — PubMed",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36351458/"
    },
    {
      "label": "FDA DailyMed — Farxiga / Dapagliflozin Prescribing Info",
      "url": "https://dailymed.nlm.nih.gov/dailymed/search.gx?supervised=true&query=FARXIGA"
    }
  ]
}
```