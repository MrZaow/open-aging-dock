<!-- task_key=generics_evidence_audit:cilostazol | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Cilostazol — Evidence Audit (Rx-Only, Doctor-Discussion Summary)

**Verdict:** TIER_3 — Targeted vascular efficacy; **unproven for healthy longevity**, with strict PDE-3 cardiac contraindications and regional generalizability limits. For **physician discussion only** (no personal dosing advice).

## 1. Landmark Human RCTs & Meta-Analyses
- **Stroke & cSVD (Int J Stroke 2026, PMID 43099291):** 34 RCTs (n=16,740): lower ischemic stroke (OR 0.75, 0.65–0.87), hemorrhagic stroke (OR 0.46, 0.33–0.66), all stroke (OR 0.68, 0.59–0.77), MACE (OR 0.71, 0.61–0.82), dependency (OR 0.86, 0.73–0.99), and depression (OR 0.33, 0.20–0.53). Strongest in chronic/≥40% lacunar trials (attenuated after comparator adjustment); cognitive data were sparse/inconsistent without clear benefit. Headache, palpitations, diarrhea, dizziness, and tachycardia/arrhythmia increased.
- **CSPS.com (Lancet Neurol 2019, PMID 31122494):** Open-label Japanese RCT (n=1,879 ITT, stopped early vs 4,000; median 1.4 yr). Cilostazol + aspirin/clopidogrel cut ischemic stroke vs monotherapy (2.2%/yr vs 4.5%/yr; HR 0.49, 0.31–0.76, p=0.0010); severe bleeding was similar (0.6% vs 0.9%/yr; HR 0.66, p=0.35).
- **CSPS 2 (Lancet Neurol 2010, PMID 20833591):** Double-blind Japanese RCT (n=2,672; mean 29 mo). First stroke: 2.76%/yr vs 3.71%/yr aspirin (HR 0.743, 0.564–0.981, p=0.0357); hemorrhage: 0.77%/yr vs 1.78%/yr (HR 0.458, 0.296–0.711, p=0.0004).
- **LACI-2 (JAMA Neurol 2023, PMID 37222252):** UK phase 2 lacunar stroke RCT (n=363; 12 mo). Alone: composite missed (aHR 0.77, 0.57–1.05, p=0.10), dependence lower (aHR 0.31, 0.14–0.72, p=0.006). With ISMN (n=153): composite aHR 0.58 (0.36–0.92), dependence aOR 0.14 (0.03–0.59), cognitive impairment aOR 0.44 (0.23–0.85); phase 3 pending.
- **COMCID (JAMA Netw Open 2023, PMID 38048134):** Phase 2 MCI RCT (n=159, mean age 75.6 yr, 96 wk). **Primary endpoint failed:** MMSE −1.8 (SE 0.4) vs −1.3 (0.4) placebo (NS); 1 possibly related subdural hematoma.
- **PAD / Claudication:** Cochrane 2021 (PMID 34192807; 16 RCTs, n=3,972, 6–26 wk): ICD +26.49 m (low certainty), ACD +39.57 m (very low), headache OR 2.83 (moderate), suspected publication bias, insufficient CV/amputation data. 2026 Bayesian NMA (PLoS One, PMID 43138266; 14 RCTs, n=3,494): MWD +69.5 m (95% CrI 39.5–103.2; moderate), PFWD +30.6 m (low).
- **Generic vs Brand (BMJ Open 2026, PMID 43243301):** Japan MID-NET (n=5,010): no excess recurrent stroke (SMRW HR 0.87, 0.69–1.10) or hospitalized bleeding (HR 0.68, 0.46–0.99).
- **Healthy Aging:** No RCTs assess lifespan, healthspan, or mortality in healthy adults.

## 2. Observed Trial Regimens (Descriptive Only)
Trials used oral tablets at **100 mg BID** (CSPS 2, CSPS.com, LACI-2), **50 mg BID** (COMCID), or **100–300 mg/day** (PAD reviews), taken fasting per label (≥30 min before or 2 h after meals). Not prescribing guidance.

## 3. PK, Interactions & Monitoring
- **PK:** t½ ~11–13 h; 95–98% protein-bound; hepatic **CYP3A4** (major) and **CYP2C19** (minor) to active metabolites (3,4-dehydro: 4–7× more potent antiplatelet); excretion ~74% urine / ~20% feces. High-fat meals boost Cmax up to ~90%.
- **Interactions / Organ Limits:** CYP3A4 (ketoconazole, erythromycin, diltiazem) or CYP2C19 inhibitors (omeprazole, fluconazole, ticlopidine) raise exposure; FDA labels note clinician-managed reduction from 100 mg to 50 mg BID. Caution if CrCl <25 mL/min; moderate–severe hepatic impairment and dialysis are unstudied.
- **Monitoring (Clinician Discussion):** CBC/platelets (rare thrombocytopenia/leukopenia/agranulocytosis), eGFR/CrCl, LFTs, resting HR/ECG, heart-failure screening, bleeding watch, plus vascular labs (lipids, HbA1c, BP).

## 4. Contraindications & Off-Label Status
- **FDA Boxed Warning:** Contraindicated in **heart failure of any severity** (PDE-3 class mortality risk), active bleeding/hemostatic disorders, and hypersensitivity.
- **FAERS 2026 (JACC Heart Fail, PMID 43191646):** *Fatal Cilostazol Reports in FAERS Are Disproportionately Sudden or Cardiac Deaths* reinforces cardiac vigilance (signal only; non-causal).
- **EU/EMA (2013 Article 31):** Second-line PAD only after lifestyle failure; contraindicated in severe tachyarrhythmia, unstable angina, MI <6 mo, CABG, and ≥2 antiplatelet/anticoagulant agents (conflicts with CSPS.com-style dual therapy).
- **Off-Label:** Stroke prevention (approved in Japan), lacunar cSVD, and cognitive decline are off-label in US/EU.

*For qualified healthcare discussion only — do not start, stop, or adjust cilostazol without physician supervision.*

```json
{
  "id": "cilostazol",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Cilostazol",
  "name_en": "Cilostazol",
  "subtitle_fr": "Inhibiteur PDE-3 vasodilatateur et antiagrégant (AOMI ; prévention AVC hors AMM UE/US)",
  "subtitle_en": "PDE-3 inhibitor vasodilator and antiplatelet (PAD; off-label stroke prevention in EU/US)",
  "verdict_fr": "Tier 3 — Efficacité vasculaire ciblée, non validé longévité",
  "verdict_en": "Tier 3 — Targeted vascular efficacy, unproven for longevity",
  "profile_fr": "Le cilostazol est un inhibiteur sélectif de la phosphodiestérase de type 3 (PDE-3) générique, vasodilatateur et antiagrégant réversible. Il est autorisé pour la claudication intermittente (artériopathie oblitérante des membres inférieurs, AOMI) et utilisé au Japon en prévention secondaire de l'AVC non cardio-embolique. En Europe (décision EMA Article 31 de 2013), son indication reste limitée à la deuxième ligne après échec des mesures hygiéno-diététiques. La prévention de l'AVC, de la maladie des petits vaisseaux cérébraux et du déclin cognitif demeure hors AMM en UE et aux États-Unis. Aucun essai contrôlé n'évalue la longévité ni la mortalité toutes causes chez l'adulte sain ; son intérêt reste strictement vasculaire et encadré par un médecin.",
  "profile_en": "Cilostazol is an off-patent selective phosphodiesterase-3 (PDE-3) inhibitor with reversible antiplatelet and vasodilatory effects. It is approved for symptomatic intermittent claudication in peripheral artery disease (PAD) and widely used in Japan for secondary non-cardioembolic stroke prevention. Under the 2013 EMA Article 31 restriction, EU approval is limited to second-line PAD after lifestyle measures fail. Stroke prevention, cerebral small vessel disease (cSVD), and cognitive protection remain off-label in the US and EU. No randomized trials test lifespan, healthspan, or all-cause mortality in healthy adults, restricting its relevance to physician-supervised vascular indications.",
  "dose_form_fr": "Comprimés oraux génériques dosés à 50 mg ou 100 mg (prescription obligatoire). Résumé strictement descriptif des schémas observés en essais cliniques — aucun conseil posologique personnel : 100 mg deux fois/jour dans CSPS 2, CSPS.com et LACI-2 ; 50 mg deux fois/jour dans l'essai COMCID (trouble cognitif léger) ; 100 à 300 mg/jour dans les revues AOMI. Les résumés des caractéristiques recommandent une prise à jeun (30 min avant ou 2 h après les repas) pour éviter un pic plasmatique lié aux graisses. Toute adaptation (notamment en cas d'inhibiteurs CYP3A4/CYP2C19 ou d'insuffisance rénale sévère) relève exclusivement du médecin prescripteur.",
  "dose_form_en": "Generic oral tablets supplied as 50 mg and 100 mg (Rx only). Strictly descriptive summary of observed trial regimens — no personal dosing advice: 100 mg twice daily in CSPS 2, CSPS.com, and LACI-2; 50 mg twice daily in COMCID (mild cognitive impairment); 100–300 mg/day total in PAD reviews. Official labels specify administration on an empty stomach (at least 30 min before or 2 h after meals) to avoid fat-induced absorption spikes. Any prescribing decision or adjustment (e.g., for CYP3A4/CYP2C19 inhibitors or severe renal impairment) must be determined exclusively by the treating physician.",
  "safety_fr": "Avertissement encadré FDA : contre-indication absolue en cas d'insuffisance cardiaque de toute sévérité (classe PDE-3 associée à une surmortalité). Contre-indications EMA (2013) : tachyarythmie sévère, angor instable, infarctus < 6 mois, pontage coronarien, saignement actif et association de ≥ 2 antiagrégants/anticoagulants (en conflit avec les bithérapies japonaises CSPS.com). Effets fréquents : céphalées (OR 2,83), palpitations, tachycardie, diarrhée, vertiges. Un signal FAERS 2026 (JACC Heart Fail) souligne une surreprésentation des morts subites/cardiaques parmi les décès déclarés. Suivi médical recommandé : NFS/plaquettes (thrombopénie/agranulocytose rares), DFGe, bilan hépatique, FC/ECG et recherche d'insuffisance cardiaque, plus lipides, HbA1c et TA.",
  "safety_en": "FDA Boxed Warning: strictly contraindicated in heart failure of any severity due to PDE-3 class mortality risk. Additional EMA 2013 contraindications include severe tachyarrhythmia, unstable angina, MI within 6 months, CABG, active pathologic bleeding, and ≥ 2 concomitant antiplatelet/anticoagulant agents (conflicting with CSPS.com-style dual therapy). Common effects: headache (OR 2.83), palpitations, tachycardia, diarrhea, and dizziness. A 2026 FAERS report (JACC Heart Fail) noted fatal reports are disproportionately sudden or cardiac deaths (signal only, non-causal). Discuss monitoring with a clinician: CBC/platelets (rare thrombocytopenia/agranulocytosis), eGFR, liver enzymes, HR/ECG/HF screening, bleeding, lipids, HbA1c, and BP.",
  "human_evidence_fr": "La méta-analyse 2026 (Int J Stroke ; 34 ECR, n = 16 740) rapporte une baisse des récidives d'AVC ischémique (OR 0,75 ; IC 95 % 0,65–0,87), hémorragique (OR 0,46) et des MACE (OR 0,71), surtout dans les essais japonais (CSPS 2 : HR 0,743 vs aspirine, hémorragies HR 0,458 ; CSPS.com : HR 0,49 en bithérapie). L'essai de phase 2 LACI-2 (n = 363, Royaume-Uni) montre une baisse de la dépendance seul (aHR 0,31) et un signal cognitif combiné à l'ISMN, sans significativité sur le critère composite seul (aHR 0,77 ; p = 0,10). Sur la cognition, COMCID (n = 159, 96 sem.) est négatif (MMSE −1,8 vs −1,3). Dans l'AOMI, la NMA bayésienne 2026 améliore la distance maximale de +69,5 m (certitude modérée), mais Cochrane 2021 souligne une faible certitude et un biais de publication suspecté.",
  "human_evidence_en": "A 2026 systematic review (Int J Stroke; 34 RCTs, n = 16,740) showed lower recurrent ischemic stroke (OR 0.75, 0.65–0.87), hemorrhagic stroke (OR 0.46), and MACE (OR 0.71), driven largely by Japanese trials (CSPS 2 vs aspirin: stroke HR 0.743, bleeding HR 0.458; CSPS.com dual therapy: HR 0.49). In UK lacunar stroke (LACI-2 phase 2, n = 363), cilostazol alone missed the composite endpoint (aHR 0.77, p = 0.10) but cut dependence (aHR 0.31), while ISMN combination showed cognitive signals awaiting phase 3 confirmation. For cognition, COMCID (MCI, n = 159, 96 wk) failed its primary MMSE endpoint (−1.8 vs −1.3). In PAD, a 2026 Bayesian NMA showed +69.5 m MWD (moderate certainty), while Cochrane 2021 graded certainty low/very low with suspected publication bias.",
  "pk_liver_fr": "Demi-vie d'élimination terminale d'environ 11 à 13 heures ; liaison protéique très élevée (95 à 98 %, non dialysable en pratique). Métabolisme hépatique massif via CYP3A4 (voie majeure) et CYP2C19 (voie mineure) en métabolites actifs (dont le 3,4-déhydro-cilostazol, 4 à 7 fois plus puissant sur l'agrégation plaquettaire). Élimination principalement urinaire (~74 %) et fécale (~20 %). Un repas riche en graisses majore la Cmax jusqu'à ~90 %. Les inhibiteurs forts/modérés de CYP3A4 (kétoconazole, érythromycine, diltiazem) ou de CYP2C19 (oméprazole, fluconazole) accroissent nettement l'exposition. Prudence si clairance créatinine < 25 mL/min ; non étudié dans l'insuffisance hépatique modérée à sévère ni chez le patient dialysé.",
  "pk_liver_en": "Terminal elimination half-life is ~11–13 hours with high plasma protein binding (95–98%, unlikely cleared by dialysis). Extensively metabolized in the liver via CYP3A4 (major) and CYP2C19 (minor) to active metabolites, notably 3,4-dehydro-cilostazol (4–7× more potent platelet inhibitor). Excretion is ~74% urinary and ~20% fecal. High-fat meals raise Cmax by up to ~90%. Strong/moderate CYP3A4 inhibitors (ketoconazole, erythromycin, diltiazem) or CYP2C19 inhibitors (omeprazole, fluconazole) substantially increase systemic exposure and typically prompt physician-directed dose reduction. Use caution at CrCl < 25 mL/min; moderate-to-severe hepatic impairment and dialysis remain unstudied.",
  "pmids": [
    "43099291",
    "31122494",
    "20833591",
    "37222252",
    "38048134",
    "34192807",
    "43138266",
    "43191646"
  ],
  "refs": [
    {
      "label": "Int J Stroke 2026 — Stroke & SVD Meta-Analysis (34 RCTs)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43099291/"
    },
    {
      "label": "Lancet Neurol 2019 — CSPS.com High-Risk Stroke RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31122494/"
    },
    {
      "label": "Lancet Neurol 2010 — CSPS 2 (Cilostazol vs Aspirin)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20833591/"
    },
    {
      "label": "JAMA Neurol 2023 — LACI-2 Lacunar Stroke Trial",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37222252/"
    },
    {
      "label": "JAMA Netw Open 2023 — COMCID MCI RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38048134/"
    },
    {
      "label": "JACC Heart Fail 2026 — FAERS Cardiac Death Signal",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43191646/"
    }
  ]
}
```