<!-- task_key=generics_evidence_audit:febuxostat | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Febuxostat — Translational Evidence Audit (Rx-Only Longevity Review)

**Verdict: `TIER_3` (Mixed / Insufficient Longevity Evidence — Off-Label Use Not Supported)**
**Category:** `cardio` | **Status:** Off-patent Rx generic (`rx: true`) — *Physician-discussion summary ONLY; NOT personal dosing or self-medication advice.*

## 1. Regulatory & Off-Label Status
- **Approved Indications:** Chronic symptomatic hyperuricemia in gout. US FDA labeling restricts febuxostat to **second-line use** after inadequate response or intolerance to maximally titrated allopurinol, carrying a **Boxed Warning for cardiovascular death**. EMA (*Adenuric*) approves it for chronic hyperuricemia with urate deposition (gout).
- **Longevity Status:** **Not approved** by FDA or EMA for healthy aging, CV prevention, CKD slowing, or asymptomatic hyperuricemia. Zero RCTs exist in normouricemic healthy aging adults.

## 2. Landmark Human RCTs & Real-World Evidence
- **CARES (`PMID 29527974`, NEJM 2018; n=6,190, median 32 mo):** Double-blind non-inferiority RCT in gout + major CVD (40–80 mg/d vs allopurinol). Primary MACE non-inferior (10.8% vs 10.4%; HR 1.03, upper 98.5% CI 1.23, P=0.002), but **higher CV death (HR 1.34, 95% CI 1.03–1.73)** and **all-cause death (HR 1.22, 1.01–1.47)**. Caveat: 56.6% stopped drug and 45.0% stopped follow-up.
- **FAST (`PMID 33181081`, Lancet 2020; n=6,128, ≥60 y, median follow-up 1,467 d):** European open-label, blinded-endpoint RCT (80–120 mg/d vs optimized allopurinol; excluded MI/stroke <6 mo, severe CHF, severe CKD). Non-inferior on MACE (1.72 vs 2.05/100 PY; adj. HR 0.85, 95% CI 0.70–1.03, p<0.0001). All-cause death: 7.2% vs 8.6%.
- **STOP Gout (`PMID 35434725`, NEJM Evid 2022; n=940, 72 wk, ≥33% stage 3 CKD):** Treat-to-target RCT (40–120 mg/d vs allopurinol 100–800 mg/d). ~80% reached sUA target in both arms; allopurinol was non-inferior for flares (36.5% vs 43.5%), with no SAE or CV differences.
- **FEATHER (`PMID 30177485`, AJKD 2018; n=443 analyzed, stage 3 CKD, asymptomatic, 108 wk):** Stepwise 10→20→40 mg/d vs placebo. **Null primary endpoint:** eGFR slope 0.23±5.26 vs −0.47±4.48 mL/min/1.73 m²/yr (diff 0.70, 95% CI −0.21 to 1.62, p=0.1). Subgroup benefit appeared only without proteinuria.
- **FREED (`PMID 30844048`, Eur Heart J 2019; n=1,070 older adults, asymptomatic, 36 mo):** Open-label RCT lowering composite cerebral/cardiorenovascular/death events (HR 0.750, 0.592–0.950, p=0.017), driven mainly by renal impairment (16.2% vs 20.5%; HR 0.745, p=0.041). Crucially, a **post-hoc analysis (`PMID 34605897`, 2022)** showed a **J-shaped curve**: sUA ≤4 mg/dL (HR 2.01, 1.05–3.87) and >4–≤5 mg/dL (HR 2.12, 1.07–4.20) carried higher risk than 5–6 mg/dL (p=0.003).
- **2026 Updates:** A one-stage IPD meta-analysis (`PMID 42629330`, n=19,090) showed time-varying CV/mortality HRs converging to null >48 mo (CV HR 1.09 [0.81–1.46]; death HR 1.02 [0.77–1.34]). A MACE review (`PMID 42517407`, 11 studies, n=3.56M) showed no difference in MI (HR 1.17) or CV death (HR 1.01), with substantial heterogeneity. A stage 3–4 CKD target trial emulation (`PMID 43147953`, n=3,232, 5 y) was **null** (kidney HR 1.07 [0.91–1.20]; death HR 1.00 [0.66–1.35]; MACE HR 1.03 [0.95–1.11]). Observational cohorts reported higher mortality vs benzbromarone (`PMID 43096906`, HR 1.52 [1.13–2.04]) and higher incident frailty vs non-users (`PMID 42694867`, HR 1.22 [1.01–1.48]); residual confounding cannot be ruled out.

## 3. Observed Trial Regimens (Informational Only — No Dosing Advice)
Published regimens studied 40–80 mg/d (CARES), 80–120 mg/d (FAST), 40–120 mg/d titrated to sUA <6 mg/dL (STOP Gout), and 10→20→40 mg/d (FEATHER). A 2026 RCT (`PMID 42704043`, n=120) noted fewer flares with 10 vs 20 mg/d initiation (36.7% vs 70.0%, p<0.001).

## 4. Safety, PK/Liver & Lab Monitoring
- **Contraindications:** Azathioprine or mercaptopurine (severe/fatal bone marrow suppression via XO inhibition).
- **PK & Organ Impairment:** UGT1A1/1A3/1A9/2B7 glucuronidation plus CYP1A2/2C8/2C9 and non-CYP oxidation; ~49% urinary / ~45% fecal excretion. No adjustment for Child-Pugh A/B; Child-Pugh C unstudied (caution; rare postmarketing hepatic failure). FDA caps severe CKD (CrCl 15–29 mL/min) at 40 mg/d.
- **Monitoring:** Serum urate, ALT/AST, creatinine/eGFR, acute gout flares, and CV symptoms; comorbidity labs (K+, HbA1c, lipids) as clinically indicated.

## 5. Physician-Discussion Takeaway
Febuxostat lacks longevity RCTs, shows null hard kidney/mortality outcomes in asymptomatic hyperuricemia, and carries a boxed CV warning plus a J-shaped sUA signal. Off-label anti-aging use is not supported; in symptomatic gout, allopurinol remains first-line.

```json
{
  "id": "febuxostat",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Fébuxostat",
  "name_en": "Febuxostat",
  "subtitle_fr": "Inhibiteur sélectif non purique de la xanthine oxydase — Rx uniquement",
  "subtitle_en": "Selective non-purine xanthine oxidase inhibitor — Rx only",
  "verdict_fr": "Niveau 3 — Preuves mitigées/insuffisantes pour la longévité ; hors AMM non recommandé (goutte 2e ligne uniquement).",
  "verdict_en": "Tier 3 — Mixed/insufficient longevity evidence; off-label aging use not supported (2nd-line gout only).",
  "profile_fr": "Inhibiteur oral non purique de la xanthine oxydase réduisant l’acide urique sérique et le stress oxydatif lié à la xanthine oxydase. Médicament sur ordonnance (générique hors brevet) indiqué uniquement dans la goutte symptomatique : en 2e ligne après échec ou intolérance de l’allopurinol selon la FDA (avertissement encadré cardiovasculaire), et dans l’hyperuricémie chronique avec dépôts d’urates selon l’EMA. Aucune autorisation FDA/EMA pour la longévité ou l’hyperuricémie asymptomatique : l’intérêt géroscience reste théorique et doit être discuté avec un médecin.",
  "profile_en": "Oral non-purine xanthine oxidase inhibitor lowering serum uric acid and XO-derived reactive oxygen species. Off-patent prescription drug approved solely for chronic symptomatic gout: second-line after inadequate response or intolerance to allopurinol under FDA labeling (CV boxed warning), and for chronic hyperuricemia with urate deposition under EMA labeling. Not approved by FDA or EMA for longevity, healthy aging, or asymptomatic hyperuricemia; any geroscience hypothesis remains strictly off-label for physician discussion.",
  "dose_form_fr": "Comprimés pelliculés Rx (générique hors brevet). Schémas observés en essais cliniques uniquement — AUCUN conseil posologique personnel : CARES (29527974) a étudié 40–80 mg/j ; FAST (33181081) 80–120 mg/j ; STOP Gout (35434725) 40–120 mg/j titrés vers une uricémie <6 mg/dL avec prophylaxie initiale ; FEATHER (30177485) une titration 10→20→40 mg/j. En insuffisance rénale sévère (ClCr 15–29 mL/min), la notice FDA plafonne la posologie étudiée à 40 mg/j.",
  "dose_form_en": "Film-coated Rx tablets (off-patent generic). Observed clinical trial regimens ONLY — NO personal dosing advice: CARES (29527974) evaluated 40–80 mg/day; FAST (33181081) 80–120 mg/day; STOP Gout (35434725) titrated 40–120 mg/day toward serum urate <6 mg/dL with initial flare prophylaxis; FEATHER (30177485) used stepwise 10→20→40 mg/day titration. In severe renal impairment (CrCl 15–29 mL/min), FDA labeling caps recommended dosing at 40 mg/day.",
  "safety_fr": "Contre-indication absolue : azathioprine ou mercaptopurine (myélosuppression sévère/fatale via blocage XO). Avertissement encadré FDA : surmortalité CV (HR 1,34) et globale (HR 1,22) vs allopurinol dans CARES (29527974), non retrouvée dans FAST (33181081). Risques : poussées de goutte initiales, élévation des transaminases, rares insuffisances hépatiques et événements thromboemboliques CV. Suivi biologique : uricémie, bilan hépatique (ALAT/ASAT), créatinine/DFGe et surveillance CV (plus K+, HbA1c, lipides selon comorbidités).",
  "safety_en": "Strict contraindication: azathioprine or mercaptopurine (life-threatening myelosuppression via XO blockade). FDA Boxed Warning: excess CV death (HR 1.34) and all-cause death (HR 1.22) vs allopurinol in CARES (29527974), not replicated in FAST (33181081). Risks: acute gout flares at initiation, transaminase elevations, rare hepatic failure, and CV thromboembolic events. Lab monitoring: serum urate, LFTs (ALT/AST), creatinine/eGFR, and CV symptom surveillance (plus K+, HbA1c, lipids per comorbidities).",
  "human_evidence_fr": "Aucun ECR de longévité chez l’adulte sain. Dans la goutte : CARES (n=6 190 ; 29527974) est non inférieur sur MACE (HR 1,03) mais montre plus de décès CV (HR 1,34 ; IC95% 1,03–1,73) et totaux (HR 1,22 ; 1,01–1,47), avec 56,6 % d’arrêt. FAST (n=6 128 ; 33181081) est non inférieur sur MACE (HR 0,85 ; 0,70–1,03) sans surmortalité (7,2 % vs 8,6 %). STOP Gout (n=940 ; 35434725) confirme ~80 % de cible atteinte pour les deux agents. Une méta-analyse IPD 2026 (n=19 090 ; 42629330) montre un HR CV/mortalité temps-dépendant neutre après 48 mois. Dans l’hyperuricémie asymptomatique : FEATHER (n=443 ; 30177485) est négatif sur le DFGe (p=0,1) ; FREED (n=1 070 ; 30844048) réduit un composite (HR 0,75 ; p=0,017) tiré par le rein, avec courbe en J si uricémie ≤5 mg/dL (34605897). Une émulation 2026 (n=3 232 ; 43147953) est nulle (rein HR 1,07 ; décès HR 1,00 ; MACE HR 1,03).",
  "human_evidence_en": "No longevity RCT exists in normouricemic healthy adults. In gout: CARES (n=6,190; 29527974) met MACE non-inferiority (HR 1.03) but showed higher CV death (HR 1.34, 95% CI 1.03–1.73) and all-cause death (HR 1.22, 1.01–1.47) amid 56.6% discontinuation. FAST (n=6,128; 33181081) was non-inferior for MACE (HR 0.85, 0.70–1.03) with no excess deaths (7.2% vs 8.6%). STOP Gout (n=940; 35434725) showed ~80% urate target attainment for both drugs. A 2026 IPD meta-analysis (n=19,090; 42629330) found time-varying CV/mortality HRs converging to null after 48 months. In asymptomatic hyperuricemia: FEATHER (n=443; 30177485) was null on eGFR slope (p=0.1); FREED (n=1,070; 30844048) lowered a composite endpoint (HR 0.75, p=0.017) driven by renal impairment, while post-hoc analysis (34605897) showed a J-shaped excess risk below 5 mg/dL. A 2026 target trial emulation (n=3,232; 43147953) was null (kidney HR 1.07; death HR 1.00; MACE HR 1.03).",
  "pk_liver_fr": "Métabolisme hépatique extensif par conjugaison UGT (UGT1A1, 1A3, 1A9, 2B7) et oxydation CYP (CYP1A2, 2C8, 2C9) et non-CYP. Élimination équilibrée : ~49 % urinaire et ~45 % fécale (métabolites et forme inchangée). Insuffisance hépatique légère à modérée (Child-Pugh A ou B) : aucun ajustement requis selon la FDA. Insuffisance sévère (Child-Pugh C) : non étudiée, prudence et suivi des transaminases recommandés (rares cas post-commercialisation d’insuffisance hépatique, parfois fatale).",
  "pk_liver_en": "Extensive hepatic metabolism via UGT glucuronidation (UGT1A1, 1A3, 1A9, 2B7) and oxidation by CYP1A2, CYP2C8, CYP2C9, and non-CYP enzymes. Balanced excretion: ~49% urinary and ~45% fecal (metabolites and unchanged drug). Mild-to-moderate hepatic impairment (Child-Pugh A or B): no dose adjustment needed per FDA labeling. Severe hepatic impairment (Child-Pugh C): unstudied; exercise caution and monitor LFTs (rare postmarketing hepatic failure, sometimes fatal).",
  "pmids": [
    "29527974",
    "33181081",
    "30844048",
    "30177485",
    "35434725",
    "34605897",
    "42629330",
    "43147953"
  ],
  "refs": [
    {
      "label": "CARES Trial — NEJM 2018 (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29527974/"
    },
    {
      "label": "FAST Trial — Lancet 2020 (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33181081/"
    },
    {
      "label": "FREED Trial — Eur Heart J 2019 (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30844048/"
    },
    {
      "label": "FEATHER Trial — AJKD 2018 (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30177485/"
    },
    {
      "label": "DailyMed — Febuxostat (Uloric) FDA Label",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=423c4a22-263a-48ad-8707-c1eeff18413b"
    },
    {
      "label": "EMA — Adenuric (Febuxostat) EPAR",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/adenuric"
    }
  ]
}
```