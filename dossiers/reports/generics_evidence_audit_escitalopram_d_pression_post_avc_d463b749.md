<!-- task_key=generics_evidence_audit:escitalopram_dépression_post_avc | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Escitalopram (Post-Stroke Depression) — Translational Evidence Audit (TIER_3)

> **Doctor-discussion summary only (`rx: true`).** No personal dosing, initiation, or tapering advice is provided. Escitalopram is FDA/EMA-approved for major depressive disorder/episodes and selected anxiety disorders; **routine post-stroke depression (PSD) prophylaxis, cognitive enhancement, and longevity/neurorecovery claims are off-label**.

## 1. Verdict: TIER_3 (Conditional / Mixed)
Escitalopram reliably lowers depressive symptom scores in established PSD, yet the largest independent acute prevention RCT (EMOTION, n=478) was neutral and **no survival, hard cardiovascular, or disability benefit is proven**. In older stroke survivors, risk-benefit hinges on QTc prolongation, bleeding on antithrombotics, hyponatremia, and SSRI-class fracture/seizure risk.

## 2. Landmark Human RCTs & Meta-Analyses
| Study (PMID) | Design & Cohort | Observed Trial Regimen | Key Result |
| --- | --- | --- | --- |
| Robinson 2008 (18505948, *JAMA*) | Multisite DB-RCT + open PST, n=176 non-depressed ≤3 mo post-stroke, 12 mo | 10 mg/d (<65 y) or 5 mg/d (≥65 y) vs placebo vs PST | PSD incidence 22.4% placebo vs 8.5% escitalopram (placebo vs escitalopram adj. HR 4.5, 95% CI 2.4-8.2, p<0.001) |
| Jorge 2010 (20124118, *Arch Gen Psychiatry*) | 3-arm RCT, n=129 ≤3 mo post-stroke, 12 mo | Escitalopram (n=43) vs placebo (n=45) vs PST (n=41) | RBANS total +10.0 vs +3.1 (p<0.01); delayed memory +11.3 vs +2.5; executive tests null |
| Kim 2017 — EMOTION (28012485, *Lancet Psychiatry*) | 17-center DB-RCT, n=478 acute stroke ≤21 d (FAS n=405), 3 mo | 10 mg/d oral vs placebo | **Neutral primary endpoint**: MADRS ≥16 in 13% vs 13% (OR 1.00, 95% CI 0.56-1.80, p>0.99); diarrhea 4% vs 1% |
| Robinson 2017 (28029510, *Am J Geriatr Psychiatry*) | 8-10 y follow-up, n=122 from 12-mo trial | Prior 12-mo escitalopram, PST, or placebo | **PST** prolonged time to death independently; **escitalopram did not** |
| Feng 2022 (35228575, *Sci Rep*) | SR/MA, 11 RCTs, n=1,374 | Trial escitalopram arms vs controls | Depression SMD -1.25 (-1.82 to -0.68, p<0.001); PSD RR 0.52 (0.29-0.91, p=0.007); motor/drowsiness fragile |
| Legg 2021 (34780067, *Cochrane*) | SSRI SR/MA, 76 RCTs, n=13,029 (low-RoB pool fluoxetine-led) | Any SSRI ≤12 mo post-stroke | Little/no disability difference; fractures **RR 2.35 (1.62-3.41)**; seizures **RR 1.40 (1.00-1.98)** |

**Rebound caveat:** Prior 18-mo follow-up noted increased depression after stopping prophylactic escitalopram (28029510).

## 3. Pharmacokinetics, CYP2C19 & Special Populations
- **PK:** Mean terminal half-life ~27-32 h; hepatic metabolism via **CYP2C19** (major), CYP3A4, and CYP2D6.
- **Age/organs:** Adults ≥65 y have ~50% longer half-life and higher exposure; hepatic impairment lowers clearance (FDA recommended dose/cap: 10 mg/d in both). No adjustment in mild-moderate renal impairment; severe (CrCl <20 mL/min) lacks PK data (caution).
- **Interactions & PGx:** Omeprazole raises AUC ~51%, cimetidine ~72% (FDA label). **CPIC 2023 (37032427):** CYP2C19 poor metabolizers warrant an alternative or 50% lower maintenance dose; ultrarapid metabolizers warrant an alternative.

## 4. Contraindications, Safety & Lab Monitoring
- **Contraindications:** Hypersensitivity; irreversible/reversible MAOIs (moclobemide, linezolid—serotonin syndrome); pimozide; EMA additionally contraindicates known QTc prolongation, congenital long QT, or concomitant QT-prolonging drugs (class IA/III antiarrhythmics, haloperidol, moxifloxacin).
- **Key stroke risks:** Dose-dependent QTcF prolongation (FDA: +4.5 ms at 10 mg; +10.7 ms at 30 mg). Hyponatremia/SIADH in hospitalized PSD (39623741, n=401): **38.3%** escitalopram vs **33.6%** sertraline (median Na+ drop 5 mmol/L; mostly mild; multivariate model p=0.353). Platelet-mediated bleeding compounded by aspirin, P2Y12 inhibitors, anticoagulants, or NSAIDs. Class fractures (RR 2.35) and seizures (RR 1.40) (34780067).
- **Monitoring for clinician review:** Electrolytes (**Na+, K+, Mg2+**, recheck early in older/diuretic-treated patients), **creatinine/eGFR**, **LFTs**, **CBC/bleeding signs**, **ECG/QTc** when cardiac risks/interactions exist, plus post-stroke **HbA1c and lipids**.

## 5. Clinical Takeaway
In **established PSD** meeting MDD criteria, escitalopram is a validated off-patent SSRI option alongside sertraline and PST. For **routine prophylaxis or longevity** in non-depressed stroke survivors, evidence does not support broad exposure given EMOTION's null endpoint, absent disability/mortality gains, and QTc, bleeding, hyponatremia, and fracture hazards.

```json
{
  "id": "escitalopram_d_pression_post_avc",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Escitalopram (dépression post-AVC)",
  "name_en": "Escitalopram (post-stroke depression)",
  "subtitle_fr": "ISRS générique hors brevet — symptomatique dans la dépression post-AVC ; prévention et longévité non établies",
  "subtitle_en": "Off-patent generic SSRI — symptomatic relief in post-stroke depression; prevention & longevity unproven",
  "verdict_fr": "Preuves conditionnelles (Tier 3) : utile sur les symptômes dépressifs constitués, essai de prévention majeur neutre, aucun gain démontré de mortalité ou de handicap",
  "verdict_en": "Conditional evidence (Tier 3): improves established depressive symptoms, largest prevention RCT neutral, no proven mortality or disability benefit",
  "profile_fr": "L'escitalopram est l'énantiomère S actif du citalopram, un inhibiteur sélectif de la recapture de la sérotonine (ISRS) hors brevet sur prescription (Rx). Dans la dépression post-AVC (DPAVC), il cible la neurotransmission sérotoninergique et pourrait moduler la neuroplasticité précoce, mais ne constitue pas un géroprotecteur validé. Statut réglementaire : autorisé (FDA/EMA) dans l'épisode dépressif majeur et certains troubles anxieux, mais la prévention systématique de la DPAVC et l'amélioration cognitive post-AVC sont strictement hors AMM. Résumé destiné à une discussion médicale uniquement, jamais à l'automédication.",
  "profile_en": "Escitalopram is the active S-enantiomer of citalopram, an off-patent prescription-only (Rx) selective serotonin reuptake inhibitor (SSRI). In post-stroke depression (PSD), it targets serotonergic signaling and may modestly influence early neuroplasticity, but it is not a validated geroprotector. Regulatory status: FDA/EMA-approved for major depressive disorder/episodes and selected anxiety disorders, while routine PSD prophylaxis and post-stroke cognitive enhancement are strictly off-label. This synthesis supports physician discussion only and never constitutes personal treatment advice.",
  "dose_form_fr": "Forme pharmaceutique orale Rx (comprimés pelliculés, solution buvable) ; aucune posologie personnelle n'est recommandée ici. Régimes observés uniquement dans les essais publiés : 10 mg/j (< 65 ans) ou 5 mg/j (≥ 65 ans) pendant 12 mois en prévention post-AVC (Robinson 2008, JAMA) ; 10 mg/j pendant 3 mois dans l'essai EMOTION ≤ 21 jours post-AVC (Kim 2017). Référentiels officiels (discussion médicale) : 10 mg/j est le plafond recommandé chez le sujet ≥ 65 ans et l'insuffisant hépatique (FDA). L'arrêt brutal expose à un rebond dépressif ou un syndrome de sevrage, justifiant une décroissance médicalement encadrée.",
  "dose_form_en": "Prescription oral formulations (tablets, oral solution); no personal dosing is advised here. Regimens observed strictly in published trials: 10 mg/day (<65 y) or 5 mg/day (≥65 y) for 12 months in post-stroke prophylaxis (Robinson 2008, JAMA); 10 mg/day for 3 months in EMOTION within 21 days of acute stroke (Kim 2017). Official labeling context for clinicians: 10 mg/day is the recommended dose/cap for adults ≥65 y and hepatic impairment (FDA). Abrupt discontinuation risks withdrawal symptoms and late-onset PSD rebound, requiring clinician-supervised tapering.",
  "safety_fr": "Contre-indications majeures (FDA/EMA) : hypersensibilité, IMAO irréversibles ou réversibles (moclobémide, linézolide — syndrome sérotoninergique), pimozide, et (EMA) allongement connu du QTc, syndrome du QT long congénital ou co-administration de médicaments prolongeant le QTc (antiarythmiques IA/III, halopéridol, moxifloxacine). Risques critiques post-AVC : allongement dose-dépendant du QTcF (+4,5 ms à 10 mg ; +10,7 ms à 30 mg, étude FDA) ; saignements liés à l'agrégation plaquettaire (majorés par aspirine, AINS, anticoagulants) ; hyponatrémie/SIADH fréquente (38,3 % sous escitalopram vs 33,6 % sertraline, baisse médiane 5 mmol/L, cohorte n=401) ; fractures (RR 2,35) et convulsions (RR 1,40) en méta-analyse de classe ISRS. Surveillance biologique/clinique : ionogramme (Na+, K+, Mg2+), créatinine/DFGe, bilan hépatique, NFS/saignements, HbA1c/lipides vasculaires de suivi AVC et ECG/QTc si facteurs de risque.",
  "safety_en": "Major contraindications (FDA/EMA): hypersensitivity, irreversible/reversible MAOIs (moclobemide, linezolid—serotonin syndrome), pimozide, and (EMA) known QTc prolongation, congenital long QT syndrome, or concomitant QT-prolonging drugs (class IA/III antiarrhythmics, haloperidol, moxifloxacin). Key post-stroke risks: dose-dependent QTcF prolongation (+4.5 ms at 10 mg; +10.7 ms at 30 mg, FDA study); platelet-mediated bleeding (amplified by aspirin, NSAIDs, anticoagulants); frequent hyponatremia/SIADH (38.3% escitalopram vs 33.6% sertraline, median Na+ drop 5 mmol/L, n=401 cohort); SSRI-class fractures (RR 2.35) and seizures (RR 1.40). Clinical/lab monitoring: Na+, K+, Mg2+, creatinine/eGFR, LFTs, CBC/bleeding vigilance, routine vascular lipids/HbA1c post-stroke, and ECG/QTc when risk factors exist.",
  "human_evidence_fr": "Preuves humaines hétérogènes. En prévention : Robinson 2008 (JAMA, n=176, 12 mois) rapporte moins de DPAVC vs placebo (8,5 % vs 22,4 % ; placebo vs escitalopram : HR ajusté 4,5, IC 95 % 2,4-8,2, p<0,001), mais l'essai multicentrique EMOTION (Kim 2017, Lancet Psychiatry, n=478, 3 mois) est neutre sur son critère principal MADRS ≥16 (13 % vs 13 %, OR 1,00, IC 95 % 0,56-1,80, p>0,99). Cognition : amélioration RBANS total (+10,0 vs +3,1) et mémoire différée (+11,3 vs +2,5, Jorge 2010, n=129) sans effet exécutif. Méta-analyse DPAVC : baisse des scores dépressifs (11 ECR, n=1 374 ; DMS -1,25, IC 95 % -1,82 à -0,68 ; RR incidence 0,52), effet moteur fragile (Feng 2022). Mortalité à 8-10 ans : prolongée par la thérapie de résolution de problèmes, pas par l'escitalopram (Robinson 2017, n=122). Cochrane 2021 (76 ECR, n=13 029, dominé par fluoxétine) : peu ou pas d'effet sur le handicap post-AVC.",
  "human_evidence_en": "Human evidence is mixed. Prevention: Robinson 2008 (JAMA, n=176, 12 mo) showed lower incident PSD vs placebo (8.5% vs 22.4%; placebo vs escitalopram adj. HR 4.5, 95% CI 2.4-8.2, p<0.001), yet the larger multicenter EMOTION RCT (Kim 2017, Lancet Psychiatry, n=478, 3 mo) was neutral on its primary MADRS ≥16 endpoint (13% vs 13%; OR 1.00, 95% CI 0.56-1.80, p>0.99). Cognition: RBANS total (+10.0 vs +3.1) and delayed memory (+11.3 vs +2.5) improved (Jorge 2010, n=129), without executive gains. PSD meta-analysis: lower depression scores (11 RCTs, n=1,374; SMD -1.25, 95% CI -1.82 to -0.68; incidence RR 0.52), fragile motor signal (Feng 2022). 8-10y mortality: prolonged by problem-solving therapy, not escitalopram (Robinson 2017, n=122). Cochrane 2021 (76 RCTs, n=13,029, low-RoB pool fluoxetine-led): little to no disability benefit.",
  "pk_liver_fr": "Demi-vie d'élimination terminale ~27-32 h (administration quotidienne). Métabolisme principalement hépatique via CYP2C19 (majeur), CYP3A4 et CYP2D6. Interactions CYP2C19 notables : l'oméprazole augmente l'ASC d'environ 51 % et la cimétidine d'environ 72 % (étiquetage FDA). Pharmacogénétique CPIC 2023 (Bousman) : métaboliseurs lents CYP2C19 exposés à un surdosage relatif (envisager une alternative ou réduction de 50 % de la dose d'entretien) ; métaboliseurs ultrarapides exposés à un échec (alternative recommandée). Insuffisance hépatique : clairance réduite, plafond recommandé 10 mg/j. Sujet ≥ 65 ans : demi-vie augmentée de ~50 %, exposition accrue. Insuffisance rénale : aucun ajustement léger à modéré ; données absentes si DFG/ClCr sévère (< 20 mL/min), prudence requise.",
  "pk_liver_en": "Terminal elimination half-life is ~27-32 h (supports once-daily dosing). Primarily hepatic metabolism via CYP2C19 (major), CYP3A4, and CYP2D6. Notable CYP2C19 interactions: omeprazole increases AUC by ~51% and cimetidine by ~72% (FDA label). CPIC 2023 pharmacogenetics (Bousman): CYP2C19 poor metabolizers face elevated exposure (consider alternative or 50% maintenance dose reduction); ultrarapid metabolizers risk subtherapeutic levels (alternative recommended). Hepatic impairment: reduced clearance, 10 mg/day cap recommended. Adults ≥65 y: half-life prolonged ~50% with higher exposure. Renal impairment: no adjustment mild-to-moderate; severe (CrCl <20 mL/min) lacks PK data—use with caution.",
  "pmids": [
    "18505948",
    "20124118",
    "28012485",
    "28029510",
    "34780067",
    "35228575",
    "39623741",
    "37032427"
  ],
  "refs": [
    {
      "label": "FDA Lexapro Prescribing Information (2017, PDF)",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2017/021323s047lbl.pdf"
    },
    {
      "label": "CPIC Guideline: CYP2C19 & SSRIs (Bousman 2023)",
      "url": "https://cpicpgx.org/guidelines/guideline-for-selective-serotonin-reuptake-inhibitors-and-cyp2d6-and-cyp2c19/"
    },
    {
      "label": "PubMed 18505948 — Robinson et al., JAMA 2008",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18505948/"
    },
    {
      "label": "PubMed 28012485 — Kim et al., Lancet Psychiatry 2017",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28012485/"
    },
    {
      "label": "PubMed 34780067 — Legg et al., Cochrane 2021",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34780067/"
    },
    {
      "label": "PubMed 35228575 — Feng et al., Sci Rep 2022",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35228575/"
    }
  ]
}
```