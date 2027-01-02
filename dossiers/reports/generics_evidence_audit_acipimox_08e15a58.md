<!-- task_key=generics_evidence_audit:acipimox | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Clinical Evidence Audit: Acipimox (Rx-Only, Off-Label Longevity Review)

> **Scope:** Doctor-discussion summary only. Acipimox is prescription-only and **not FDA-approved** in the US. It has **no approved indication** for longevity, aging, or sarcopenia. Nothing here is personal dosing or self-medication advice.

### 1. Verdict: TIER_3 (Weak / Mixed Translational Evidence)

Acipimox (5-methylpyrazine-2-carboxylic acid 4-oxide; *Olbetam*) is a nicotinic acid analog inhibiting adipose lipolysis and acting experimentally as an NAD+ precursor. Two small 2-week human studies showed *ex vivo* skeletal-muscle mitochondrial signals, yet the most direct geroscience pilot in probable sarcopenia (2025) failed to raise muscle NAD+ or improve function, vascular RCTs were negative, and no longevity or cardiovascular-outcome RCTs exist.

### 2. Regulatory & Off-Label Status

- **EU/UK (EMA 2013 Art. 31 referral; UK SmPC):** Post-HPS2-THRIVE, EMA restricted acipimox to second-line/adjunct therapy for **Fredrickson type IV** (hypertriglyceridaemia) and **type IIb** (combined hyperlipoproteinaemia) after inadequate response to diet and statins/fibrates. Efficacy in preventing heart disease is **not established**.
- **United States:** Not FDA-approved or marketed.
- **Longevity / Sarcopenia:** Strictly off-label and investigational.

### 3. Human Clinical Trials & Observational Evidence

| Study (PMID) | Design / Population | Observed Regimen | Key Outcomes |
| :--- | :--- | :--- | :--- |
| **Geroscience 2025** (40100528; ISRCTN87404878) | Before/after pilot; n=11 (mean 78.9 y; walk 0.69 m/s) | 250 mg PO BID/TID (by CrCl) + aspirin 75 mg/d, 4 wk (biopsy/MRS at 3 wk) | **Negative primary:** muscle NAD+ median −0.003 µmol/g (P=0.26). PCr recovery & function unchanged. 19 non-serious AEs; 95% adherence. |
| **Transl Exerc Biomed 2024** (39703532) | DB RCT; n=18 sedentary males (65–75 y; 8 drug, 10 PLA) | 250 mg PO TID, 2 wk | Lower RER (p<0.05); Bayesian rise in respiration (pd 85.2–95.9%) & citrate synthase (95.1%). **No change** in aerobic/anaerobic capacity, glucose handling, or protein synthesis. |
| **Diabetes 2015** (25352640) | Crossover RCT; n=21 T2D (57.7 y; BMI 33.4) | 250 mg PO TID, 2 wk | Higher *ex vivo* respiration & mitonuclear imbalance, **but** NEFA rebound (759→1,135 µmol/L, P<0.01), higher muscle lipid, **lower insulin sensitivity**. |
| **Obesity 2019** (31571412) | DB crossover RCT; n=35 (18 MetS, 17 controls) | 250 mg PO q6h, 7 d | FFA normalized in MetS (P=0.01). **No FMD gain** (MetS P=0.42; controls P=0.16); lipids/inflammation unchanged. |
| **Sullivan 2025** (39888728) | Post hoc pooled RCTs; n=16 acipimox arm | 250 mg PO q6h, 7 d | Pooled FFA fell (0.604→0.491 mmol/L, P=0.036); **no gain** in insulin-mediated microvascular dilation or insulin sensitivity. |
| **Wolf 2016** (27118107) | Acute crossover; n=8 T2D (HbA1c 7.29%) | Single-day vs PLA (6 h MRI/MRS) | FFA −69%, MYCL −39% (p<0.001), **LVEF −13±8% (p=0.025)**; cardiac index −16±15% (p=0.063). |
| **Lipids Health Dis 2026** (41495770) | Retrospective PSM cohort (596 AMI+TG≥1.7 pairs) | Statin + acipimox vs statin alone | 1-yr MACCE aHR 0.68 (0.51–0.90), NACE aHR 0.64 (0.48–0.84); **no mortality difference**. Non-causal. |

Older lipid RCTs were modest: Dean 1992 (PMID 1511566; n=48 T2D, 12 wk) lowered TG 19% and TC 6% without LDL/HDL change; Hoogerbrugge 1998 (PMID 9651568; n=18 on simvastatin) cut Lp(a) 8% (P<0.05), HDL +15% only if TG>4 mmol/L (n=8).

### 4. Pharmacokinetics, Safety & Lab Monitoring

- **PK (PMID 7028536; UK SmPC):** Rapid, near-complete oral absorption (Tmax ≤2 h), food-independent, no protein binding, minimal metabolism, t1/2 ~2 h, ~90% excreted unchanged in urine (24 h). Reduce frequency/dose if CrCl 30–60 mL/min.
- **Contraindications (UK SmPC):** Hypersensitivity, active peptic ulceration, **CrCl <30 mL/min**; avoid in **pregnancy and breast-feeding**.
- **AEs & Interactions:** Very common flushing, headache, dyspepsia; common abdominal pain, urticaria, asthenia; uncommon myalgia/myositis, anaphylactoid reaction. **Myopathy/rhabdomyolysis caution** with statins/fibrates (niacin class risk). Rare **severe DILI** reported with acipimox + telmisartan (PMID 40898477, 2025).
- **Monitoring (physician-supervised):** Lipids, eGFR/creatinine, and AST/ALT (SmPC), plus fasting glucose/HbA1c (NEFA rebound/IR concern) and CK if muscle symptoms occur.

### 5. Conclusion

Two-week mitochondrial shifts have **not** translated to muscle NAD+ elevation, physical function, vascular benefit, or hard clinical outcomes. Verdict: **TIER_3** — await larger, longer placebo-controlled geroscience RCTs rather than off-label prescribing.

```json
{
  "id": "acipimox",
  "tier": 3,
  "category": "muscle",
  "rx": true,
  "name_fr": "Acipimox",
  "name_en": "Acipimox",
  "subtitle_fr": "Analogue de l'acide nicotinique (Rx) — précurseur NAD+ et antilipolytique",
  "subtitle_en": "Nicotinic acid analog (Rx) — NAD+ precursor & antilipolytic agent",
  "verdict_fr": "Preuves faibles/mixtes (Tier 3) — usage longévité hors AMM non étayé.",
  "verdict_en": "Weak/mixed evidence (Tier 3) — off-label longevity use unsupported.",
  "profile_fr": "Dérivé synthétique de l'acide nicotinique (5-méthylpyrazine-2-carboxylate 4-oxyde) agissant comme inhibiteur de la lipolyse et précurseur potentiel du NAD+. Autorisé sur ordonnance dans plusieurs pays européens (Olbetam 250 mg) après réévaluation EMA (2013, art. 31) uniquement en traitement de 2e intention ou adjuvant des hyperlipoprotéinémies de Fredrickson type IV et IIb (réponse insuffisante aux statines/fibrates). Non approuvé par la FDA aux États-Unis. Aucune indication de longévité, de sarcopénie ou de prévention cardiovasculaire primaire.",
  "profile_en": "Synthetic nicotinic acid derivative (5-methylpyrazine-2-carboxylic acid 4-oxide) acting as a lipolysis inhibitor and putative NAD+ precursor. Prescription-approved in parts of Europe (Olbetam 250 mg) following the 2013 EMA Article 31 referral strictly as second-line or adjunct therapy for Fredrickson type IV and IIb hyperlipoproteinaemia after inadequate statin/fibrate response. Not FDA-approved in the United States. Holds no regulatory indication for longevity, sarcopenia, or primary cardiovascular prevention.",
  "dose_form_fr": "Réservé à la discussion médicale (aucun conseil de posologie personnelle). Forme autorisée (RCP Royaume-Uni) : gélule orale 250 mg. Schémas observés dans les essais cliniques publiés : 250 mg par voie orale 3 fois/jour pendant 2 semaines (diabète de type 2 ; hommes âgés sédentaires), 250 mg toutes les 6 h pendant 7 jours (syndrome métabolique), ou 250 mg 2 à 3 fois/jour selon la clairance de la créatinine + aspirine 75 mg/jour (anti-flush) pendant 4 semaines (sarcopénie probable). L'usage géroscience reste strictement hors AMM.",
  "dose_form_en": "For physician discussion only (no personal dosing advice). Licensed form (UK SmPC): oral 250 mg capsule. Regimens observed in published clinical trials: 250 mg orally three times daily for 2 weeks (T2D; sedentary older males), 250 mg every 6 h for 7 days (metabolic syndrome), or 250 mg twice or thrice daily adjusted for creatinine clearance plus aspirin 75 mg/day (anti-flushing) for 4 weeks (probable sarcopenia). In longevity or sarcopenia, use remains strictly off-label and investigational.",
  "safety_fr": "Contre-indications RCP : hypersensibilité, ulcère gastroduodénal évolutif, insuffisance rénale sévère (ClCr < 30 mL/min) ; non recommandé pendant la grossesse et l'allaitement. Effets très fréquents : bouffées vasomotrices (flush), céphalées, dyspepsie ; peu fréquents : myalgies, myosites, réaction anaphylactoïde. Précautions : risque accru de toxicité musculaire (myopathie/rhabdomyolyse) avec statines ou fibrates (analogie niacine). Effets rapportés en essais : rebond des AGL et baisse de sensibilité à l'insuline à 2 sem. (T2D), baisse aiguë de la FEVG (-13 %, n=8), rare hépatotoxicité sévère (DILI) sous acipimox + telmisartan (cas 2025). Suivi biologique : lipides, DFGe/créatinine, bilan hépatique (ASAT/ALAT), glycémie/HbA1c, CK si symptôme musculaire.",
  "safety_en": "SmPC contraindications: hypersensitivity, peptic ulceration, severe renal impairment (CrCl < 30 mL/min); avoid in pregnancy and breast-feeding. Very common AEs: flushing, headache, dyspepsia; uncommon: myalgia, myositis, anaphylactoid reaction. Warnings: increased risk of muscle toxicity (myopathy/rhabdomyolysis) with statins or fibrates (niacin class risk). Trial signals: NEFA rebound with worsened insulin sensitivity at 2 wk (T2D), acute LVEF reduction (-13%, n=8), and a 2025 severe DILI case report with telmisartan co-administration. Physician-monitored labs: lipids, eGFR/creatinine, LFTs (AST/ALT), fasting glucose/HbA1c, and CK if myalgias occur.",
  "human_evidence_fr": "Aucun essai randomisé (ECR) de longévité ni d'événements cardiovasculaires majeurs. Deux ECR courts (2 sem., 250 mg × 3/j) suggèrent un signal mitochondrial musculaire : T2D croisé (n=21, 2015) avec respiration ex vivo accrue mais rebond des AGL (759→1 135 µmol/L, P<0,01) et insulinorésistance ; hommes âgés sédentaires (n=18, 2024) avec hausse bayésienne de la respiration et citrate synthase, sans gain aérobie ni glycémique. Mais l'étude pilote sarcopénie probable (n=11, 78,9 ans, 4 sem., 2025) est négative sur le NAD+ musculaire (p=0,26), la PCr et la fonction physique. Essai FMD négatif (n=35, 2019). Cohorte rétrospective post-IDM (596 paires, 2026) : MACCE aHR 0,68, mortalité inchangée (non causal).",
  "human_evidence_en": "No longevity or hard cardiovascular-outcome RCTs exist. Two 2-week RCTs (250 mg TID) reported muscle mitochondrial shifts: T2D crossover (n=21, 2015) showed higher ex vivo respiration but NEFA rebound (759→1,135 µmol/L, P<0.01) and lower insulin sensitivity; sedentary older males (n=18, 2024) showed Bayesian gains in respiration and citrate synthase without aerobic or glycemic change. However, the 2025 probable-sarcopenia pilot (n=11, mean age 78.9 y, 4 wk) was negative for muscle NAD+ (p=0.26), PCr recovery, and physical function. Endothelial FMD RCT was negative (n=35, 2019). A 2026 retrospective AMI cohort (596 matched pairs) showed lower 1-yr MACCE (aHR 0.68) with no mortality difference (non-causal).",
  "pk_liver_fr": "Absorption orale rapide et quasi complète (Tmax ≤ 2 h), non affectée par l'alimentation. Demi-vie d'élimination courte (~2 h). Aucune liaison aux protéines plasmatiques et métabolisme hépatique minimal. Élimination rénale presque intégrale (~90 % sous forme inchangée en 24 h), imposant une adaptation/espacement en cas de ClCr 30–60 mL/min et contre-indication si ClCr < 30 mL/min. Faible hépatotoxicité attendue par rapport à la niacine, mais un cas de DILI sévère a été rapporté en 2025 lors de la co-administration acipimox + telmisartan (surveillance hépatique recommandée).",
  "pk_liver_en": "Rapid, nearly complete oral absorption (Tmax ≤ 2 h), unaffected by food. Short plasma elimination half-life (~2 h). No plasma protein binding and minimal hepatic metabolism. Eliminated almost entirely unchanged in urine (~90% within 24 h), requiring reduced frequency/dose when CrCl is 30–60 mL/min and contraindication below 30 mL/min. Lower hepatotoxic burden than high-dose niacin, yet a 2025 case report described severe DILI during acipimox plus telmisartan co-administration, supporting baseline and periodic liver-enzyme monitoring.",
  "pmids": [
    "40100528",
    "39703532",
    "25352640",
    "31571412",
    "41495770",
    "27118107",
    "40898477",
    "7028536"
  ],
  "refs": [
    {
      "label": "Olbetam 250 mg Capsules — UK SmPC (emc)",
      "url": "https://www.medicines.org.uk/emc/product/1357/smpc"
    },
    {
      "label": "Geroscience 2025 — Sarcopenia Pilot (PMID 40100528)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40100528/"
    },
    {
      "label": "Diabetes 2015 — Muscle Mitochondria RCT (PMID 25352640)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25352640/"
    },
    {
      "label": "Transl Exerc Biomed 2024 — Older Males RCT (PMID 39703532)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39703532/"
    },
    {
      "label": "Lipids Health Dis 2026 — AMI Cohort (PMID 41495770)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41495770/"
    },
    {
      "label": "Medicine 2025 — DILI Case Report (PMID 40898477)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40898477/"
    }
  ]
}
```