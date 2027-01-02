<!-- task_key=generics_evidence_audit:bisoprolol | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence Verdict: TIER_3 (Indication-Specific CV Generic — Not a Longevity Drug)

**Scope:** Doctor-discussion summary only (`rx: true`). Contains **no** personal dosing, titration, or discontinuation advice.

### 1. Why TIER_3?
Bisoprolol is an off-patent, highly β₁-selective beta-blocker (no ISA or membrane-stabilizing activity). In **sinus-rhythm HFrEF**, it yields major, replicated mortality reduction. **Outside HFrEF**, there is **no evidence of longevity or healthspan extension**:
- Zero RCTs test bisoprolol in healthy, normotensive adults for lifespan or biological aging, and it does not target canonical aging pathways (mTOR, AMPK, senolysis).
- Contemporary post-MI trials refute routine lifelong use when LVEF is preserved (≥50%).
- First-line hypertension (HTN) class data show inferior stroke protection and higher incident diabetes risk versus ACEi/ARB/CCB alternatives.

### 2. Landmark Human RCTs & Meta-Analyses
- **CIBIS-II (1999, *Lancet*, PMID 10023943):** Double-blind RCT (n=2,647; NYHA III–IV, LVEF ≤35%, diuretics/ACEi), stopped early (mean 1.3 yr). All-cause death: 11.8% (156) vs 17.3% (228), **HR 0.66 (95% CI 0.54–0.81, p<0.0001)**; sudden death: 3.6% vs 6.3%, **HR 0.56 (0.39–0.80, p=0.0011)**. Prior CIBIS-I (1994, n=641) was underpowered (RR 0.80, p=0.22); CIBIS-III (2005, n=1,010) showed comparable composite outcomes for bisoprolol-first vs enalapril-first (ITT HR 0.94, 0.77–1.16), though per-protocol noninferiority was not formally met.
- **HF + AF IPD (Kotecha et al., 2014, *Lancet*, PMID 25193873):** Ten HF RCTs (n=18,254; mean 1.5 yr). Mortality fell in **sinus rhythm** (n=13,946; **HR 0.73, 0.67–0.80, p<0.001**) but **not AF** (n=3,066; **HR 0.97, 0.83–1.14, p=0.73**; p-interaction=0.002).
- **Post-MI Without HFrEF:**
  - **REDUCE-AMI (2024, *N Engl J Med*, PMID 38587241):** Open-label RCT (n=5,020; LVEF ≥50%; metoprolol or bisoprolol vs none; median 3.5 yr). Neutral for death/MI: 7.9% vs 8.3% (**HR 0.96, 0.79–1.16, P=0.64**).
  - **BETAMI-DANBLOCK (2025, *N Engl J Med*, PMID 40888716):** Open-label RCT (n=5,574; LVEF ≥40%; median 3.5 yr). Lower death/MACE composite: 14.2% vs 16.3% (**HR 0.85, 0.75–0.98, P=0.03**), driven by recurrent MI (5.0% vs 6.7%), not death (4.2% vs 4.4%).
  - **Normal-EF Post-MI IPD (Kristensen et al., 2026, *N Engl J Med*, PMID 41211954):** Five RCTs (REBOOT, REDUCE-AMI, BETAMI, DANBLOCK, CAPITAL-RCT; n=17,801; LVEF ≥50%; median 3.6 yr). Death/MI/HF: 8.1% vs 8.3% (**HR 0.97, 0.87–1.07, P=0.54**); all-cause death **HR 1.04 (0.89–1.21)**.
  - Context: in ABYSS (2024, n=3,698, LVEF ≥40%), late interruption failed noninferiority (HR 1.16, 1.01–1.33); deprescribing warrants individual review.
- **COPD — BICS (2024, *JAMA*, PMID 38762800):** Double-blind RCT (n=515 analyzed; planned 1,574; mean FEV1 50.1%). Neutral on exacerbations: 2.03/y vs 2.01/y (**IRR 0.97, 0.84–1.13, P=0.72**); SAEs 14.5% vs 14.3%.
- **First-Line HTN Class Signal (Bangalore et al., 2007, *Am J Cardiol*, PMID 17920367):** Twelve RCTs (n=94,492; largely atenolol-driven): **+22% new-onset diabetes** (RR 1.22, 1.12–1.33), **+15% stroke**, no death/MI benefit.

### 3. Regulatory Status & Observed Trial Regimens
- **Labeling split:** US **FDA** (Zebeta) approves **hypertension only** (HFrEF is guideline-supported off-label on the US label). European **SmPCs** approve HTN, chronic stable angina, and stable chronic HF.
- **Trial regimens (context only):** CIBIS-II titrated 1.25→10 mg/day; BICS titrated 1.25→5 mg/day.

### 4. PK, Contraindications & Physician Monitoring
- **PK (Kirch et al., 1987, PMID 2887325):** ~90% bioavailability (food-independent), ~30% protein binding, dual ~50% renal unchanged / ~50% hepatic (mainly CYP3A4, minor CYP2D6) clearance to inactive metabolites. At 10 mg/day, steady-state t½ rose from **10.0 h** (healthy) to **18.5 h** (CrCl ~28 mL/min), **24.2 h** (CrCl <5 mL/min), and **13.5 h** (cirrhosis). Non-dialyzable (FDA); SmPC caps daily dose if CrCl <20 mL/min or severe hepatic impairment.
- **Contraindications:** Acute/decompensated HF, cardiogenic shock, 2nd-/3rd-degree AV block (no pacemaker), sick sinus/SA block, symptomatic bradycardia (<60 bpm, SmPC) or hypotension (SBP <100 mmHg), severe asthma/COPD, severe PAD/Raynaud's, untreated pheochromocytoma, metabolic acidosis.
- **Risks & withdrawal:** Fatigue, reduced exercise capacity, erectile dysfunction, masked hypoglycemia (except sweating), glycemic/lipid drift, **rebound angina/MI on abrupt stop** (FDA advises ≥1-week taper).
- **Labs & vitals to discuss:** eGFR/creatinine, K⁺, fasting glucose/HbA1c, lipids (HDL/TG), HR, BP, 12-lead ECG.

```json
{
  "id": "bisoprolol",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Bisoprolol",
  "name_en": "Bisoprolol",
  "subtitle_fr": "Bêtabloquant β₁-sélectif — mortalité prouvée en ICFEr, sans preuve de longévité",
  "subtitle_en": "β₁-selective beta-blocker — HFrEF survival benefit, no longevity trial evidence",
  "verdict_fr": "TIER 3 — Preuve clinique limitée à des indications cardiovasculaires ciblées (ICFEr en rythme sinusal). Aucun essai humain ne soutient un usage de longévité chez l'adulte sain ; discussion médicale uniquement.",
  "verdict_en": "TIER 3 — Proven mortality benefit restricted to targeted CV indications (HFrEF in sinus rhythm). No human RCT supports longevity use in healthy adults; physician-led indication only.",
  "profile_fr": "Générique hors brevet antagoniste β₁-adrénergique hautement cardiosélectif, sans activité sympathomimétique intrinsèque ni effet stabilisant de membrane. Il réduit la fréquence cardiaque, le débit cardiaque et la demande myocardique en oxygène. Aux États-Unis (FDA), il n'est autorisé que dans l'hypertension (hors AMM dans l'insuffisance cardiaque, bien qu'inclus dans les recommandations) ; en Europe (SmPC), il est autorisé dans l'hypertension, l'angor stable et l'insuffisance cardiaque chronique stable. Il ne cible aucun mécanisme biologique majeur du vieillissement (mTOR, sénescence) et n'a pas de données de longévité chez l'humain sain.",
  "profile_en": "Off-patent, highly cardioselective β₁-adrenergic receptor blocker lacking intrinsic sympathomimetic or membrane-stabilizing activity. It lowers heart rate, cardiac output, and myocardial oxygen demand. US FDA labeling covers hypertension only (heart failure is guideline-supported off-label in the US), while European SmPCs cover hypertension, chronic stable angina, and stable chronic heart failure. It does not target canonical aging pathways (e.g., mTOR, cellular senescence) and has no human healthy-aging or primary-prevention lifespan extension data.",
  "dose_form_fr": "Résumé exclusivement destiné à la discussion médicale — aucune posologie personnelle ni automédication. Formes commerciales : comprimés oraux de fumarate de bisoprolol (1,25 mg à 10 mg). Schémas observés dans les essais publiés : dans CIBIS-II (ICFEr), titration progressive de 1,25 mg/j jusqu'à un plafond étudié de 10 mg/j ; dans BICS (BPCO), titration de 1,25 mg/j jusqu'à 5 mg/j. Les notices réglementaires européennes limitent la dose maximale quotidienne en cas d'insuffisance rénale sévère (ClCr < 20 mL/min) ou d'atteinte hépatique sévère, et la FDA impose un sevrage progressif (≥ 1 semaine).",
  "dose_form_en": "Doctor-discussion summary only — NOT personal dosing or self-medication advice. Available forms: oral bisoprolol fumarate tablets (1.25–10 mg). Observed trial regimens (reported strictly as published study protocols): CIBIS-II (HFrEF) titrated from 1.25 mg/day up to a 10 mg/day target; BICS (COPD) titrated from 1.25 mg/day up to 5 mg/day. Regulatory labeling (SmPC) caps the studied daily maximum in severe renal (CrCl <20 mL/min) or hepatic impairment, and FDA labeling mandates gradual tapering (≥1 week) rather than abrupt cessation.",
  "safety_fr": "Contre-indications majeures : insuffisance cardiaque aiguë ou décompensée, choc cardiogénique, BAV II/III non appareillé, dysfonction sinusale, bradycardie symptomatique (< 60 bpm selon SmPC), hypotension symptomatique (PAS < 100 mmHg), asthme/BPCO sévères, artériopathie oblitérante sévère/Raynaud sévère, phéochromocytome non traité, acidose métabolique. Risques : fatigue, intolérance à l'effort, dysfonction érectile, masquage de l'hypoglycémie (hors sueurs), rebond angineux/infarctus à l'arrêt brutal. Suivi biologique et clinique à discuter : eGFR/créatinine, kaliémie (K⁺), glycémie à jeun/HbA1c, bilan lipidique (TG/HDL), FC, PA et ECG.",
  "safety_en": "Major contraindications: acute/decompensated heart failure, cardiogenic shock, 2nd-/3rd-degree AV block (no pacemaker), sick sinus syndrome, symptomatic bradycardia (<60 bpm per SmPC), symptomatic hypotension (SBP <100 mmHg), severe asthma or severe COPD, severe PAD/Raynaud's, untreated pheochromocytoma, metabolic acidosis. Key risks: fatigue, blunted exercise capacity, erectile dysfunction, masked hypoglycemia (except diaphoresis), rebound angina/MI on abrupt stop. Physician monitoring to discuss: eGFR/creatinine, K⁺, fasting glucose/HbA1c, lipids (TG/HDL), HR, BP, and 12-lead ECG.",
  "human_evidence_fr": "Aucun essai randomisé de longévité chez l'adulte sain. Preuve de mortalité majeure dans l'ICFEr en rythme sinusal : CIBIS-II (n=2 647, FEVG ≤ 35 %, 1,3 an) montre une baisse de mortalité toutes causes (11,8 % vs 17,3 %, HR 0,66 ; IC95 % 0,54–0,81 ; p<0,0001) et de mort subite (HR 0,56). La méta-analyse IPD (Kotecha 2014, n=18 254) confirme ce gain en rythme sinusal (HR 0,73) mais pas en fibrillation atriale (HR 0,97 ; p-int=0,002). Post-IDM à FEVG préservée (≥ 50 %) : REDUCE-AMI (n=5 020 ; HR 0,96) et la méta-analyse IPD NEJM 2026 (n=17 801 ; HR 0,97 ; mortalité HR 1,04) sont neutres, malgré un signal composite dans BETAMI-DANBLOCK (FEVG ≥ 40 %, HR 0,85). Dans la BPCO (BICS, n=515) : neutre (IRR 0,97). En HTA de 1re ligne (classe, Bangalore 2007, n=94 492) : diabète +22 % (RR 1,22) et AVC +15 %.",
  "human_evidence_en": "Zero healthy-adult longevity RCTs. Robust mortality benefit exists only in sinus-rhythm HFrEF: CIBIS-II (n=2,647, LVEF ≤35%, 1.3 yr) cut all-cause mortality (11.8% vs 17.3%, HR 0.66, 95% CI 0.54–0.81, p<0.0001) and sudden death (HR 0.56). IPD meta-analysis (Kotecha 2014, n=18,254) confirmed survival benefit in sinus rhythm (HR 0.73) but not AF (HR 0.97, p-int=0.002). Post-MI with preserved LVEF (≥50%): REDUCE-AMI (n=5,020; HR 0.96) and the 2026 NEJM IPD meta-analysis (n=17,801; HR 0.97; mortality HR 1.04) were neutral, despite a composite signal in BETAMI-DANBLOCK (LVEF ≥40%, HR 0.85). Non-cardiac COPD trial BICS (n=515) was neutral (IRR 0.97). First-line HTN class meta-analysis (Bangalore 2007, n=94,492): +22% new-onset diabetes (RR 1.22) and +15% stroke.",
  "pk_liver_fr": "Absorption orale quasi complète (biodisponibilité ~90 %), indépendante des repas, avec faible effet de premier passage (~10 %) et liaison protéique modérée (~30 %). Demi-vie d'élimination de 10–11 h permettant une prise quotidienne dans les protocoles cliniques, avec cinétique linéaire (2,5–100 mg) et absence de métabolites actifs. Élimination équilibrée : ~50 % excrété inchangé par voie rénale et ~50 % métabolisé par le foie (principalement CYP3A4, CYP2D6 mineur). Chez l'humain (Kirch 1987, 10 mg/j), la demi-vie passe de 10,0 h (sujets sains) à 18,5 h (ClCr 28 mL/min), 24,2 h (urémie, ClCr < 5 mL/min) et 13,5 h (cirrhose). Non dialysable selon la FDA ; prudence avec les inducteurs/inhibiteurs puissants du CYP3A4.",
  "pk_liver_en": "Near-complete oral absorption (~90% bioavailability), food-independent, low first-pass effect (~10%), and low plasma protein binding (~30%). Terminal half-life of 10–11 h supports once-daily trial dosing; pharmacokinetics are linear across 2.5–100 mg with inactive renally cleared metabolites. Balanced dual clearance: ~50% excreted unchanged renally and ~50% metabolized hepatically (mainly CYP3A4, minor CYP2D6). In Kirch 1987 (10 mg/day), t½ rose from 10.0 h (healthy) to 18.5 h (CrCl 28 mL/min), 24.2 h (uremia, CrCl <5 mL/min), and 13.5 h (cirrhosis). Non-dialyzable per FDA labeling; monitor clinical response with potent CYP3A4 modulators.",
  "pmids": [
    "10023943",
    "25193873",
    "38587241",
    "40888716",
    "41211954",
    "38762800",
    "17920367",
    "2887325"
  ],
  "refs": [
    {
      "label": "CIBIS-II (Lancet 1999) — PubMed",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10023943/"
    },
    {
      "label": "Kotecha et al. HF+AF IPD (Lancet 2014) — PubMed",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25193873/"
    },
    {
      "label": "REDUCE-AMI (NEJM 2024) — PubMed",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38587241/"
    },
    {
      "label": "Kristensen et al. Post-MI LVEF ≥50% IPD (NEJM 2026) — PubMed",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41211954/"
    },
    {
      "label": "BICS COPD RCT (JAMA 2024) — PubMed",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38762800/"
    },
    {
      "label": "Kirch et al. Bisoprolol PK (Clin Pharmacokinet 1987) — PubMed",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2887325/"
    }
  ]
}
```