<!-- task_key=generics_evidence_audit:sulthiame_obstructive_sleep_apnea | type=generics_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Sulthiame (Obstructive Sleep Apnea) — TIER_2

**Doctor-discussion summary only (`rx: true`).** Sulthiame (sultiame; Ospolot) is an off-patent sulfonamide carbonic anhydrase (CA) inhibitor repurposed for obstructive sleep apnea (OSA). Below is a translational audit of human RCTs, observed trial regimens (NOT personal dosing advice), laboratory monitoring, contraindications, and regulatory status.

### 1. Landmark Human RCTs & Mechanistic Data
- **FLOW Phase 2 dose-finding RCT (Randerath et al., *Lancet* 2025; PMID 41077049; NCT05236842; EudraCT 2021-002926-26):** 298 adults (74% male, 18–75 y) with untreated moderate-to-severe OSA (AHI 15–50/h) across 28 European sites were randomized 1:1:1:1 to placebo (n=75) or once-daily bedtime sulthiame 100 mg (n=74), 200 mg (n=74), or 300 mg (n=75) for 15 weeks (240 completed). Placebo-subtracted adjusted relative AHI3a change at week 15 was **-16.4%** (95% CI -31.3 to -1.4; p=0.032) at 100 mg, **-30.2%** (-45.4 to -15.1; p<0.0001) at 200 mg, and **-34.6%** (-49.1 to -20.0; p<0.0001) at 300 mg *(note: raw PubMed abstract omits the minus before 34.6 despite the negative CI)*. Nocturnal hypoxia, sleep quality, and daytime sleepiness improved dose-dependently. Overall AEs: 61% (placebo), 73% (100 mg), 84% (200 mg), 91% (300 mg); AEs >10% were paresthesia (9%, 22%, 43%, 57%), headache (8%, 7%, 16%, 15%), COVID-19 (4%, 4%, 8%, 13%), and nasopharyngitis (12%, 4%, 9%, 9%).
- **First Phase 2 safety/tolerability RCT (Hedner et al., *AJRCCM* 2022; PMID 35202553; EudraCT 2017-004767-13):** 4-week double-blind RCT in PAP-intolerant moderate-to-severe OSA (placebo n=22, 200 mg n=12, 400 mg n=34; total n=68). AHI fell -41.0% (55.2 to 33.0/h) at 400 mg and -32.1% (61.1 to 40.6/h) at 200 mg (both p<0.001) vs -5.4% placebo; >=50% response in 40% (400 mg), 25% (200 mg), 5% (placebo). Mean SpO2 improved +1.1% (p<0.001 / p=0.034). No SAEs occurred, but paresthesia affected 79% (400 mg), 67% (200 mg), and 18% (placebo); dyspnea 18% (400 mg); 6 AE withdrawals at 400 mg; PROs unchanged at 4 weeks.
- **Endotype & biomarker studies:** Per-protocol tertiary RCT analysis (n=58; Hoff et al., *Chest* 2024; PMID 37776971) showed lower loop gain (LG1 mean -0.16, 95% CI -0.18 to -0.13) and higher Vmin (median +12) and Vpassive (+4; all p<0.05). Exploratory biomarkers showed lower blood CA activity (-26%) and HIF-1alpha (-4%) persisting 2 weeks post-treatment (Hoff et al., *ERJ Open Res* 2024; PMID 39624386), and reduced venous HCO3- (p=0.022) correlating with OSA improvement (p=0.040; Komai et al., *Sleep Breath* 2025; PMID 40906046).
- **Clinical context:** Reviews (*Sleep Med Rev* 2025, PMID 40974973; *Drugs Aging* 2026, PMID 42435144) reaffirm CPAP as first-line gold standard and tirzepatide as FDA-approved for obesity-related OSA; sulthiame remains investigational without long-term or geriatric outcome trials.

### 2. Observed Trial Regimens (NO Personal Dosing Advice)
- **FLOW (15 weeks):** 100, 200, or 300 mg oral tablet once daily at bedtime.
- **4-week RCT:** 200 or 400 mg/day oral regimen vs placebo.
- No regimen is approved for OSA; discuss only with a sleep specialist.

### 3. Pharmacokinetics, Monitoring, Contraindications & Interactions
- **PK (Ospolot SmPC; May et al., *Ther Drug Monit* 1994; PMID 7916169):** Rapid absorption (Tmax 1–5 h; food lowers bioavailability moderately), ~29% plasma protein binding (high RBC CA affinity), moderate hepatic hydroxylation, 80–90% renal excretion (~32% unchanged in 24 h), 10–20% fecal. Single-dose adult t1/2 ~12 h (SmPC); 8.65 +/- 3.10 h in epilepsy withdrawal cohorts.
- **Contraindications (SmPC):** Sulfonamide/sulthiame hypersensitivity, **arterial hypertension** (critical conflict with prevalent hypertension in OSA), hyperthyroidism, acute porphyria. Caution in renal/hepatic impairment and nephrolithiasis.
- **Clinician-guided monitoring:** eGFR/creatinine (stop on persistent rise), venous HCO3-/acid-base (metabolic acidosis), electrolytes (K+, Na+, Cl-), baseline TSH/FT4, blood pressure, AST/ALT. HbA1c/lipids reflect baseline OSA cardiometabolic risk rather than known sulthiame toxicity.
- **Interactions:** Strongly elevates phenytoin (TDM required); may raise lamotrigine; additive CNS toxicity with primidone; additive acidosis/stone risk with acetazolamide or topiramate; carbamazepine lowers sulthiame levels.

### 4. Off-Label Status & TIER_2 Rationale
Approved only for pediatric Rolandic epilepsy outside the US (**not FDA-approved for any indication; unapproved for OSA globally**; no completed Phase 3). Rated **TIER_2** (not TIER_1: Phase 2 only, <=15-wk surrogate endpoints, high paresthesia rates, hypertension contraindication, zero CV/mortality/longevity outcomes; above TIER_3/4: two reproducible positive placebo-controlled RCTs totaling n=366 with endotype validation).

```json
{
  "id": "sulthiame_obstructive_sleep_apnea",
  "tier": 2,
  "category": "brain",
  "rx": true,
  "name_fr": "Sulthiame (Apnée obstructive du sommeil)",
  "name_en": "Sulthiame (Obstructive Sleep Apnea)",
  "subtitle_fr": "Inhibiteur de l'anhydrase carbonique · Hors AMM SAOS (Rx uniquement, Phase 2)",
  "subtitle_en": "Carbonic anhydrase inhibitor · Off-label OSA (Rx only, Phase 2)",
  "verdict_fr": "Tier 2 — Signal Phase 2 solide dans le SAOS, non approuvé et non validé en longévité",
  "verdict_en": "Tier 2 — Solid Phase 2 OSA signal; unapproved off-label, not longevity-validated",
  "profile_fr": "Le sulthiame (sultiame, Ospolot) est un antiépileptique sulfamide ancien agissant comme inhibiteur central et périphérique de l'anhydrase carbonique (CA). Dans le SAOS, l'inhibition de la CA stabilise le contrôle ventilatoire (baisse du loop gain) et améliore la perméabilité des voies aériennes supérieures, indépendamment de la perte de poids. Ce profil cible des endotypes non anatomiques chez des patients intolérants à la PPC. Son intérêt potentiel en médecine de longévité reste strictement indirect (hypoxie intermittente et fragmentation du sommeil), sans aucune donnée de mortalité ni d'événements cardiovasculaires durs. Synthèse strictement destinée à la discussion médicale (Rx uniquement).",
  "profile_en": "Sulthiame (sultiame, Ospolot) is an off-patent sulfonamide antiseizure drug that inhibits central and peripheral carbonic anhydrase (CA). In obstructive sleep apnea (OSA), CA inhibition stabilizes ventilatory control (lower loop gain) and modestly improves upper-airway collapsibility independently of weight loss, targeting non-anatomical endotypes in CPAP-intolerant adults. Any longevity relevance is strictly indirect via mitigating intermittent hypoxia and sleep fragmentation; no mortality, cognitive, or hard cardiovascular outcome trials exist. Strictly a doctor-discussion summary (Rx only).",
  "dose_form_fr": "Régimes observés en essais cliniques uniquement (aucune posologie personnelle ni automédication) : comprimés oraux de sulthiame évalués contre placebo dans le SAOS. Essai de phase 2 FLOW (15 semaines, NCT05236842) : 100 mg, 200 mg ou 300 mg une fois par jour au coucher. Essai exploratoire de 4 semaines (EudraCT 2017-004767-13) : 200 mg/j ou 400 mg/j. Le statut hors AMM SAOS impose de réserver toute discussion à un spécialiste du sommeil (la PPC reste la référence de 1re intention ; le tirzépatide est approuvé FDA pour le SAOS lié à l'obésité).",
  "dose_form_en": "Observed clinical trial regimens ONLY (NOT personal dosing or self-medication advice): oral sulthiame tablets in placebo-controlled OSA trials. Phase 2 FLOW trial (15 weeks, NCT05236842): 100 mg, 200 mg, or 300 mg once daily at bedtime vs placebo. Exploratory 4-week RCT (EudraCT 2017-004767-13): 200 mg/day or 400 mg/day vs placebo. Because OSA use is strictly off-label and investigational, any regimen discussion belongs exclusively with a sleep specialist (CPAP remains first-line; tirzepatide is FDA-approved for obesity-related OSA).",
  "safety_fr": "Statut réglementaire : autorisé uniquement dans l'épilepsie rolandique de l'enfant dans certains pays (UE/UK/Israël/Australie) ; NON approuvé par la FDA aux États-Unis et NON approuvé pour le SAOS. Contre-indications RCP (Ospolot) : hypersensibilité aux sulfamides, hypertension artérielle (point critique dans le SAOS, fréquemment hypertendu), hyperthyroïdie, porphyrie aiguë. Effets indésirables dose-dépendants : paresthésies très fréquentes (22 à 57 % dans FLOW ; jusqu'à 79 % à 400 mg), céphalées (7 à 16 %), dyspnée (18 % à 400 mg), acidose métabolique, risque lithiasique. Surveillance biologique à discuter avec le médecin : DFGe/créatinine (arrêt si hausse durable), bicarbonates veineux (HCO3-), ionogramme (K+, Na+, Cl-), TSH/T4 initiale, tension artérielle, bilan hépatique ; suivi de la phénytoïne/lamotrigine si coprescrites. Éviter l'association avec d'autres inhibiteurs de la CA (acétazolamide, topiramate).",
  "safety_en": "Regulatory status: approved only for pediatric Rolandic epilepsy in select EU/UK/Israel/Australia markets; NOT US FDA-approved (for any indication) and NOT approved for OSA anywhere. SmPC contraindications (Ospolot): sulfonamide hypersensitivity, arterial hypertension (a critical caveat given high hypertension prevalence in OSA), hyperthyroidism, and acute porphyria. Dose-dependent adverse events: very frequent paresthesia (22–57% in FLOW; up to 79% at 400 mg), headache (7–16%), dyspnea (18% at 400 mg), metabolic acidosis, and nephrolithiasis risk. Physician-guided lab monitoring: eGFR/serum creatinine (interrupt for persistent rise), venous bicarbonate (HCO3-), electrolytes (K+, Na+, Cl-), baseline TSH/FT4, blood pressure, hepatic panel, plus phenytoin/lamotrigine levels if co-prescribed. Avoid concurrent CA inhibitors (acetazolamide, topiramate).",
  "human_evidence_fr": "Deux ECR de phase 2 en double aveugle contre placebo confirment une réduction dose-dépendante de l'IAH : (1) Essai FLOW (Randerath et al., Lancet 2025, n=298, 15 sem., 240 completers) : variation relative ajustée de l'IAH3a soustraite du placebo de -16,4 % à 100 mg (p=0,032), -30,2 % à 200 mg (p<0,0001) et -34,6 % à 300 mg (p<0,0001), avec amélioration de l'hypoxie nocturne, de la qualité du sommeil et de la somnolence (ESS). Incidence d'EI : 61 % (placebo), 73 % (100 mg), 84 % (200 mg), 91 % (300 mg). (2) Essai pilote (Hedner et al., AJRCCM 2022, n=68, 4 sem.) : IAH -41,0 % (400 mg) et -32,1 % (200 mg) vs -5,4 % (placebo) ; réponse >=50 % chez 40 % à 400 mg ; SpO2 moyenne +1,1 % ; 6 arrêts pour EI à 400 mg, aucun EIG. Limites : aucun essai de phase 3, suivi max 15 sem., zéro donnée cardiovasculaire ou longévité.",
  "human_evidence_en": "Two double-blind placebo-controlled Phase 2 RCTs demonstrate dose-dependent AHI reductions: (1) FLOW trial (Randerath et al., Lancet 2025, n=298, 15 wk, 240 completers): placebo-subtracted adjusted relative AHI3a change of -16.4% at 100 mg (p=0.032), -30.2% at 200 mg (p<0.0001), and -34.6% at 300 mg (p<0.0001), improving nocturnal hypoxia, sleep quality, and daytime sleepiness (ESS). Overall AE incidence: 61% (placebo), 73% (100 mg), 84% (200 mg), 91% (300 mg). (2) Dose-guiding RCT (Hedner et al., AJRCCM 2022, n=68, 4 wk): AHI -41.0% (400 mg) and -32.1% (200 mg) vs -5.4% (placebo); >=50% AHI response in 40% at 400 mg; mean SpO2 +1.1%; 6 AE withdrawals at 400 mg, no SAEs. Key limits: no Phase 3 trial, 15-week max duration, zero CV/mortality/longevity endpoints.",
  "pk_liver_fr": "Absorption orale rapide et complète (Tmax 1 à 5 h ; biodisponibilité modérément réduite par l'alimentation). Faible liaison aux protéines plasmatiques (~29 %), mais forte affinité érythrocytaire pour l'anhydrase carbonique. Métabolisme hépatique modéré (hydroxylation en métabolites inactifs) ; excrétion majoritairement rénale (80 à 90 %, dont ~32 % sous forme inchangée en 24 h) et 10 à 20 % fécale/biliaire. Demi-vie d'élimination : ~12 h en dose unique chez l'adulte sain (RCP), plus courte en population épileptique (8,65 +/- 3,10 h, May et al. 1994) avec fortes fluctuations quotidiennes et clairance accrue chez l'enfant. Prudence et ajustement nécessaires en insuffisance rénale ou hépatique. Inhibition du métabolisme hépatique de la phénytoïne (risque d'accumulation toxique) ; baisse des taux sous carbamazépine.",
  "pk_liver_en": "Rapid, complete oral absorption (Tmax 1–5 h; bioavailability moderately reduced by food). Low plasma protein binding (~29%), with high erythrocyte binding to carbonic anhydrase. Moderate hepatic metabolism via hydroxylation to inactive metabolites; predominantly renal elimination (80–90%, ~32% unchanged within 24 h) and 10–20% biliary/fecal. Elimination half-life: ~12 h in single-dose healthy adult studies (SmPC), shorter in clinical epilepsy cohorts (8.65 +/- 3.10 h, May et al. 1994) with marked daily peak-trough swings and faster clearance in children. Caution/dose reduction required in renal or hepatic impairment. Inhibits hepatic phenytoin metabolism (major toxicity risk); carbamazepine lowers sulthiame levels.",
  "pmids": [
    "41077049",
    "35202553",
    "37776971",
    "39624386",
    "40906046",
    "42435144",
    "40974973",
    "7916169"
  ],
  "refs": [
    {
      "label": "FLOW Phase 2 RCT — Randerath et al., The Lancet 2025 (PMID 41077049)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41077049/"
    },
    {
      "label": "ClinicalTrials.gov — NCT05236842 (FLOW, Phase 2 Completed)",
      "url": "https://clinicaltrials.gov/study/NCT05236842"
    },
    {
      "label": "Phase 2 Safety RCT — Hedner et al., AJRCCM 2022 (PMID 35202553)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35202553/"
    },
    {
      "label": "OSA Endotypes — Hoff et al., Chest 2024 (PMID 37776971)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37776971/"
    },
    {
      "label": "OSA Drugs in Older Adults — Drugs Aging 2026 (PMID 42435144)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42435144/"
    },
    {
      "label": "Sulthiame PK — May et al., Ther Drug Monit 1994 (PMID 7916169)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7916169/"
    }
  ]
}
```