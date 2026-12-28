<!-- task_key=generics_evidence_audit:rilmenidine | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Verdict: TIER_3 (Doctor-Discussion Summary Only — Rx-Only, Off-Label for Longevity)

**Rilmenidine** (ATC `C02AC06`, EU/French brand *Hyperium*) is an off-patent oxazoline derivative and selective **I1-imidazoline receptor (nischarin/IRAS) agonist** approved in France and select EU/international markets for arterial hypertension. It is **not US FDA-approved**—noteworthy because some preclinical reports (e.g., PMID 40157634) inaccurately cite FDA confirmation. It has **no approved aging or longevity indication**. This audit is strictly for physician discussion, never personal dosing or self-medication.

### 1. Preclinical Geroscience vs. Safety Signals
- **CR-mimetic lifespan extension (Bennett et al., 2023; PMID 36670049):** Selected by caloric-restriction (CR) transcriptional similarity, rilmenidine extended *C. elegans* lifespan and healthspan via `nish-1`, requiring `FOXO/DAF-16`, `NRF/SKN-1`, and autophagy (AMPK-independent), and was non-additive with CR, TORC1 reduction, or rapamycin. Mice showed CR-like liver/kidney transcriptomics, with no published mammalian survival study.
- **Neurodegeneration caveat (Perera et al., 2021; PMID 33798740):** In double-transgenic `TDP-43` ALS mice, rilmenidine-driven mTOR-independent autophagy/mitophagy **accelerated motor neuron loss and shortened lifespan**, warning against indiscriminate autophagy stimulation.

### 2. Landmark Human Clinical Evidence
- **Metabolic-syndrome hypertension RCT (Widimský et al., 2006; PMID 16834827):** In a 6-month multicentre double-blind RCT comparing observed regimens of rilmenidine **1–2 mg/day** vs. isradipine 2.5–5 mg twice daily (`n=93` ITT, `n=84` per-protocol), BP fell comparably (SBP `-16.0` vs `-15.0` mmHg; DBP `-9.0` vs `-9.0` mmHg; normalization `57%` vs `64%`, NS). Glucose, insulin sensitivity indices, and lipids remained neutral; no serious adverse reactions occurred with rilmenidine.
- **Huntington’s disease feasibility trial (Underwood et al., 2017; PMID 29075837; EudraCT `2009-018119-14`):** A 2-year open-label trial in 18 mild-to-moderate HD patients studied **1 mg/day** (6 months) then **2 mg/day** (18 months) with a 3-month washout. Twelve completed; 3 SAEs (including depression hospitalization) were deemed unrelated. Administration was feasible/tolerated, but lacking a placebo arm, neither clinical efficacy nor human autophagy induction was proven.
- **Acute stress crossover (Teixeira de Castro et al., 2006; PMID 16761192):** Single **0.5 mg** oral rilmenidine vs. placebo in 32 healthy adults modestly lowered peak exercise heart rate (`181` vs `187` bpm, `p=0.003`) with no reported adverse events.
- **Guideline status & hard endpoints (Érszegi et al., 2024; PMID 38807350; Jankūnas et al., 2022; PMID 35908005):** A PRISMA network meta-analysis (27 studies) confirmed BP lowering yet reaffirmed that imidazoline agonists are **not first-line** antihypertensives due to adverse effects (rilmenidine dry mouth OR `6.46` [95% CI `0.85–49.13`] vs placebo; somnolence lower with moxonidine vs rilmenidine, OR `0.63`). Unlike first-line classes, imidazoline agonists lack proven reduction in cardiovascular morbidity or mortality.
- **Core gap:** Zero human RCTs test longevity, healthspan, epigenetic clocks, or frailty endpoints.

### 3. Pharmacokinetics & Organ Clearance
- **Healthy adults (Genissel et al., 1989; PMID 2782323):** Oral bioavailability ~100%, `Tmax ~2 h`, no presystemic metabolism, protein binding `<10%`, `Vd ~5 L/kg (~315 L)`, total clearance `~450 mL/min`, `t½ ~8 h`, with ~2/3 excreted unchanged renally.
- **Renal, elderly & hepatic effects (Aparicio et al., 1994; PMID 7998585; Singlas et al., 1988; PMID 2894159):** Chronic renal failure (`n=38`) extends `t½` to **30–42 h** with accumulation (steady state day 6 for CrCl `15–80 mL/min`, day 8 for `<15 mL/min`); hemodialysance `85 mL/min` (`26%` of healthy `330 mL/min`). Elderly adults show ~50% lower clearance (+50% `t½`); hepatic impairment lowers clearance modestly (~20%).

### 4. Contraindications, Off-Label Status & Monitoring
- **Contraindications (French ANSM SmPC / *Hyperium*):** Severe depression, severe renal failure (**CrCl `<15 mL/min`**), concomitant **sultopride** (torsades de pointes risk), hypersensitivity.
- **Physician monitoring considerations:** Baseline/periodic **eGFR/CrCl**, orthostatic **BP/HR**, electrolytes (**K+/Na+**, especially with diuretics), **fasting glucose/HbA1c**, **fasting lipids**, baseline liver enzymes, and **mood/depression screening**.

```json
{
  "id": "rilmenidine",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Rilménidine",
  "name_en": "Rilmenidine",
  "subtitle_fr": "Agoniste I1-imidazoline (antihypertenseur central)",
  "subtitle_en": "I1-imidazoline agonist (centrally acting antihypertensive)",
  "verdict_fr": "Tier 3 — Preuves précliniques prometteuses, essai longévité humain absent",
  "verdict_en": "Tier 3 — Promising preclinical geroscience, no human longevity RCT",
  "profile_fr": "Dérivé oxazoline antihypertenseur central sélectif des récepteurs I1-imidazoline (nischarine/IRAS) plutôt qu'alpha-2 adrénergiques (code ATC C02AC06). Autorisé en France/Europe (Hyperium, sur ordonnance uniquement), NON approuvé par la FDA américaine (contrairement à des raccourcis présents dans la littérature préclinique). En géroscience, elle imite la signature transcriptionnelle de la restriction calorique et active l'autophagie indépendante de mTOR. Hors AMM pour la longévité : synthèse strictement destinée à la discussion médicale, sans recommandation d'automédication.",
  "profile_en": "Oxazoline-derived centrally acting antihypertensive with greater selectivity for I1-imidazoline receptors (nischarin/IRAS) over central alpha-2 adrenoceptors (ATC C02AC06). Approved in France and select EU/international markets (Hyperium, Rx-only), NOT US FDA-approved (despite inaccurate phrasing in some preclinical papers). In geroscience, it mimics caloric-restriction gene signatures and stimulates mTOR-independent autophagy. Unapproved/off-label for aging or longevity; doctor-discussion summary only, not self-medication advice.",
  "dose_form_fr": "Spécialité disponible en comprimés oraux de 1 mg (dihydrogénophosphate de rilménidine, Hyperium, sur ordonnance). Schémas observés dans les essais cliniques publiés (à titre informatif uniquement, jamais à visée de posologie personnelle) : 1 à 2 mg/jour par voie orale durant 6 mois dans l'ECR syndrome métabolique/HTA (PMID 16834827) ; 1 mg/jour (6 mois) puis 2 mg/jour (18 mois) avec washout de 3 mois dans l'étude ouverte Huntington (PMID 29075837). Toute prescription relève exclusivement d'un médecin.",
  "dose_form_en": "Marketed as 1 mg oral tablets (rilmenidine dihydrogen phosphate, Hyperium, prescription-only). Regimens observed in published clinical trials (reported strictly as study observations, never personal dosing instructions): 1–2 mg/day orally for 6 months in the hypertensive metabolic-syndrome RCT (PMID 16834827); 1 mg/day (6 months) escalated to 2 mg/day (18 months) followed by 3-month washout in the open-label Huntington feasibility trial (PMID 29075837). Any clinical use requires direct physician prescribing and oversight.",
  "safety_fr": "Contre-indications officielles (RCP français/ANSM) : états dépressifs graves, insuffisance rénale sévère (ClCr <15 mL/min), association au sultopride (risque de torsades de pointes), hypersensibilité. Effets indésirables centraux limitant la place en HTA : sécheresse buccale (OR 6,46, IC 95 % 0,85–49,13 vs placebo à 8 sem., PMID 38807350) et somnolence. Alerte préclinique notable : aggravation du phénotype SLA dans un modèle murin TDP-43 via mitophagie excessive (PMID 33798740). Surveillance médicale conseillée : DFG/ClCr, PA orthostatique/FC, ionogramme (K+/Na+), bilan glycémique (HbA1c) et lipidique, dépistage thymique.",
  "safety_en": "Official contraindications (French ANSM SmPC): severe depression, severe renal failure (CrCl <15 mL/min), concomitant sultopride (torsades de pointes risk), and hypersensitivity. Central side effects limit antihypertensive utility: dry mouth (OR 6.46, 95% CI 0.85–49.13 vs placebo at 8 weeks, PMID 38807350) and somnolence. Key preclinical warning: exacerbated ALS phenotype in TDP-43 transgenic mice via excessive mitophagy (PMID 33798740). Discussion-oriented monitoring: eGFR/CrCl, orthostatic BP/HR, electrolytes (K+/Na+), fasting glucose/HbA1c, lipids, and mood/depression screening.",
  "human_evidence_fr": "Aucun ECR humain ne mesure la longévité, la santé globale ou l'autophagie tissulaire sous rilménidine. En préclinique, elle prolonge la durée de vie de C. elegans via nish-1, FOXO/DAF-16, NRF/SKN-1 et l'autophagie (non additif avec restriction calorique/rapamycine) avec signature CR hépatique/rénale chez la souris (PMID 36670049). Chez l'humain : essai ouvert Huntington de 2 ans (n=18, 12 completers, 3 EIG dont hospitalisation pour dépression jugée non liée ; faisable mais sans preuve d'efficacité vs placebo, PMID 29075837). ECR de 6 mois dans l'HTA avec syndrome métabolique (n=93 ITT) : baisse tensionnelle comparable à l'isradipine (-16/-9 vs -15/-9 mmHg) et neutralité glycémique/lipidique (PMID 16834827). Aucune preuve de réduction de morbi-mortalité CV (PMID 35908005).",
  "human_evidence_en": "Zero human RCTs evaluate aging, healthspan, mortality, or validated autophagy biomarkers with rilmenidine. Preclinically, it extended C. elegans lifespan via nish-1, FOXO/DAF-16, SKN-1, and autophagy (non-additive with caloric restriction or rapamycin) and induced CR-like liver/kidney transcription in mice (PMID 36670049). In humans: a 2-year open-label Huntington trial (n=18, 12 completers, 3 SAEs including depression hospitalization deemed unrelated) showed feasibility/tolerability without placebo-controlled efficacy (PMID 29075837). A 6-month metabolic-syndrome hypertension RCT (n=93 ITT) showed BP lowering similar to isradipine (-16/-9 vs -15/-9 mmHg) with glucose/lipid neutrality (PMID 16834827). No proven CV morbidity/mortality reduction (PMID 35908005).",
  "pk_liver_fr": "Chez le volontaire sain (PMID 2782323) : absorption orale rapide, biodisponibilité absolue ~100 %, Tmax ~2 h, sans métabolisme présystémique, liaison protéique <10 %, Vd ~5 L/kg (~315 L), clairance totale ~450 mL/min, demi-vie ~8 h. Élimination majoritairement rénale sous forme inchangée (~2/3 de la clairance). Métabolisme hépatique très limité (baisse modeste de clairance en insuffisance hépatique). En insuffisance rénale chronique (n=38, PMID 7998585), la demi-vie atteint 30–42 h avec accumulation (équilibre à J6 si ClCr 15–80 mL/min, J8 si ClCr <15 mL/min) ; hémodialysance 85 mL/min (~26 % de la clairance rénale normale de 330 mL/min).",
  "pk_liver_en": "In healthy volunteers (PMID 2782323): rapid oral absorption, absolute bioavailability near 100%, Tmax ~2 h, no presystemic metabolism, plasma protein binding <10%, Vd ~5 L/kg (~315 L), total clearance ~450 mL/min, elimination half-life ~8 h. Renal excretion of unchanged drug accounts for roughly two-thirds of total clearance. Hepatic metabolism is minimal (modest clearance reduction in hepatic impairment). In chronic renal insufficiency (n=38, PMID 7998585), terminal half-life prolongs to 30–42 h with drug accumulation (steady state day 6 for CrCl 15–80 mL/min, day 8 for CrCl <15 mL/min); hemodialysance 85 mL/min (~26% of healthy renal clearance 330 mL/min).",
  "pmids": [
    "38807350",
    "35908005",
    "36670049",
    "29075837",
    "16834827",
    "33798740",
    "7998585",
    "2782323"
  ],
  "refs": [
    {
      "label": "Bennett DF et al. (2023) — Aging Cell (C. elegans lifespan/CR signature)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36670049/"
    },
    {
      "label": "Underwood BR et al. (2017) — J Neurol (HD 2-yr open-label trial)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29075837/"
    },
    {
      "label": "Widimský J et al. (2006) — Curr Med Res Opin (metabolic-syndrome HTN RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16834827/"
    },
    {
      "label": "Érszegi A et al. (2024) — Pharmacol Res Perspect (network meta-analysis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38807350/"
    },
    {
      "label": "Jankūnas R et al. (2022) — Ther Innov Regul Sci (EU IRA restriction review)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35908005/"
    },
    {
      "label": "Aparicio M et al. (1994) — Am J Cardiol (PK in chronic renal insufficiency)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7998585/"
    }
  ]
}
```