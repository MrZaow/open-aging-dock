<!-- task_key=generics_evidence_audit:gabapentin_insomnie_transitoire | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Scope & Verdict — TIER_3 (Rx-Only, Doctor-Discussion Summary)

Gabapentin is an off-patent α2δ voltage-gated calcium channel ligand FDA/EMA-approved for adjunctive partial-onset seizures and neuropathic pain. Use for **transient or primary insomnia is off-label**. This summary is for clinician-patient discussion only — **never personal dosing or self-medication advice**.

**Verdict: TIER_3** — Positive short-term polysomnographic (PSG) trials in experimental transient insomnia, offset by zero longevity/mortality RCTs, off-label status, short durations, and respiratory, cognitive, and withdrawal risks.

## Human Clinical Evidence (Verified PubMed PMIDs)

- **Rosenberg 2014 (PMID 25317090)** — Multicenter DBPC single-dose PSG RCT, 5-h phase-advance transient insomnia (500 mg n=125, 250 mg n=125, placebo n=127; 30 min pre-bed). PSG WASO fell from 135.7 min (placebo) to 100.7 (250 mg) and 73.2 min (500 mg); TST rose 311.4 to 356.5 and 378.7 min; SWS rose 12.6% to 15.4% and 17.0%; stage 1 fell 15.1% to 11.8% and 10.8%. LPS unchanged; KSD quality improved; DSST/SSS showed no next-day impairment; AEs <5%.
- **Furey 2014 (PMID 25317091)** — Multicenter DBPC 28-day PSG RCT (5-h phase advance; 250 mg n=128 vs placebo n=128). WASO fell Day 1 (107.0 vs 149.1 min, p≤0.001) and Day 28 (113.6 vs 152.3 min, p=0.002); TST rose (Day 1: 347.6 vs 283.9; Day 28: 335.3 vs 289.1 min, p≤0.001). Home-use WASO improved; headache/somnolence most common; no next-day impairment.
- **Lo 2010 (PMID 20124884)** — Small pre-post study in primary insomnia (n=18, ≥4 wk; dose/placebo arm not reported in abstract). Higher sleep efficiency and SWS, lower WASO and arousal index, lower morning prolactin.
- **Foldvary-Schaefer 2002 (PMID 12460250)** — Healthy adults (n=10 vs n=9 controls), titrated to 1,800 mg/d (one at 1,500 mg/d due to dizziness): higher SWS vs baseline; ESS unchanged.
- **Liu 2017 (PMID 28769860)** — Meta-analysis, 26 DBPC RCTs (n=4,684), sleep disturbance in **medical illness**: improved 5/6 composite endpoints (CE1 SMD 0.50 [0.28–0.71]; CE2 SMD −0.53 [−0.77 to −0.30]), but worse tolerability (RR 1.38 [1.08–1.76]) with high discontinuation/withdrawal near ~1,800 mg/d.

## Observed Trial Regimens (Context Only)

Transient insomnia RCTs studied single-dose **250 mg / 500 mg** (PMID 25317090) and **250 mg nightly × 28 days** (PMID 25317091), 30 min pre-bedtime. Studies up to ~1,800 mg/d (PMID 12460250, 28769860) showed worse tolerability. Prescribing requires a physician assessing renal function and co-medications.

## Safety, Contraindications & Aging Risks

- **Respiratory Depression & COPD**: Dec 2019 FDA warning flags severe respiratory depression with opioids/CNS depressants, older age, or lung disease. Matched Quebec COPD cohort (Rahman 2024, PMID 38224592): severe exacerbation HR 1.39 [1.29–1.50].
- **Dementia / MCI Signal**: TriNetX matched cohort in chronic low back pain (Eghrari 2026, PMID 40639955; n=26,416): ≥6 Rx linked to dementia (RR 1.29 [1.18–1.40]) and MCI (RR 1.85 [1.63–2.10]); ages 18–64 showed dementia RR 2.10 and MCI RR 2.50; higher with ≥12 Rx (observational, non-causal).
- **Falls Nuance (≥65 y)**: Target trial emulation vs duloxetine (Chaitoff 2025, PMID 39761587; n=57,086) found lower fall-related visits (HR 0.52 [0.43–0.64]) and similar severe falls; sedation/ataxia remains clinically relevant in frail elders.
- **Contraindications/Warnings**: Hypersensitivity; caution/avoidance with opioids, benzodiazepines, alcohol, severe COPD/untreated sleep apnea, misuse history, pregnancy/lactation. Never stop abruptly (withdrawal/seizure risk). Anticonvulsant suicidality class warning applies.

## Pharmacokinetics & Monitoring

Saturable L-amino acid absorption (~60% bioavailability at 300 mg TID; ~33–35% near 3,600 mg/d), Tmax ~3–4 h, <3% protein binding, **no appreciable hepatic metabolism (no CYP450 interactions)**, 100% unchanged **renal excretion** (t1/2 5–7 h normal kidney function; prolonged in CKD). **Monitoring**: baseline/periodic **creatinine/eGFR (CrCl)** is essential, plus respiratory, cognitive, mood, gait/fall, edema, and weight checks. Lipids/HbA1c/K+ are not drug-specific mandatory labs.

## Evidence Gaps

No human longevity, mortality, or healthspan RCTs exist. Phase-advance models may not generalize to chronic insomnia or frail elders; head-to-head trials vs CBT-I or approved hypnotics are lacking.

```json
{
  "id": "gabapentin_insomnie_transitoire",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Gabapentine (insomnie transitoire)",
  "name_en": "Gabapentin (transient insomnia)",
  "subtitle_fr": "Ligand α2δ hors AMM — signal PSG court terme, vigilance respiratoire et cognitive",
  "subtitle_en": "Off-label α2δ ligand — short-term PSG signal, respiratory and cognitive cautions",
  "verdict_fr": "Tier 3 · Signal PSG transitoire, non validé longévité (Rx hors AMM)",
  "verdict_en": "Tier 3 · Transient PSG signal, unvalidated for longevity (off-label Rx)",
  "profile_fr": "Médicament sur ordonnance (hors brevet), ligand des sous-unités α2δ des canaux calciques voltage-dépendants (sans liaison directe aux récepteurs GABA_A/GABA_B). Approuvé FDA/EMA pour certaines épilepsies partielles et douleurs neuropathiques, mais hors AMM pour l'insomnie transitoire ou chronique. Contrairement aux hypnotiques GABAergiques classiques, il augmente le sommeil lent profond (SWS) dans plusieurs études polysomnographiques. Aucun essai de longévité ou de mortalité n'existe : son usage se discute exclusivement avec un médecin.",
  "profile_en": "Off-patent prescription drug binding α2δ subunits of voltage-gated calcium channels (no direct GABA_A/GABA_B binding). FDA/EMA-approved for adjunctive partial-onset seizures and neuropathic pain, but off-label for transient or chronic insomnia. Unlike classic GABAergic hypnotics, it increases slow-wave sleep (SWS) across multiple polysomnographic studies. No longevity or mortality trials exist; any clinical consideration is strictly doctor-led.",
  "dose_form_fr": "Schémas observés dans les essais uniquement (aucun conseil de posologie personnelle) : forme orale (gélules/comprimés). Dans deux ECR multicentriques sur l'insomnie transitoire expérimentale (avance de phase de 5 h), les schémas testés étaient de 250 mg ou 500 mg en prise unique (PMID 25317090) et 250 mg/jour pendant 28 jours (PMID 25317091), pris 30 min avant le coucher. Des études sur volontaires sains ou maladies médicales ont testé jusqu'à ~1 800 mg/j avec une tolérance nettement dégradée (PMID 12460250, 28769860). Toute prescription relève du médecin selon la fonction rénale (DFG/ClCr).",
  "dose_form_en": "Observed trial regimens only (NOT personal dosing advice): oral capsules/tablets. In two multicenter phase-advance (5 h) transient insomnia RCTs, studied regimens were single-dose 250 mg or 500 mg (PMID 25317090) and 250 mg nightly for 28 days (PMID 25317091), administered 30 min before bedtime. Healthy-adult and medical-illness trials explored regimens up to ~1,800 mg/day with substantially worse tolerability (PMID 12460250, 28769860). Prescribing decisions belong solely to a clinician adjusted for renal function (eGFR/CrCl).",
  "safety_fr": "Contre-indication : hypersensibilité. Avertissement FDA (2019) de dépression respiratoire grave (opioïdes, benzodiazépines, alcool, BPCO, sujets âgés) ; cohorte BPCO : HR 1,39 [1,29–1,50] d'exacerbation sévère (PMID 38224592). Cohorte observationnelle TriNetX : association entre ≥6 prescriptions et démence (RR 1,29 ; 2,10 chez 18–64 ans) et MCI (RR 1,85) sans preuve causale (PMID 40639955). Chutes (≥65 ans) : risque moindre vs duloxétine en essai émulé (HR 0,52), sans différence sur les chutes graves (PMID 39761587). Effets indésirables : somnolence, vertiges, ataxie, œdèmes, risque d'abus et de sevrage (ne jamais arrêter brutalement). Surveillance : créatinine/DFG (essentiel), respiration, cognition, humeur/risque suicidaire ; bilans lipidique/HbA1c/K+ non spécifiques mais possibles selon terrain.",
  "safety_en": "Contraindication: hypersensitivity. FDA 2019 warning for serious respiratory depression (opioids, benzodiazepines, alcohol, COPD, older adults); COPD cohort showed severe exacerbation HR 1.39 [1.29–1.50] (PMID 38224592). Retrospective TriNetX cohort linked ≥6 prescriptions to higher dementia (RR 1.29; 2.10 in ages 18–64) and MCI (RR 1.85), non-causal (PMID 40639955). In ≥65 y active-comparator emulation, falls were lower vs duloxetine (HR 0.52) with similar severe falls (PMID 39761587). AEs: somnolence, dizziness, ataxia, edema, misuse potential, and withdrawal (never stop abruptly). Monitoring: creatinine/eGFR (essential), breathing, cognition, mood/suicidality; lipids/HbA1c/K+ are not drug-specific mandates.",
  "human_evidence_fr": "Deux ECR multicentriques en double aveugle vs placebo (insomnie transitoire expérimentale, avance de phase de 5 h) sont positifs en PSG. Prise unique 250/500 mg (n=377, PMID 25317090) : WASO réduit (135,7 vs 100,7 et 73,2 min), TST accru (311,4 vs 356,5 et 378,7 min), SWS accru (12,6 % vs 15,4 % et 17,0 %), latence inchangée, sans altération DSST/SSS. À 28 jours (250 mg, n=256, PMID 25317091) : WASO réduit (J1 : 107,0 vs 149,1 ; J28 : 113,6 vs 152,3 min, p=0,002). Autres données : petite étude pré-post en insomnie primaire sans placebo rapporté (n=18, PMID 20124884), volontaires sains (PMID 12460250) et méta-analyse maladies médicales (26 ECR, n=4 684, PMID 28769860) montrant une efficacité mais une tolérance dégradée (RR 1,38). Aucun essai longévité.",
  "human_evidence_en": "Two multicenter double-blind placebo-controlled PSG RCTs (experimental 5-h phase-advance transient insomnia) were positive. Single-dose 250/500 mg (n=377, PMID 25317090) cut WASO (135.7 vs 100.7 and 73.2 min), raised TST (311.4 vs 356.5 and 378.7 min), and raised SWS (12.6% vs 15.4% and 17.0%), with unchanged latency and no next-day DSST/SSS impairment. Over 28 days (250 mg, n=256, PMID 25317091), WASO remained lower (Day 1: 107.0 vs 149.1; Day 28: 113.6 vs 152.3 min, p=0.002). Supporting data: small pre-post primary-insomnia study without a reported placebo arm (n=18, PMID 20124884), healthy adults (PMID 12460250), and a 26-RCT medical-illness meta-analysis (n=4,684, PMID 28769860) showing efficacy but worse tolerability (RR 1.38). Zero longevity RCTs.",
  "pk_liver_fr": "Absorption intestinale saturable non linéaire via transporteur d'acides L-aminés : biodisponibilité ~60 % à 300 mg 3×/j, chutant à ~33–35 % vers 3 600 mg/j. Tmax ~3–4 h ; liaison aux protéines plasmatiques <3 %. Aucun métabolisme hépatique appréciable et aucune induction/inhibition des cytochromes CYP450 (faible risque d'interaction métabolique hépatique). Élimination à 100 % rénale sous forme inchangée par filtration glomérulaire : demi-vie d'élimination 5–7 h si fonction rénale normale, fortement prolongée en insuffisance rénale (adaptation stricte selon ClCr/DFG indispensable).",
  "pk_liver_en": "Saturable, non-linear intestinal absorption via L-amino acid transport: bioavailability ~60% at 300 mg TID, dropping to ~33–35% near 3,600 mg/day. Tmax ~3–4 h; plasma protein binding <3%. No appreciable hepatic metabolism and no CYP450 induction or inhibition (minimal hepatic metabolic drug interactions). Excreted 100% unchanged renally via glomerular filtration: half-life 5–7 h with normal kidney function, markedly prolonged in renal impairment (strict CrCl/eGFR adjustment required).",
  "pmids": [
    "25317090",
    "25317091",
    "20124884",
    "12460250",
    "28769860",
    "38224592",
    "39761587",
    "40639955"
  ],
  "refs": [
    {
      "label": "Rosenberg 2014 — J Clin Sleep Med (Single-Dose RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25317090/"
    },
    {
      "label": "Furey 2014 — J Clin Sleep Med (28-Day RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25317091/"
    },
    {
      "label": "Lo 2010 — Clin Neuropharmacol (Primary Insomnia)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20124884/"
    },
    {
      "label": "Liu 2017 — Front Neurol (26-RCT Meta-Analysis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28769860/"
    },
    {
      "label": "Rahman 2024 — Ann Intern Med (COPD Cohort)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38224592/"
    },
    {
      "label": "Eghrari 2026 — Reg Anesth Pain Med (Dementia/MCI)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40639955/"
    }
  ]
}
```