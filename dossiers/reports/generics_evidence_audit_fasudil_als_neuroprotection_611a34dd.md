<!-- task_key=generics_evidence_audit:fasudil_als_neuroprotection | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Translational Evidence Audit — Fasudil (ALS Neuroprotection)

**Status:** Off-patent Rx generic (Japan IV approval 1995) · **Verdict:** `TIER_3` (Exploratory / Unproven for ALS efficacy & aging)
**Scope:** Physician-discussion summary ONLY — never personal dosing, prescribing, or self-medication advice.

## 1. Mechanism & Regulatory Context
Fasudil (HA-1077) inhibits Rho-associated coiled-coil containing kinases (ROCK1/ROCK2). Preclinical models (ALS, tauopathy, alpha-synuclein, ischemic stroke) show reduced neuroinflammation, axonal preservation, and vasorelaxation. Clinically, IV fasudil hydrochloride (**Eril®**) has been approved in **Japan since 1995** (MHLW) for cerebral vasospasm after aneurysmal subarachnoid hemorrhage (aSAH). It is **not approved by the FDA or EMA** for any indication; ALS development proceeds under orphan/investigational status with no approved oral formulation worldwide.

## 2. Landmark Human Clinical Evidence
- **ROCK-ALS — Phase 2 Double-Blind RCT (PMID 39424560, *Lancet Neurol* 2024; NCT03792490):** 19 European centers randomized 120 early-ALS patients (118 ITT: 35 at 30 mg/day, 39 at 60 mg/day, 44 placebo; duration 6–24 mo, SVC >65%) to IV infusions twice daily for 20 days over 4 weeks, followed to day 180. Co-primary endpoints were met: zero drug-related SAEs in all arms (proportion 1.00 each; p>0.99); tolerability (no drug-related discontinuation) was 1.00 (30 mg), 0.90 (60 mg), and 0.93 (placebo; p=0.25, p=0.70). Eight deaths occurred (2 placebo, 4 at 30 mg, 2 at 60 mg), none attributed to study drug (top SAEs: respiratory failure, gastrostomy, pneumonia, dysphagia). Not powered for efficacy; no confirmed ALSFRS-R or survival benefit.
- **ROCK-ALS MUNIX Post-Hoc (PMID 42235092, *Neurotherapeutics* 2026):** In 67/118 ITT patients with follow-up MUNIX across 10 muscles, fasudil reduced newly affected muscles at day 90 vs placebo dose-dependently (≥10%/≥20%/≥30% thresholds). Hypothesis-generating only.
- **Oral Fasudil Phase 2a — Open-Label (PMID 42372734, *ALSFTD* 2026):** Two sequential open-label cohorts (n=31 each) took oral fasudil 180 mg/day or 300 mg/day for 24 weeks. Completion was 81% (25/31) and 71% (22/31), with predominantly mild drug-related AEs. Exploratory serum NfL fell 15.4% at week 24 at 180 mg (p=0.001), inversely correlating with ALSFRS-R decline (Spearman −0.45, p=0.028), while 300 mg showed no change (−0.4%, p=0.990). Plasma neuron-derived and CSF EV pAKT/tAKT rose significantly at 24 weeks (CNS target engagement). Uncontrolled; clinical secondary endpoints were non-significant.
- **Adjacent Vascular Data & Longevity Gap:** Japan post-marketing surveillance (PMID 18574328: n=3,690 monotherapy, n=1,138 + ozagrel) and an aSAH meta-analysis (PMID 21837395, 8 studies: symptomatic vasospasm OR 0.48, cerebral infarction OR 0.50) support its vasospasm label. A PH meta-analysis (PMID 39269366: Group-3 n=3,269; Group-2 n=197) reported hemodynamic/6MWD gains in short-term trials. **Healthy-aging / longevity RCTs: zero.**

## 3. Observed Clinical Trial Regimens (NOT Dosing Advice)
- **ROCK-ALS (IV):** 30 mg/day (15 mg BID) or 60 mg/day (30 mg BID), 20 days over 4 weeks.
- **Oral Phase 2a (ALS):** 180 mg/day or 300 mg/day orally for 24 weeks.
- **SAFE-ROCK Phase I (PMID 38416402, n=14):** Single oral/IV crossover plus 90 mg/day TID safety day (well tolerated).

## 4. Pharmacokinetics & Organ Clearance
Hepatic cytosolic **aldehyde oxidase (AO)**—not xanthine oxidase—selectively converts fasudil to active **hydroxyfasudil** (PMID 28166443). In SAFE-ROCK (PMID 38416402), oral dosing produced very low parent fasudil levels but comparable hydroxyfasudil Cmax (111.6 vs 108.4 µg/L IV) and AUC0-tz 309 vs 449 µg·h/L (~69% bioavailability vs IV). In aSAH, mean 8-h hydroxyfasudil trough was 50 nM (PMID 18574328). Substantial renal elimination creates accumulation/hypotension risk in renal impairment.

## 5. Contraindications, Monitoring & Off-Label Status
- **PMDA Label Contraindications (Eril®):** Active or suspected intracranial bleeding (incomplete surgical hemostasis), hypotension, hypersensitivity; monitor clinically and via CT in neurovascular care.
- **Cautions:** Renal impairment (accumulation/hypotension), hepatic dysfunction, additive hypotension with vasodilators/antihypertensives.
- **Clinician Monitoring:** BP/orthostatic vitals, eGFR/creatinine, AST/ALT/bilirubin, K+, CBC/coagulation if bleeding risk, baseline HbA1c/lipids, and trial biomarkers (SVC, NfL, MUNIX).
- **Verdict (`TIER_3`):** Reassuring Phase 2 safety and CNS engagement justify controlled Phase 2b/3 ALS trials, but efficacy is unproven, the open-label NfL drop lacked dose-response, FDA/EMA approval is absent, and zero human aging RCTs exist.

```json
{
  "id": "fasudil_als_neuroprotection",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Fasudil (neuroprotection SLA)",
  "name_en": "Fasudil (ALS Neuroprotection)",
  "subtitle_fr": "Inhibiteur de ROCK · Phase 2 SLA (sécurité / biomarqueurs) · Non approuvé FDA/EMA",
  "subtitle_en": "ROCK inhibitor · Phase 2 ALS (safety / biomarkers) · Unapproved by FDA/EMA",
  "verdict_fr": "Niveau 3 — Exploratoire : sécurité de phase 2 rassurante dans la SLA, mais aucune efficacité clinique de phase 3 ni essai chez le sujet sain ou le vieillissement.",
  "verdict_en": "Tier 3 — Exploratory: reassuring Phase 2 ALS safety and biomarker signals, but no Phase 3 clinical efficacy and zero healthy-aging RCTs.",
  "profile_fr": "Le fasudil (HA-1077) est une petite molécule inhibitrice des kinases Rho (ROCK1/ROCK2). En préclinique, il atténue la neuroinflammation, préserve les axones et relâche le muscle lisse vasculaire. Sur le plan clinique, sa seule indication majeure autorisée est le vasospasme cérébral après hémorragie sous-arachnoïdienne anévrismale au Japon (Eril®, IV, depuis 1995). En gérontologie et neuroprotection générale, son repositionnement reste strictement exploratoire et dépend de l'encadrement médical ou d'essais cliniques.",
  "profile_en": "Fasudil (HA-1077) is a small-molecule Rho-kinase (ROCK1/ROCK2) inhibitor. Preclinical models show attenuated neuroinflammation, axonal preservation, and vascular smooth muscle relaxation. Clinically, its established regulatory use is IV treatment of cerebral vasospasm after aneurysmal subarachnoid hemorrhage in Japan (Eril®, since 1995). For general neuroprotection or healthy aging, repurposing remains strictly exploratory and restricted to physician-supervised or clinical-trial contexts.",
  "dose_form_fr": "Synthèse pour discussion médicale — AUCUN conseil posologique personnel. Schémas observés uniquement dans les essais : ROCK-ALS (Phase 2, IV, PMID 39424560) a évalué 30 mg/j (15 mg × 2) ou 60 mg/j (30 mg × 2) pendant 20 jours sur 4 semaines. Un essai ouvert de phase 2a oral (PMID 42372734) a testé 180 mg/j ou 300 mg/j pendant 24 semaines (l'essai SAFE-ROCK de phase I testait 90 mg/j sur une journée de tolérance). Aucune forme orale n'est commercialement approuvée.",
  "dose_form_en": "Doctor-discussion summary — NOT personal dosing advice. Observed clinical trial regimens only: ROCK-ALS (Phase 2 IV, PMID 39424560) studied 30 mg/day (15 mg BID) or 60 mg/day (30 mg BID) for 20 days over 4 weeks. An open-label Phase 2a oral study (PMID 42372734) evaluated 180 mg/day or 300 mg/day for 24 weeks (SAFE-ROCK Phase I tested 90 mg/day single safety day). No oral formulation is commercially approved anywhere.",
  "safety_fr": "Contre-indications de la notice japonaise (Eril®) : hémorragie intracrânienne active ou suspectée (hémostase chirurgicale insuffisante), hypotension et hypersensibilité. Prudence majeure en cas d'insuffisance rénale (accumulation / hypotension prolongée), d'atteinte hépatique ou d'association à des vasodilatateurs/antihypertenseurs. Suivi médical pertinent : tension artérielle (orthostatique), eGFR/créatinine, bilan hépatique (AST/ALT/bilirubine), kaliémie (K+), NFS/coagulation si risque hémorragique, contexte métabolique de base (HbA1c, lipides). Statut : hors AMM / non approuvé par la FDA et l'EMA.",
  "safety_en": "Japanese PMDA label contraindications (Eril®): active or suspected intracranial bleeding (insufficient surgical hemostasis), hypotension, and hypersensitivity. Exercise caution in renal impairment (delayed clearance / prolonged hypotension), hepatic dysfunction, and with concurrent vasodilators/antihypertensives. Monitoring for physician review: BP (orthostatic), eGFR/creatinine, liver panel (AST/ALT/bilirubin), potassium (K+), CBC/coagulation if bleeding risk, plus baseline HbA1c/lipids. Status: unapproved by FDA/EMA; off-label outside Japan aSAH.",
  "human_evidence_fr": "ROCK-ALS (Phase 2 randomisé en double aveugle, n=118 ITT, IV 20 j, PMID 39424560) a atteint ses critères coprimaires de sécurité (0 EIG lié au traitement dans tous les bras) et de tolérance (8 décès liés à la progression : 2 placebo, 4 à 30 mg, 2 à 60 mg), sans démonstration d'efficacité clinique. Une analyse post-hoc MUNIX (PMID 42235092) suggère moins de muscles nouvellement atteints à J90 (exploratoire). L'essai ouvert oral de phase 2a (n=62, 24 sem., PMID 42372734) montre une baisse du NfL sérique de 15,4 % à 180 mg/j (p=0,001) mais aucune à 300 mg/j (−0,4 %, p=0,990), et une hausse de pAKT/tAKT dans les vésicules extracellulaires du LCR. Zéro ECR dans le vieillissement sain ; données robustes limitées au vasospasme HSA (PMID 18574328, 21837395).",
  "human_evidence_en": "ROCK-ALS (double-blind Phase 2 RCT, n=118 ITT, 20-day IV, PMID 39424560) met co-primary safety (zero drug-related SAEs across all arms) and tolerability endpoints (8 deaths attributed to disease progression: 2 placebo, 4 at 30 mg, 2 at 60 mg), without powered efficacy proof. A post-hoc MUNIX analysis (PMID 42235092) noted fewer newly affected muscles at day 90 (exploratory). Open-label oral Phase 2a (n=62, 24 wk, PMID 42372734) showed a 15.4% serum NfL drop at 180 mg/day (p=0.001) but no change at 300 mg/day (−0.4%, p=0.990), plus increased CSF EV pAKT/tAKT confirming CNS engagement. Zero healthy-aging RCTs; established evidence is confined to post-SAH vasospasm (PMID 18574328, 21837395).",
  "pk_liver_fr": "Le fasudil est rapidement biotransformé dans le foie en son métabolite actif hydroxyfasudil par l'aldéhyde oxydase (AO) cytosolique — et non par la xanthine oxydase (PMID 28166443). Dans SAFE-ROCK (n=14, PMID 38416402), la voie orale produit des concentrations plasmatiques très faibles de fasudil parent, mais un pic d'hydroxyfasudil proche de l'IV (Cmax 111,6 vs 108,4 µg/L) et une ASC0-tz de 309 vs 449 µg·h/L (biodisponibilité orale ~69 %). Dans l'HSA, la concentration résiduelle à 8 h de l'hydroxyfasudil est de 50 nM (PMID 18574328). L'élimination est largement rénale, justifiant une prudence en cas de baisse de l'eGFR ou d'insuffisance hépatique.",
  "pk_liver_en": "Fasudil undergoes rapid hepatic conversion to its active metabolite hydroxyfasudil via cytosolic aldehyde oxidase (AO)—not xanthine oxidase (PMID 28166443). In SAFE-ROCK (n=14, PMID 38416402), oral dosing yielded very low parent fasudil levels but comparable peak hydroxyfasudil (Cmax 111.6 vs 108.4 µg/L IV) and AUC0-tz of 309 vs 449 µg·h/L (~69% oral bioavailability relative to IV). In aSAH patients, mean 8-hour hydroxyfasudil trough was 50 nM (PMID 18574328). Substantial renal elimination warrants caution in reduced eGFR and hepatic impairment.",
  "pmids": [
    "39424560",
    "42372734",
    "42235092",
    "38416402",
    "18574328",
    "21837395",
    "39269366",
    "28166443"
  ],
  "refs": [
    {
      "label": "ROCK-ALS Phase 2 RCT (Lancet Neurol 2024, PMID 39424560)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39424560/"
    },
    {
      "label": "Oral Fasudil Phase 2a in ALS (2026, PMID 42372734)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42372734/"
    },
    {
      "label": "ROCK-ALS MUNIX Post-Hoc (Neurotherapeutics 2026, PMID 42235092)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42235092/"
    },
    {
      "label": "SAFE-ROCK Oral PK Phase I (CNS Drugs 2024, PMID 38416402)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38416402/"
    },
    {
      "label": "Aldehyde Oxidase Metabolism (Xenobiotica 2018, PMID 28166443)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28166443/"
    },
    {
      "label": "ROCK-ALS Trial Registry (NCT03792490, ClinicalTrials.gov)",
      "url": "https://clinicaltrials.gov/study/NCT03792490"
    }
  ]
}
```