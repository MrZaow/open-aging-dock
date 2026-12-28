<!-- task_key=generics_evidence_audit:allopurinol | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

## Verdict: TIER_4 (Unfavorable for Off-Label Longevity Use)

Allopurinol is an off-patent purine-analog xanthine oxidase (XO) inhibitor indicated for symptomatic gout and tumor lysis syndrome. For **longevity, cardioprotection, renoprotection, or healthy aging**, definitive RCTs on hard endpoints are **neutral**, and rare life-threatening severe cutaneous adverse reactions (SCARs) make the risk/benefit **unfavorable in healthy adults** or asymptomatic hyperuricemia. Educational **doctor-discussion summary only**—never personal dosing advice or self-medication.

## 1. Landmark Human RCTs & Hard Endpoints

| Trial | Population & Design | Regimen Studied (FYI) | Key Outcomes | Takeaway |
|---|---|---|---|---|
| **ALL-HEART** (`PMID 36216006`, *Lancet* 2022) | n=5,721, ≥60 y, IHD, **no gout**; PROBE, 4.8 y | Up to 600 mg/d (300 mg/d mod CKD) vs usual care | MACE 11.0% vs 11.3% (HR 1.04, 0.89–1.21, p=0.65); death 10.1% vs 10.6% (HR 1.02, p=0.77) | **Neutral.** 57.4% withdrawal; refutes routine CV repurposing. |
| **CKD-FIX** (`PMID 32579811`, *NEJM* 2020) | n=369 (363 analyzed), CKD 3–4, **no gout**; 104 wk | 100–300 mg/d vs placebo | eGFR slope −3.33 vs −3.23 mL/min/1.73 m²/y (p=0.85) | **Neutral.** Stopped early; no renoprotection. |
| **PERL** (`PMID 32579810`, *NEJM* 2020) | n=530, T1DM + DKD; 3 y + 2-mo washout | Allopurinol vs placebo (urate 6.1→3.9 mg/dL) | Iohexol GFR diff 0.001 (−1.9 to 1.9, p=0.99); albuminuria +40% (0–80%) | **Neutral** despite sustained urate lowering. |
| **FAST** (`PMID 33181081`, *Lancet* 2020) | n=6,128, ≥60 y, gout + CV risk; open-label | Urate <6 mg/dL vs febuxostat 80–120 mg/d | On-treatment MACE (feb vs allo): HR 0.85 (0.70–1.03); deaths 7.2% vs 8.6% | Active-comparator safety only; no placebo longevity proof. |
| **CARES** (`PMID 29527974`, *NEJM* 2018) | n=6,190, gout + CVD; DB vs febuxostat, 32 mo | Allopurinol vs febuxostat | MACE HR 1.03; febuxostat higher death (HR 1.22) & CV death (HR 1.34) | High attrition (56.6% stopped; 45% lost); conflicts with FAST. |
| **NAFLD RCT** (`PMID 43223568`, *Br J Clin Pharmacol* 2026) | n=154 NAFLD; DB-RCT, 12 wk | 300 mg/d vs placebo + lifestyle | AST (β=−3.86, p=0.006) & FIB-4 (β=−0.16, p=0.005); **no ALT/steatosis/hsCRP/lipid change** | Surrogate-only (AST-driven FIB-4). |

### Meta-Analyses & Surrogate Trials
- **Pre-ALL-HEART meta-analysis** (`PMID 34855873`, *PLoS One* 2021; 26 RCTs) reported lower composite CV risk (RR 0.65) and MI (RR 0.47) in hyperuricemia without severe CKD (no CV death reduction, low-to-moderate quality)—subsequently refuted by ALL-HEART.
- **Observational data are fragile:** a 2021 gout mortality meta-analysis (`PMID 32286732`) was non-significant (aHR 0.80, 0.60–1.05). A 2026 gout MI meta-analysis (`PMID 42912780`, 4 cohorts) lost significance in leave-one-out, active-comparator (HR 1.04), and Hartung-Knapp checks. A 2026 target-trial emulation (`PMID 42535787`, 7,555 pairs) found comparable MACE vs febuxostat (HR 1.027) and lower all-cause mortality with allopurinol.
- **Small surrogate RCTs**—angina (`PMID 20542554`, n=65, 600 mg/d: +43 s to ST depression) and T2DM LVH (`PMID 23994420`, n=66, 600 mg/d: −2.65 g LVM)—did not translate to hard CV benefits. Marfan aortopathy (`PMID 42752801`, EMA orphan status; `PMID 42825862`) remains investigational.

## 2. PK, Renal/Hepatic Handling & Major DDIs
- **PK:** Oral absorption ~80–90%; Tmax ~1.5 h (parent) / ~4.5 h (oxypurinol). Parent t1/2 1–2 h; metabolized via XO and aldehyde oxidase (minimal CYP) to active **oxypurinol** (t1/2 ~15–30 h).
- **Renal elimination:** Oxypurinol clears predominantly renally and accumulates in CKD, requiring strict caps (FDA label: 200 mg/d at CrCl 10–20 mL/min; ≤100 mg/d at CrCl <10 mL/min).
- **Major DDIs:** **Azathioprine/6-MP** (fatal myelosuppression; cut thiopurine to ~25–33% with intensive CBC), **didanosine** (~2× exposure), **warfarin** (INR), **theophylline**, **ampicillin/amoxicillin** (rash), and **thiazides** (SCAR risk in CKD).

## 3. Off-Label Status, Safety & Monitoring
- **Off-label:** Longevity, CV/CKD prevention, and asymptomatic hyperuricemia are **not** approved indications (guidelines recommend against treating asymptomatic hyperuricemia).
- **SCARs & PGx:** Common trigger of SJS/TEN (20–30% mortality) and DRESS (1–10%; liver most affected; `PMID 43205841`, `PMID 43190523`). **CPIC** (`PMID 26094938`) advises avoiding allopurinol in **`HLA-B*58:01`** carriers and screening high-risk ancestries (Han Chinese, Thai, Korean, African American) and CKD ≥3.
- **Monitoring:** Physician-ordered eGFR/creatinine, urate, ALT/AST, CBC (thiopurines/DRESS), K+, blood pressure; stop immediately for rash, mucosal lesions, or fever.

```json
{
  "id": "allopurinol",
  "tier": 4,
  "category": "cardio",
  "rx": true,
  "name_fr": "Allopurinol",
  "name_en": "Allopurinol",
  "subtitle_fr": "Inhibiteur de la xanthine oxydase : essais CV et rénaux négatifs hors goutte, risque rare mais grave de SCAR",
  "subtitle_en": "Xanthine oxidase inhibitor: neutral CV and renal trials outside gout, with rare life-threatening SCAR risk",
  "verdict_fr": "Niveau 4 — Échec des grands essais de prévention et balance bénéfice/risque défavorable chez l'adulte sain. Synthèse informative destinée uniquement à la discussion avec un médecin : aucune automédication ni indication longévité autorisée. Bien que pilier peu coûteux de la goutte, l'allopurinol n'a réduit ni les événements cardiovasculaires majeurs ni la mortalité dans ALL-HEART (n=5 721), ni freiné le déclin rénal dans CKD-FIX ou PERL. En dehors d'une indication approuvée (goutte symptomatique, syndrome de lyse tumorale), le risque rare mais potentiellement fatal de réactions cutanées graves (SJS/TEN, DRESS, allèle HLA-B*58:01) et l'accumulation rénale de l'oxypurinol rendent son usage préventif hors AMM non justifié.",
  "verdict_en": "Tier 4 — Neutral hard-endpoint trials and unfavorable risk/benefit in healthy adults. Educational summary for physician discussion only; no self-medication or approved longevity indication. Although an inexpensive cornerstone for symptomatic gout, allopurinol failed to reduce MACE or all-cause mortality in ALL-HEART (n=5,721) and failed to slow kidney decline in CKD-FIX or PERL. Outside approved indications (gout, tumor lysis syndrome), rare but potentially fatal severe cutaneous adverse reactions (SJS/TEN, DRESS, HLA-B*58:01-linked) and renal oxypurinol accumulation argue against off-label preventive use in asymptomatic hyperuricemia or healthy aging.",
  "profile_fr": "Analogue purinique inhibant la xanthine oxydase (XO), l'allopurinol est converti en oxypurinol (métabolite actif) et abaisse l'acide urique tout en réduisant théoriquement les dérivés réactifs de l'oxygène produits par la XO. Cet effet antioxydant/endothélial et des signaux sur des critères intermédiaires (angine stable, masse ventriculaire gauche) ont motivé l'hypothèse d'un repositionnement cardiovasculaire et rénal. En pratique, l'enzyme XO contribue peu à la progression athéromateuse ou néphropathique globale hors goutte clinique. Les grands essais randomisés n'ont pas confirmé de gain sur les événements durs (MACE, mortalité, DFG), limitant l'intérêt géroscience aux pistes de niche (aortopathie de Marfan : désignation orpheline EMA, sans essai pivot de morbi-mortalité à ce stade).",
  "profile_en": "A purine-analog xanthine oxidase (XO) inhibitor converted to active oxypurinol, allopurinol lowers serum urate and theoretically blunts XO-derived reactive oxygen species. Early mechanistic and surrogate-endpoint signals (exercise ischemia in stable angina, left ventricular mass in T2DM) drove hypotheses for cardiovascular, renal, and healthy-aging repurposing. However, XO inhibition alone does not appear to meaningfully alter systemic atherosclerotic or nephropathic progression outside clinical gout. Large outcome RCTs failed to translate surrogate biology into fewer MACE, deaths, or slower GFR loss, confining translational interest to narrow investigational settings such as Marfan aortopathy (EMA orphan designation, awaiting definitive clinical outcome trials).",
  "dose_form_fr": "Protocoles étudiés dans les essais cliniques (à discuter avec un médecin uniquement, jamais en automédication) : comprimés oraux administrés dans des études contrôlées chez des patients suivis. ALL-HEART (cardiopathie ischémique sans goutte) : titration progressive jusqu'à 600 mg/j (ou 300 mg/j si insuffisance rénale modérée). CKD-FIX (MRC stades 3–4) : 100 à 300 mg/j selon la fonction rénale. Essai NAFLD 2026 : 300 mg/j pendant 12 semaines. FAST (goutte avec risque CV) : dose optimisée pour viser une uricémie < 6 mg/dL (0,357 mmol/L). Essais pilotes d'angine/HVG : 600 mg/j. En clinique, la posologie est toujours individualisée par le médecin selon le DFGe, le risque HLA-B*58:01 et la tolérance.",
  "dose_form_en": "Regimens studied in published clinical trials (for physician discussion only; never personal dosing or self-medication): oral tablets evaluated under supervised protocols. ALL-HEART (ischemic heart disease without gout): up-titration to 600 mg/day (300 mg/day with moderate baseline renal impairment). CKD-FIX (stage 3–4 CKD): 100 to 300 mg/day. 2026 NAFLD RCT: 300 mg once daily for 12 weeks. FAST (gout with CV risk): dose optimized toward serum urate <6 mg/dL (0.357 mmol/L). Small angina/LVH surrogate RCTs: 600 mg/day. In approved care, any initiation or titration requires physician oversight based on kidney function, ancestry/HLA-B*58:01 screening, and tolerability.",
  "safety_fr": "Usage hors AMM pour le vieillissement, la longévité, la cardioprotection ou l'hyperuricémie asymptomatique (déconseillé par l'ACR 2020). Risque majeur : réactions cutanées sévères (SCAR) rares mais potentiellement mortelles — SJS/TEN (mortalité 20–30 %) et syndrome DRESS (1–10 %) — fortement liées à l'allèle HLA-B*58:01 (dépistage CPIC/ACR recommandé chez les populations à risque : origines Han chinoise, thaïlandaise, coréenne, afro-américaine, et si MRC ≥ 3). Contre-indications/alertes : portage HLA-B*58:01, antécédent d'hypersensibilité, association non ajustée à l'azathioprine/6-MP (myélotoxicité fatale). Surveillance médicale requise : DFGe/créatinine, uricémie, bilan hépatique (ALAT/ASAT), NFS (en cas de thiopurine ou DRESS), K+ et tension artérielle, et arrêt immédiat devant toute éruption ou fièvre.",
  "safety_en": "Off-label for longevity, aging prevention, cardioprotection, or asymptomatic hyperuricemia (explicitly advised against by ACR guidelines). Principal hazard: rare but life-threatening severe cutaneous adverse reactions (SCARs)—SJS/TEN (20–30% mortality) and DRESS (1–10%)—strongly tied to HLA-B*58:01 (CPIC/ACR recommend pre-treatment screening in higher-risk ancestries including Han Chinese, Thai, Korean, and African American patients, and avoiding if positive). Contraindications/warnings: prior hypersensitivity, HLA-B*58:01 positivity, and unadjusted azathioprine/6-MP (potentially fatal pancytopenia). Required clinical/lab monitoring: eGFR/creatinine, serum urate, liver enzymes (ALT/AST), CBC (especially with thiopurines or suspected DRESS), K+, blood pressure, and immediate cessation for rash or fever.",
  "human_evidence_fr": "Les grands essais hors goutte sont négatifs. ALL-HEART (Lancet 2022, n=5 721, ≥ 60 ans, coronaropathie sans goutte, 4,8 ans) : MACE inchangé (11,0 % vs 11,3 % ; HR 1,04 [0,89–1,21], p=0,65) et mortalité totale neutre (HR 1,02 [0,87–1,20], p=0,77), avec 57,4 % d'arrêts. CKD-FIX (NEJM 2020, n=363 analysés, MRC 3–4) : déclin du DFGe inchangé (−3,33 vs −3,23 mL/min/1,73 m²/an, p=0,85). PERL (NEJM 2020, n=530, diabète type 1) : DFG à l'iohexol identique (diff. 0,001, p=0,99) et albuminurie +40 % (0–80 %). Dans la goutte, FAST (Lancet 2020, n=6 128) conclut à la non-infériorité CV du fébuxostat vs allopurinol (HR 0,85 [0,70–1,03]) sans surmortalité, contredisant CARES (NEJM 2018, n=6 190 ; arrêts élevés). En 2026, un essai NAFLD (n=154, 12 sem.) baisse l'ASAT/FIB-4 sans modifier ALAT, stéatose ni hsCRP.",
  "human_evidence_en": "Definitive non-gout RCTs are negative on hard outcomes. ALL-HEART (Lancet 2022, n=5,721, age ≥60 with ischemic heart disease, no gout; mean 4.8 y): no reduction in MACE (11.0% vs 11.3%; HR 1.04 [0.89–1.21], p=0.65) or all-cause mortality (HR 1.02 [0.87–1.20], p=0.77), with 57.4% withdrawal from allopurinol. CKD-FIX (NEJM 2020, n=363 analyzed, stage 3–4 CKD): no slowing of eGFR decline (−3.33 vs −3.23 mL/min/1.73 m²/y, p=0.85). PERL (NEJM 2020, n=530, T1DM/DKD): zero difference in iohexol GFR (0.001 mL/min/1.73 m², p=0.99), with 40% higher post-washout albuminuria (95% CI 0–80%). In gout, FAST (Lancet 2020, n=6,128) showed febuxostat non-inferior to allopurinol (HR 0.85 [0.70–1.03]) with no excess mortality, contrasting with CARES (NEJM 2018, n=6,190; high attrition). A 2026 NAFLD RCT (n=154, 12 wk) lowered AST/FIB-4 only, with no ALT, steatosis, lipid, or hsCRP gain.",
  "pk_liver_fr": "Absorption orale rapide (~80–90 %), Tmax ~1,5 h (oxypurinol ~4,5 h). Demi-vie courte de l'allopurinol (1–2 h), métabolisé par la xanthine oxydase et l'aldéhyde oxydase hépatiques (faible implication CYP) en oxypurinol actif (t1/2 ~15–30 h), permettant une prise quotidienne. Élimination surtout rénale : forte accumulation en MRC imposant une réduction de dose (200 mg/j si ClCr 10–20 mL/min ; ≤ 100 mg/j si ClCr < 10 mL/min selon la FDA). Hépatotoxicité directe rare, mais le foie est le premier organe atteint dans le DRESS. Interactions majeures : azathioprine/6-MP (dose réduite à ~25–33 %, NFS stricte), didanosine (exposition doublée), warfarine (INR), théophylline, ampicilline/amoxicilline (rash) et thiazidiques (risque accru de SCAR).",
  "pk_liver_en": "Rapid oral absorption (~80–90%); Tmax ~1.5 h for allopurinol and ~4.5 h for oxypurinol. Parent drug half-life is 1–2 h, metabolized mainly via hepatic xanthine oxidase and aldehyde oxidase (minimal CYP burden) to active oxypurinol (t1/2 ~15–30 h), enabling once-daily dosing. Elimination is predominantly renal; oxypurinol accumulates markedly in CKD, requiring dose reduction (200 mg/day at CrCl 10–20 mL/min; ≤100 mg/day at CrCl <10 mL/min per FDA label). Direct hepatotoxicity is uncommon, though liver injury is the most frequent visceral feature of DRESS. Major DDIs: azathioprine/6-MP (reduce thiopurine to ~25–33% with frequent CBC), didanosine (~2× exposure), warfarin (monitor INR), theophylline (reduced clearance), ampicillin/amoxicillin (rash), and thiazides (heightened SCAR risk in CKD).",
  "pmids": [
    "36216006",
    "32579810",
    "32579811",
    "33181081",
    "29527974",
    "26094938",
    "43205841",
    "43223568"
  ],
  "refs": [
    {
      "label": "ALL-HEART RCT — Mackenzie et al., Lancet 2022 (PMID 36216006)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36216006/"
    },
    {
      "label": "PERL RCT (T1DM/DKD) — Doria et al., NEJM 2020 (PMID 32579810)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32579810/"
    },
    {
      "label": "CKD-FIX RCT (CKD 3–4) — Badve et al., NEJM 2020 (PMID 32579811)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32579811/"
    },
    {
      "label": "FAST Trial — Mackenzie et al., Lancet 2020 (PMID 33181081)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33181081/"
    },
    {
      "label": "CARES Trial — White et al., NEJM 2018 (PMID 29527974)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29527974/"
    },
    {
      "label": "CPIC HLA-B*58:01 Guideline Update (PMID 26094938)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26094938/"
    }
  ]
}
```