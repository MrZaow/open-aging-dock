<!-- task_key=generics_evidence_audit:ramelteon | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Ramelteon — Clinical & Translational Longevity Audit

> **Scope:** Rx-only (`rx: true`), doctor-discussion summary **only**. Zero personal dosing advice. Regimens cited reflect **observed trial or US FDA-labeled protocols**.

## Verdict: TIER_3 — Limited, Circadian-Specific Evidence

Ramelteon is a selective MT1/MT2 melatonin receptor agonist with negligible affinity for GABA, serotonin, dopamine, acetylcholine, or opiate receptors. It has **no human longevity, healthspan, or mortality RCTs** and is not a validated geroprotector. Evidence rests on modest sleep-onset efficacy and **low-certainty** delirium-prevention data, with observational sepsis/fall caveats and preclinical anti-senescence findings.

## Regulatory & Off-Patent Status

- **US (FDA, NDA 021782):** Approved 2005 (Rozerem) for **sleep-onset insomnia**; off-patent generics available. **Not a controlled substance** (no abuse/dependence signal in trials).
- **EU (EMA):** **Not approved** — Takeda withdrew its application (Sep 2008) after a negative CHMP opinion.
- **Off-label:** Delirium prevention, neuroprotection, astrocytic senescence modulation, and sepsis survival are strictly investigational.

## Landmark Human Trials & Meta-Analyses

- **Insomnia (6-mo PSG RCT):** Mayer et al., *Sleep* 2009 (PMID: 19294955; n=451, ≥18 y). Studied regimen: 8 mg nightly 30 min pre-bedtime vs placebo. Reduced latency to persistent sleep (Wk 1, Mo 1, 3, 5, 6; P<0.05); no next-morning residual effects, withdrawal, or rebound.
- **Insomnia meta-analysis:** Maruani et al., *J Sleep Res* 2023 (PMID: 37434463; 22 studies, n=4,875; 1,804 ramelteon). At 4 wk: oTST +17.9 min (p=0.010), sTST +11.7 min (p=0.006), sSOL −8.74 min (p=0.009), oSOL −14 min (p=0.017); long-term oTST +2.02 min, sTST +14.5 min (p<0.001).
- **Delirium RCT:** Hatta et al., *JAMA Psychiatry* 2014 (PMID: 24554232; n=67, ages 65–89, rater-blinded). Studied regimen: 8 mg/night × 7 d vs placebo. Delirium: 3% vs 32% (RR 0.09, 0.01–0.69; adjusted OR 0.07, 0.008–0.54). Small, non-double-blind design limits certainty.
- **Delirium meta-analyses (low certainty):** Aiello et al., *J Clin Med* 2023 (PMID: 36675363; 9 RCTs, 6 with incidence) was null (RR 0.76, 0.54–1.07). de Oliveira et al., *Crit Care Med* 2025 (PMID: 40511987; 24 studies, n=4,489; ramelteon/suvorexant/lemborexant) reported RCT RR 0.60 (0.38–0.97; low certainty), no agent-specific subgroup difference, and no mortality/LOS gain. Chaves-Filho et al., *Crit Care* 2026 (PMID: 42310686; 24 RCTs, n=3,680) found pooled RR 0.77 (0.62–0.94; low certainty), driven mainly by melatonin (RR 0.77), surgical ICUs (RR 0.64), and ≥7 d duration (RR 0.73), with no mortality benefit.
- **Observational & preclinical:** Wang et al., *Cancer Med* 2026 (PMID: 42755013; MIMIC-IV PSM, 400 pairs) linked ramelteon to lower 30-day sepsis+cancer mortality (HR 0.37, 0.28–0.50); hypothesis-generating only. Gu et al., *Front Aging Neurosci* 2026 (PMID: 43005157) suppressed astrocytic senescence (MT1-cAMP-mitoROS) in MPTP mice — preclinical only.

## Pharmacokinetics, Contraindications & Safety

- **First-pass & CYP1A2:** ≥84% absorbed, **1.8% absolute oral bioavailability** (~100% CV); T1/2 1–2.6 h (active M-II: 2–5 h, AUC 20–100× parent). Hepatic CYP1A2 (49%), CYP2C19 (42%), CYP3A4 (8.6%) (Obach et al., PMID: 20478852). High-fat meals: AUC +31%, Cmax −22%, Tmax +45 min.
- **Contraindications (FDA):** (1) **Fluvoxamine** (AUC0-inf ~190×, Cmax ~70× per FDA label; 128× cited in Obach 2010); (2) prior **angioedema**. **Not recommended** in severe hepatic impairment (Child-Pugh C; mild ~4× AUC, moderate >10×) or severe sleep apnea. Caution: rifampin (−80%), ketoconazole (+84% AUC), fluconazole (+150%), donepezil (+100%), doxepin (+66%), alcohol.
- **Falls caveat:** Crossover RCT (Zammit et al., PMID: 19317379; n=33) showed no acute balance deficit vs placebo (unlike zolpidem). Yet a Japanese multicenter cohort (Nishino et al., *PLoS One* 2026, PMID: 42258530; n=61,663) linked sustained ORA/ramelteon to inpatient falls (aHR 1.46, 1.25–1.70), similar to BZ/Zs after PSM (aHR 0.98, 0.75–1.28).

## Lab Monitoring

No routine lab panel (**eGFR, K+, lipids, HbA1c**) is mandated by FDA labeling. **Renal:** no adjustment needed even at CrCl ≤30 mL/min/1.73 m² or hemodialysis. **Hepatic:** check LFTs if liver disease is suspected. **Endocrine:** consider **prolactin and testosterone** for amenorrhea, galactorrhea, low libido, or fertility issues (1-yr study Richardson et al., PMID: 19284927, saw mild within-range drops in free T4 and free testosterone). Rare CNS warnings: complex sleep behaviors and worsening depression.

```json
{
  "id": "ramelteon",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Rameltéon",
  "name_en": "Ramelteon",
  "subtitle_fr": "Agoniste MT1/MT2 sur ordonnance (US/Japon, non approuvé UE)",
  "subtitle_en": "Rx MT1/MT2 agonist (US/Japan approved, EMA withdrawn)",
  "verdict_fr": "Rang 3 — Preuves limitées et ciblées (sommeil/délirium)",
  "verdict_en": "Tier 3 — Limited, circadian-specific evidence",
  "profile_fr": "Agoniste sélectif des récepteurs mélatoninergiques MT1 et MT2 sans affinité significative pour les récepteurs GABA, sérotoninergiques, dopaminergiques ou opioïdes. Hors brevet aux États-Unis (approuvé FDA en 2005 sous Rozerem, génériques disponibles) et au Japon, mais non commercialisé en Europe (demande EMA retirée en septembre 2008 après avis négatif du CHMP). Non classé stupéfiant. Aucun essai randomisé humain de longévité ou de mortalité n'existe. Synthèse réservée à la discussion médicale.",
  "profile_en": "Selective MT1/MT2 melatonin receptor agonist with negligible affinity for GABA, serotonin, dopamine, acetylcholine, or opiate receptors. Off-patent in the US (FDA-approved 2005 as Rozerem; generic tablets approved) and Japan, but not approved in Europe (EMA application withdrawn September 2008 after a negative CHMP opinion). Non-controlled substance with no dependence signal in trials. Zero human longevity or mortality RCTs exist. Doctor-discussion summary only.",
  "dose_form_fr": "Forme étudiée : comprimés oraux de 8 mg (synthèse informative uniquement, aucune prescription personnelle). Dans les essais pivots d'insomnie chronique (Mayer 2009) et la notice FDA, le schéma évalué était de 8 mg une fois par jour dans les 30 minutes précédant le coucher, à distance d'un repas riche en graisses (ASC +31 %, Cmax −22 %, Tmax retardé de ~45 min). Dans l'essai de prévention du délirium (Hatta 2014), le protocole étudié était de 8 mg/nuit pendant 7 jours. Aucune indication de longévité validée.",
  "dose_form_en": "Form studied: oral 8 mg tablets (informational trial summary only — not personal dosing advice). In pivotal chronic insomnia RCTs (Mayer 2009) and US FDA labeling, the evaluated adult regimen was 8 mg once nightly within 30 minutes before bedtime, avoiding high-fat meals (AUC +31%, Cmax −22%, Tmax delayed ~45 min). In the acute-care delirium RCT (Hatta 2014), the observed regimen was 8 mg nightly for 7 days. Not approved or validated as a longevity intervention.",
  "safety_fr": "Contre-indications FDA : fluvoxamine (inhibiteur puissant du CYP1A2) et antécédent d'angio-œdème. Non recommandé en insuffisance hépatique sévère (Child-Pugh C) ou apnée du sommeil sévère. Effets indésirables fréquents : somnolence, vertiges, fatigue, nausées, insomnie aggravée ; rares comportements complexes du sommeil et aggravation dépressive. Aucun bilan biologique standard obligatoire (eGFR, K+, lipides, HbA1c non imposés), mais doser prolactine et testostérone en cas de symptômes endocriniens (aménorrhée, galactorrhée, baisse de libido). En cohorte hospitalière (Nishino 2026, n=61 663), risque accru de chutes sous ORA/rameltéon (aHR 1,46), proche des BZ/Z après appariement.",
  "safety_en": "FDA contraindications: fluvoxamine (strong CYP1A2 inhibitor) and prior angioedema. Not recommended in severe hepatic impairment (Child-Pugh C) or severe sleep apnea. Common AEs: somnolence, dizziness, fatigue, nausea, worsened insomnia; rare complex sleep behaviors and worsening depression. No routine eGFR, K+, lipids, or HbA1c monitoring is mandated, though prolactin and testosterone testing is advised if endocrine symptoms occur (amenorrhea, galactorrhea, low libido). Real-world hospital cohort (Nishino 2026, n=61,663) linked sustained ORA/ramelteon to falls (aHR 1.46), similar to BZ/Zs after matching.",
  "human_evidence_fr": "Insomnie d'endormissement : l'essai randomisé PSG sur 6 mois (Mayer 2009, n=451) montre une baisse durable de la latence au sommeil persistant sans effet résiduel ni rebond. Une méta-analyse (Maruani 2023, n=4 875 dont 1 804 sous rameltéon) rapporte à 4 semaines +17,9 min de TST objectif et −14 min de SOL objectif. Délirium : un petit essai (Hatta 2014, n=67, 65–89 ans) trouve 3 % vs 32 % de délirium (RR 0,09), mais les méta-analyses récentes (de Oliveira 2025, RR 0,60 ; Chaves-Filho 2026, RR 0,77) jugent la certitude faible, portée surtout par la mélatonine et sans gain de mortalité. Données de sepsis/cancer (Wang 2026, MIMIC-IV) strictement observationnelles.",
  "human_evidence_en": "Sleep-onset insomnia: 6-month PSG RCT (Mayer 2009, n=451) showed sustained reductions in latency to persistent sleep without rebound or withdrawal. Meta-analysis (Maruani 2023, n=4,875; 1,804 ramelteon) reported 4-week gains of +17.9 min objective TST and −14 min objective SOL. Delirium: small rater-blinded RCT (Hatta 2014, n=67, ages 65–89) showed 3% vs 32% incidence (RR 0.09), yet recent meta-analyses (de Oliveira 2025, RR 0.60; Chaves-Filho 2026, RR 0.77) rate certainty low, driven primarily by melatonin, with no mortality reduction. Sepsis/cancer survival (Wang 2026, MIMIC-IV) is purely observational.",
  "pk_liver_fr": "Absorption ≥84 %, mais biodisponibilité absolue de seulement 1,8 % par fort effet de premier passage hépatique (CV interindividuel ~100 %). Demi-vie courte : 1 à 2,6 h (métabolite actif M-II : 2 à 5 h, ASC 20–100× la molécule mère). Clairance hépatique par CYP1A2 (49 %), CYP2C19 (42 %) et CYP3A4 (8,6 %) (Obach 2010). Exposition multipliée par ~190 (ASC) et ~70 (Cmax) avec la fluvoxamine (étiquetage FDA). Prudence avec kétoconazole (+84 % ASC), fluconazole (+150 %), donépézil (+100 %), doxépine (+66 %), rifampicine (−80 %) et alcool. Insuffisance hépatique : ASC ~×4 (légère), >×10 (modérée). Aucun ajustement rénal requis (même ClCr ≤30 mL/min ou hémodialyse).",
  "pk_liver_en": "Absorption ≥84%, yet absolute oral bioavailability is only 1.8% due to extensive hepatic first-pass metabolism (~100% CV intersubject variability). Short elimination half-life: 1–2.6 h (active M-II metabolite: 2–5 h, AUC 20–100× parent). Cleared via hepatic CYP1A2 (49%), CYP2C19 (42%), and CYP3A4 (8.6%) (Obach 2010). Fluvoxamine boosts ramelteon AUC0-inf ~190-fold and Cmax ~70-fold (FDA label). Caution with ketoconazole (+84% AUC), fluconazole (+150%), donepezil (+100%), doxepin (+66%), rifampin (−80%), and alcohol. Hepatic impairment: AUC ~4× (mild), >10× (moderate). No renal adjustment needed (even CrCl ≤30 mL/min or hemodialysis).",
  "pmids": [
    "24554232",
    "19294955",
    "37434463",
    "42310686",
    "40511987",
    "42258530",
    "42755013",
    "20478852"
  ],
  "refs": [
    {
      "label": "FDA / DailyMed — Rozerem (ramelteon, NDA 021782) Label",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=9de82310-70e8-47b9-b1fc-6c6848b99455"
    },
    {
      "label": "EMA — Withdrawn Application: Ramelteon (2008)",
      "url": "https://www.ema.europa.eu/en/medicines/human/withdrawn-applications/ramelteon"
    },
    {
      "label": "Hatta et al. (2014) — JAMA Psychiatry (Delirium RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24554232/"
    },
    {
      "label": "Mayer et al. (2009) — Sleep (6-Month Insomnia RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19294955/"
    },
    {
      "label": "Chaves-Filho et al. (2026) — Crit Care (ICU Meta-Analysis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42310686/"
    },
    {
      "label": "Nishino et al. (2026) — PLoS One (Hospital Falls Cohort)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42258530/"
    }
  ]
}
```