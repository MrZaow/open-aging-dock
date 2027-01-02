<!-- task_key=generics_evidence_audit:zofenopril | type=generics_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

## Clinical Audit — Zofenopril (Rx-Only)

**Verdict: `TIER_2` — Strong CV RCTs, Off-Label for Longevity (`cardio`, `rx: true`)**
*Doctor-discussion summary ONLY — never personal dosing or self-medication advice.*

### 1. Regulatory & Off-Label Status
- **Class / ATC:** Lipophilic, sulfhydryl (`-SH`) prodrug ACE inhibitor (`C09AA15`), hydrolyzed to active **zofenoprilat**.
- **EU / National SmPC (e.g., Zofenil, Bifril):** Essential hypertension (mild–moderate) and early acute myocardial infarction (AMI, ≤24 h, hemodynamically stable, non-thrombolyzed).
- **US FDA:** **Not approved** or marketed in the US.
- **Longevity:** **Off-label / unproven**; no indication for healthy aging or normotensive prevention.

### 2. Landmark Human Trials & Observed Regimens
*(Strictly **observed trial regimens**, never personal dosing advice.)*

- **SMILE-1** (*N Engl J Med* 1995;332(2):80-5; PMID `7990904`): RCT, n=1,556 anterior AMI (≤24 h; 6 wk Rx). 6-wk death/severe CHF: **7.1% vs 10.6%** (RRR 34%, P=0.018); severe CHF RRR 46% (P=0.018). **1-yr all-cause mortality: 10.0% vs 14.1%** (RRR 29%, 95% CI 6–51%, P=0.011).
- **SMILE-2** (*Am Heart J* 2003;145(1):80-7; PMID `12514658`): RCT, n=1,024 thrombolyzed AMI; **30–60 mg/d vs lisinopril 5–10 mg/d** (42 d). Drug-related severe hypotension **6.7% vs 9.8%** (P=0.048); overall 10.9% vs 11.7% (P=0.38); 6-wk mortality 3.2% vs 4.0% (P=0.38).
- **SMILE-ISCHEMIA** (*Am Heart J* 2007;153(3):445.e7-14; PMID `17307427`): RCT, n=349 post-MI, LVEF >40%; **30–60 mg/d vs placebo** (6 mo). Composite ischemia: **20.3% vs 35.9%** (P=0.001); exercise ST depression 14.2% vs 26.7% (P=0.024); angina 4.7% vs 14.3% (P=0.017).
- **SMILE-4** (*Clin Cardiol* 2012, pp. 416–423; PMID `22707187`): RCT, n=771 (ITT 716) post-AMI with LVD; **60 mg/d vs ramipril 10 mg/d** (+ ASA 100 mg/d, 1 yr). Death/CV hosp **OR 0.70** (95% CI 0.51–0.96, P=0.028); CV hosp OR 0.64 (P=0.006); **mortality NS** (OR 1.51, P=0.293).
- **SMILE-4 5-Yr Follow-Up** (*J Cardiovasc Pharmacol* 2017 May, pp. 298–304; PMID `28195948`): Tracked n=265 (5.5±2.1 yr): composite **27.8% vs 43.8%** (OR 0.65, P=0.041); CV hosp OR 0.61 (P=0.047); mortality NS (OR 0.75, P=0.459).
- **SMILE Pooled IPD** (*Open Heart* 2015;2(1):e000220; PMID `26380097`): n=3,630 AMI (6–48 wk, 30–60 mg/d). 1-yr death/CV hosp **HR 0.60 vs placebo** (P=0.0001) and **HR 0.77 vs pooled lisinopril/ramipril** (P=0.015). Post-hoc amlodipine subset (PMID `29972310`, n=3,488): HR 0.76 (P=0.013) vs other ACEIs + amlodipine.
- **Arterial Stiffness** (*Mol Biotechnol* 2025;67(9):3454-3466; PMID `37702881`): Prospective vs enalapril in hypertension; greater acute Aix drop (P<0.001) and chronic ao-PWV (P=0.004) and Aix (P=0.021) reductions.
- **H2S Mechanism:** Zofenoprilat releases **H2S** and prevented intimal hyperplasia in human vein segments ex vivo via MAPK/mTOR inhibition (*Eur J Vasc Endovasc Surg* 2022;63(2):336-346; PMID `34916111`); reviewed in *Cardiol J* 2022 (PMID `34622438`).

### 3. Limits & Longevity Gap
- **No healthy-aging / normotensive longevity RCTs** (no epigenetic clock, frailty, or primary mortality data).
- **No NIA ITP or mammalian lifespan extension data.**
- **SMILE caveats:** Single-consortium bias; SMILE-1 pre-reperfusion era (1995); SMILE-4 driven by CV hospitalization, not mortality, with high 5-yr attrition (265/518); heterogeneous pooled comparators; surrogate endpoints in `37702881`.

### 4. Pharmacokinetics & Organ Clearance
Rapid, complete oral absorption; ester hydrolysis to **zofenoprilat** (Tmax ~1.5 h, protein binding ~88%, **half-life ~5.5 h**). **No CYP metabolism** (low CYP interaction risk). Dual elimination: **~69% urine, ~26% feces**. Per EU SmPC: no adjustment if CrCl >45 mL/min; half-dose if CrCl <45 mL/min or mild–moderate hepatic impairment; quarter starting dose in dialysis; contraindicated in severe hepatic impairment.

### 5. Contraindications & Lab Monitoring
- **Contraindications:** Prior angioedema, pregnancy (2nd/3rd trimesters; contraception required), **severe hepatic impairment**, **sacubitril/valsartan** (≥36 h washout), **aliskiren** in diabetes or eGFR <60, bilateral renal artery stenosis, ACEI hypersensitivity.
- **Adverse Effects:** Dry cough (lower tussigenic tendency vs ramipril reported), hypotension, hyperkalemia, rising creatinine/AKI, rare neutropenia.
- **Monitoring (physician-directed):** Baseline/periodic **eGFR/creatinine, BUN, K+, blood pressure**, **HbA1c/lipids** as clinically indicated, and **CBC/WBC** if infection signs arise.

```json
{
  "id": "zofenopril",
  "tier": 2,
  "category": "cardio",
  "rx": true,
  "name_fr": "Zofénopril",
  "name_en": "Zofenopril",
  "subtitle_fr": "IEC lipophile à groupe sulfhydryle (donneur H2S/NO) — UE uniquement, non approuvé FDA",
  "subtitle_en": "Lipophilic sulfhydryl ACE inhibitor (H2S/NO donor) — EU-approved, not FDA-approved",
  "verdict_fr": "Niveau 2 — Preuves CV solides, longévité hors AMM",
  "verdict_en": "Tier 2 — Strong CV trials, off-label for longevity",
  "profile_fr": "Prodrogue IEC lipophile contenant un groupe sulfhydryle (-SH), convertie en zofénoprilate actif. Autorisée en Europe (Zofenil, Bifril ; code ATC C09AA15) dans l'hypertension essentielle légère à modérée et la phase aiguë de l'infarctus du myocarde (IDM), mais non approuvée par la FDA américaine. Son profil géroprotecteur potentiel repose sur une forte pénétration tissulaire, un effet antioxydant et une libération accrue de sulfure d'hydrogène (H2S) et de monoxyde d'azote (NO), deux médiateurs clés de la santé endothéliale. Son usage en prévention du vieillissement chez le sujet sain reste strictement hors AMM.",
  "profile_en": "Lipophilic, sulfhydryl-containing (-SH) ACE inhibitor prodrug hydrolyzed to active zofenoprilat. Authorized across Europe (Zofenil, Bifril; ATC C09AA15) for mild-to-moderate essential hypertension and early acute myocardial infarction (AMI), though not approved by the US FDA. Its mechanistic interest for vascular aging stems from high tissue penetration, antioxidant scavenging, and enhanced hydrogen sulfide (H2S) plus nitric oxide (NO) bioavailability supporting endothelial homeostasis. Use strictly for healthy-aging longevity remains off-label and requires physician supervision.",
  "dose_form_fr": "Résumé pour discussion médicale uniquement (aucun conseil posologique personnel ni automédication). Comprimés pelliculés (sel de calcium) disponibles en UE à 7,5 mg, 15 mg, 30 mg et 60 mg (aussi en association fixe avec l'hydrochlorothiazide). Schémas observés dans les essais uniquement : 30 à 60 mg/jour sur 6 à 48 semaines dans le programme SMILE poolé (42 j dans SMILE-2 vs lisinopril 5–10 mg/j ; 6 mois dans SMILE-ISCHEMIA ; 60 mg/j durant 1 an dans SMILE-4 vs ramipril 10 mg/j + aspirine 100 mg/j). Toute prescription relève exclusivement d'un médecin selon l'indication, la tension et les fonctions rénale/hépatique.",
  "dose_form_en": "Doctor-discussion summary ONLY (never personal dosing or self-medication advice). EU film-coated tablets (calcium salt) come in 7.5 mg, 15 mg, 30 mg, and 60 mg strengths (plus fixed HCTZ combos). Observed clinical trial regimens only: 30–60 mg/day over 6–48 weeks across the pooled SMILE program (42 days in SMILE-2 vs lisinopril 5–10 mg/d; 6 months in SMILE-ISCHEMIA; 60 mg/day for 1 year in SMILE-4 vs ramipril 10 mg/d + aspirin 100 mg/d). Any prescribing or titration belongs exclusively to a physician based on indication, blood pressure, and renal/hepatic function.",
  "safety_fr": "Contre-indications absolues : antécédent d'angio-œdème (lié aux IEC, héréditaire ou idiopathique), grossesse (2e/3e trimestres ; contraception requise si potentiel reproductif), insuffisance hépatique sévère, association avec sacubitril/valsartan (délai ≥36 h), aliskiren si diabète ou DFG < 60 mL/min, sténose bilatérale des artères rénales. Effets de classe : hypotension (sujet déshydraté/post-IDM), hyperkaliémie, hausse de créatinine/IRA, toux sèche (tendance tussigène potentiellement moindre que le ramipril), rare neutropénie. Suivi biologique : DFG/créatinine, urée, K+, pression artérielle, bilan cardiométabolique (HbA1c, lipides) et NFS si signes d'infection.",
  "safety_en": "Absolute contraindications: prior angioedema (ACEI-related, hereditary, or idiopathic), pregnancy (2nd/3rd trimesters; effective contraception required), severe hepatic impairment, concomitant sacubitril/valsartan (≥36 h washout), aliskiren with diabetes or eGFR < 60 mL/min, and bilateral renal artery stenosis. Class risks: first-dose or symptomatic hypotension, hyperkalemia, rising creatinine/AKI, dry cough (lower tussigenic profile vs ramipril in crossover studies), and rare neutropenia. Monitoring: baseline/periodic eGFR, creatinine, BUN, serum K+, blood pressure, routine lipids/HbA1c, and CBC if infection signs appear.",
  "human_evidence_fr": "Essais randomisés majeurs en cardiologie (programme SMILE) : SMILE-1 (n = 1 556 IDM antérieurs, 1995) a réduit la mortalité ou l'IC sévère à 6 semaines (−34 %, P = 0,018) et la mortalité toutes causes à 1 an (10,0 % vs 14,1 %, −29 %, P = 0,011). SMILE-2 (n = 1 024) a montré moins d'hypotensions sévères liées au traitement vs lisinopril (6,7 % vs 9,8 %, P = 0,048). SMILE-ISCHEMIA (n = 349, FEVG > 40 %) a abaissé l'ischémie à 6 mois (20,3 % vs 35,9 %, P = 0,001). SMILE-4 (n = 771) et son suivi à 5 ans (n = 265) ont réduit les hospitalisations CV vs ramipril + aspirine (OR 0,70 à 1 an, P = 0,028 ; mortalité NS). Méta-analyse IPD (n = 3 630) : HR 0,60 vs placebo. Étude 2025 vs énalapril : moindre rigidité artérielle (VOP aortique P = 0,004). Limites : aucun ECR de longévité chez le sujet sain ni données ITP de durée de vie.",
  "human_evidence_en": "Landmark CV RCTs (SMILE program): SMILE-1 (n = 1,556 anterior AMI, 1995) lowered 6-week death/severe CHF (−34%, P = 0.018) and 1-year all-cause mortality (10.0% vs 14.1%, −29%, P = 0.011). SMILE-2 (n = 1,024) showed lower drug-related severe hypotension vs lisinopril (6.7% vs 9.8%, P = 0.048). SMILE-ISCHEMIA (n = 349, LVEF > 40%) cut 6-month ischemia (20.3% vs 35.9%, P = 0.001). SMILE-4 (n = 771) and its 5-year follow-up (n = 265) cut CV hospitalizations vs ramipril + ASA (1-yr OR 0.70, P = 0.028; mortality NS). Pooled IPD (n = 3,630): HR 0.60 vs placebo, HR 0.77 vs other ACEIs. A 2025 prospective study vs enalapril showed greater ao-PWV (P = 0.004) and Aix reductions. Limits: single-consortium bias, pre-reperfusion SMILE-1, no healthy-aging RCT or ITP lifespan data.",
  "pk_liver_fr": "Absorption orale rapide et complète avec hydrolyse estérasique en zofénoprilate actif (Tmax ≈ 1,5 h, liaison aux protéines plasmatiques ≈ 88 %, demi-vie terminale ≈ 5,5 h). Aucune métabolisation par les cytochromes P450 (CYP), limitant fortement le risque d'interactions pharmacocinétiques médicamenteuses. Double voie d'élimination équilibrée : ≈ 69 % urinaire et ≈ 26 % fécale (hépatobiliaire). Selon le RCP européen : pas d'ajustement si ClCr > 45 mL/min ; réduction de moitié en cas d'insuffisance rénale modérée à sévère (ClCr < 45 mL/min) ou d'insuffisance hépatique légère à modérée ; quart de dose initiale sous dialyse ; contre-indiqué en insuffisance hépatique sévère.",
  "pk_liver_en": "Rapid, complete oral absorption with ester hydrolysis to active zofenoprilat (Tmax ~1.5 h, plasma protein binding ~88%, terminal half-life ~5.5 h). Not metabolized by Cytochrome P450 (CYP) enzymes, minimizing CYP-mediated drug–drug interaction risk. Balanced dual elimination: ~69% excreted in urine and ~26% in feces (hepatic/biliary). Per EU SmPC: no adjustment when CrCl > 45 mL/min; dose halved in moderate-to-severe renal impairment (CrCl < 45 mL/min) or mild-to-moderate hepatic impairment; quarter starting dose in dialysis patients; strictly contraindicated in severe hepatic impairment.",
  "pmids": [
    "7990904",
    "12514658",
    "17307427",
    "22707187",
    "28195948",
    "26380097",
    "37702881",
    "34622438"
  ],
  "refs": [
    {
      "label": "SMILE-1 RCT — Ambrosioni et al., NEJM 1995",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7990904/"
    },
    {
      "label": "SMILE-2 RCT — Borghi et al., Am Heart J 2003",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12514658/"
    },
    {
      "label": "SMILE-ISCHEMIA RCT — Borghi et al., Am Heart J 2007",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17307427/"
    },
    {
      "label": "SMILE-4 RCT — Borghi et al., Clin Cardiol 2012",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22707187/"
    },
    {
      "label": "SMILE Pooled IPD — Borghi et al., Open Heart 2015",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26380097/"
    },
    {
      "label": "Arterial Stiffness vs Enalapril — Palić et al., Mol Biotechnol 2025",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37702881/"
    }
  ]
}
```