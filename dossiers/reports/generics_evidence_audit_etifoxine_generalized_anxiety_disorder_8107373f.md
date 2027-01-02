<!-- task_key=generics_evidence_audit:etifoxine_generalized_anxiety_disorder | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Etifoxine (Generalized Anxiety Disorder) — Translational Evidence Audit

**Disclaimer:** Prescription-only (Rx) translational summary for physician discussion ONLY — never personal dosing, prescribing, or self-medication advice.

## 1. Regulatory Status & Mechanism
- **Regulatory status:** Etifoxine hydrochloride (benzoxazine, *Stresam®*) has been approved in France since 1979 for psychosomatic manifestations of anxiety (PMID 26588183). No FDA-approved product appears in openFDA Drugs@FDA (HTTP 404). Use for chronic DSM-5 Generalized Anxiety Disorder (GAD) is off-label relative to the approved French indication, and no jurisdiction licenses etifoxine for longevity.
- **Mechanism:** Dual GABAergic modulation — direct positive binding at GABAA β2/β3 subunits (incomplete reversal by flumazenil) and indirect neurosteroid synthesis via mitochondrial 18 kDa TSPO (PMID 25589941, PMID 31308671). Preclinical neuroprotective/anti-inflammatory data lack human geroprotective translation.

## 2. Landmark Human Trials (Observed Trial Regimens Only)
- **GAD with somatic symptoms (PMID 41763071 — Prabhakar et al., *J Anxiety Disord*, 2026):** Phase 3 double-blind, double-dummy RCT (n = 260, ages 18–65 y) comparing etifoxine 50 mg TID vs alprazolam 0.5 mg TID for 4 weeks. Day-28 HAM-A change was −13.5 (SD 4.21) vs −13.4 (SD 4.64; adj. diff −0.18, 95% CI −1.08 to 0.72), confirming non-inferiority. Mild TEAEs: 10% vs 7.7%. Limitations: no placebo arm, 4-week duration.
- **Anxiety disorders, 12 weeks (PMID 33009629 — Vicente et al., *Psychopharmacology*, 2020):** Double-blind RCT (n = 179 DSM-IV anxiety disorders, ages 18–64 y), etifoxine 150 mg/day vs clonazepam 1 mg/day (TID) for 12 weeks (24-week follow-up). Non-inferior on imputed HAM-A at week 12 (SMD 0.407, 95% CI 0.069–0.746) and week 24 (SMD 0.484, 95% CI 0.163–0.806); fewer UKU side effects (SMD 0.58, 95% CI 0.287–0.889). Limitations: no placebo arm, high attrition (87/179 completed week 12; 70 at week 24).
- **Adjustment disorder with anxiety (ADWA):**
  - *PMID 25620535 (Stein et al., Adv Ther, 2015; Biocodex-sponsored):* Double-blind RCT (n = 202; 177 completers), etifoxine 150 mg/day vs alprazolam 1.5 mg/day × 28 days + 1-week withdrawal. Day-28 HAM-A favored alprazolam (diff 1.78, 90% CI 0.23–3.33), while day 28–35 change favored etifoxine (p = 0.019).
  - *PMID 16625522 (Nguyen et al., Hum Psychopharmacol, 2006):* Double-blind RCT (n = 191), etifoxine 50 mg TID vs lorazepam 0.5–0.5–1 mg/day × 28 days. Non-inferior HAM-A reduction (54.6% vs 52.3%, p = 0.0006); lower 1-week post-stop rebound anxiety (1 vs 8, p = 0.034).
- **Elderly cognition & fMRI biomarkers:** Single-dose etifoxine 100 mg in 30 healthy adults aged 65–75 y (PMID 30135030 — Deplanque et al., 2018) preserved alertness (RTI 744 ± 146 ms vs placebo 770 ± 153 ms, p = 1.00), whereas lorazepam 2 mg impaired it (957 ± 251 ms, p < 0.0001). Five-day etifoxine in 34 healthy adults (PMID 38822128 — Wein et al., 2024) avoided alprazolam-associated sedation and resting-state fMRI network disruption.

## 3. Pharmacokinetics, Safety & Lab Monitoring
- **PK (PMID 31308671):** ~90% bioavailability (single 150 mg oral dose), Tmax 2–3 h, 88–95% plasma protein binding, rapid hepatic metabolism to active diethyl-etifoxine (crosses placenta). Half-life ~6 h (parent) and ~20 h (active metabolite); excreted mainly in urine as metabolites and partly in bile.
- **Severe adverse signals:** French pharmacovigilance (PMID 26588183 — Cottin et al., 2016; 350 ICSRs, 35% serious) logged 24 severe toxidermias (DRESS n = 5, erythema multiforme n = 10, Stevens-Johnson syndrome n = 5), 7 vasculitis/serum-sickness-like reactions, 34 liver disorders (25 acute hepatitis, 16 cytolytic), 16 reversible metrorrhagia, and 3 biopsy-proven microscopic colitis cases. Moch et al. (PMID 22633197; 18 hepatitis cases, median onset 18 days, range 11–61 d) included 1 fulminant liver-transplant case (co-exposed to lisinopril/HCTZ). A 2026 systematic review (PMID 42517880) also implicates etifoxine in microscopic colitis resolving on withdrawal.
- **Contraindications (PMID 25589941):** Shock, myasthenia gravis, severe hepatic or renal impairment, severe respiratory failure, age < 18 y, hypersensitivity, galactosemia; avoid alcohol.
- **Monitoring:** Baseline/episodic LFTs (ALT, AST, ALP, bilirubin) and renal panel (eGFR/creatinine); CBC with differential if rash/fever; immediate discontinuation for jaundice, SCARs, or persistent watery diarrhea.

## 4. Verdict — TIER_3
Short-term active-comparator RCTs show non-inferiority to benzodiazepines with superior cognitive/rebound profiles, but absent placebo-controlled chronic GAD trials, zero human longevity endpoints, non-FDA-approved status, and rare severe DILI/SCARs/microscopic colitis preclude routine chronic or geroprotective use.

```json
{
  "id": "etifoxine_generalized_anxiety_disorder",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Étifoxine (Trouble anxieux généralisé)",
  "name_en": "Etifoxine (Generalized Anxiety Disorder)",
  "subtitle_fr": "Benzoxazine Rx à double action GABA/TSPO — épargne cognitive vs benzodiazépines, mais signaux hépatiques et cutanés rares",
  "subtitle_en": "Dual GABA/TSPO Rx benzoxazine — cognitive-sparing vs benzodiazepines, but rare severe hepatic and cutaneous risks",
  "verdict_fr": "Preuves limitées / prudence (hors AMM TAG et sans donnée longévité)",
  "verdict_en": "Limited / cautionary evidence (off-label for GAD; no longevity data)",
  "profile_fr": "L'étifoxine (Stresam®) est un anxiolytique non benzodiazépinique (benzoxazine) autorisé en France depuis 1979 pour les manifestations psychosomatiques de l'anxiété, sans approbation FDA aux États-Unis (openFDA 404). Son profil repose sur une double action : modulation allostérique directe des récepteurs GABA-A (sous-unités β2/β3) et stimulation indirecte de la neurostéroïdogenèse via la protéine TSPO 18 kDa. Dans un contexte de discussion médicale, son intérêt éventuel est l'anxiolyse à court terme avec moins de sédation et de rebond que les benzodiazépines. Son usage dans le trouble anxieux généralisé (TAG) chronique reste hors AMM française et sans aucune preuve humaine de longévité.",
  "profile_en": "Etifoxine (Stresam®) is a non-benzodiazepine benzoxazine anxiolytic approved in France since 1979 for psychosomatic manifestations of anxiety, with no FDA-approved product listed in openFDA (HTTP 404). It acts through a dual mechanism: direct positive modulation of GABAA β2/β3 subunits (incompletely reversed by flumazenil) and indirect endogenous neurosteroid synthesis via mitochondrial 18 kDa TSPO. For physician discussion only, its main clinical rationale is short-term anxiolysis with less sedation, cognitive drag, or withdrawal rebound than benzodiazepines. Chronic generalized anxiety disorder (GAD) remains off-label relative to the French indication, and no human longevity or healthspan evidence exists.",
  "dose_form_fr": "Information documentaire uniquement (aucun conseil de posologie personnelle). La spécialité Rx Stresam® (chlorhydrate d'étifoxine) est administrée par voie orale sur de courtes durées. Schémas observés dans les essais cliniques publiés : 150 mg/jour répartis en 50 mg trois fois par jour pendant 4 semaines (TAG avec symptômes somatiques, PMID 41763071 ; trouble de l'adaptation, PMID 25620535 et 16625522) ou jusqu'à 12 semaines (troubles anxieux, PMID 33009629), durée maximale généralement rapportée dans la littérature clinique (PMID 25589941). Une dose orale unique de 100 mg a été évaluée chez des sujets âgés sains (PMID 30135030). Usage strictement encadré par un médecin.",
  "dose_form_en": "Educational trial-context summary only (never personal dosing advice). Oral Rx etifoxine hydrochloride (Stresam®) is evaluated at fixed short-term regimens. Observed clinical-trial regimens: 150 mg/day given as 50 mg three times daily for 4 weeks in GAD with somatic symptoms (PMID 41763071) and adjustment disorder with anxiety (PMID 25620535, 16625522), or up to 12 weeks in anxiety disorders (PMID 33009629), matching the typical maximum duration cited in review literature (PMID 25589941). A single 100 mg oral dose was tested in healthy elderly adults (PMID 30135030). Any prescription decision, duration, or discontinuation belongs strictly to a licensed clinician.",
  "safety_fr": "Contre-indications documentées (PMID 25589941) : état de choc, myasthénie grave, insuffisance hépatique ou rénale sévère, insuffisance respiratoire sévère, moins de 18 ans, hypersensibilité cutanée et galactosémie ; éviter l'alcool. La pharmacovigilance française (PMID 26588183 ; 350 cas, 35 % graves) a révélé des effets rares mais sévères : 24 toxidermies graves (5 DRESS, 10 érythèmes polymorphes, 5 Stevens-Johnson), 25 hépatites aiguës (16 cytolytiques), 7 vascularites, 16 métrorragies et 3 colites microscopiques (confirmées en revue 2026). Une série de 18 hépatites (PMID 22633197) inclut 1 forme fulminante transplantée. Suivi médical : bilan hépatique (ASAT/ALAT/PAL/bilirubine) et rénal (DFGe/créatinine) de base et épisodique ; NFS/éosinophiles si éruption fébrile ; arrêt immédiat devant ictère, toxidermie ou diarrhée aqueuse.",
  "safety_en": "Documented contraindications (PMID 25589941): shock, myasthenia gravis, severe hepatic or renal impairment, severe respiratory failure, age under 18 years, hypersensitivity, and galactosemia; avoid alcohol. French pharmacovigilance (PMID 26588183; 350 ICSRs, 35% serious) identified rare severe ADRs: 24 severe cutaneous reactions (5 DRESS, 10 erythema multiforme, 5 Stevens-Johnson syndrome), 25 acute hepatitis cases (16 cytolytic), 7 vasculitis/serum-sickness-like reactions, 16 metrorrhagia cases, and 3 biopsy-proven microscopic colitis cases (also flagged in a 2026 systematic review). An 18-case hepatitis series (PMID 22633197) included 1 fulminant transplant case. Monitoring: baseline/episodic LFTs (ALT/AST/ALP/bilirubin), eGFR/creatinine, CBC with differential if rash/fever, and prompt discontinuation for jaundice, SCARs, or chronic watery diarrhea.",
  "human_evidence_fr": "Quatre essais randomisés en double aveugle (comparateurs actifs, sans groupe placebo) soutiennent une anxiolyse à court terme. Dans le TAG somatique (PMID 41763071, n = 260, 4 sem.), l'étifoxine 50 mg x3 est non inférieure à l'alprazolam (HAM-A −13,5 vs −13,4 ; EI légers 10 % vs 7,7 %). Sur 12 semaines (PMID 33009629, n = 179, suivi 24 sem., attrition ~51 %), elle est non inférieure au clonazépam avec moins d'EI (UKU SMD 0,58). Dans le trouble de l'adaptation, elle est non inférieure au lorazépam avec moins de rebond (1 vs 8, p = 0,034 ; PMID 16625522), mais inférieure à l'alprazolam à J28 dans Stein 2015 (écart 1,78 ; IC90 % 0,23–3,33 ; PMID 25620535, sponsorisé Biocodex). Chez le sujet âgé sain (PMID 30135030, n = 30) et en IRMf (PMID 38822128, n = 34), la vigilance est préservée. Aucun essai longévité ni TAG chronique contrôlé vs placebo.",
  "human_evidence_en": "Four double-blind active-comparator RCTs (none placebo-controlled) support short-term anxiolysis. In GAD with somatic symptoms (PMID 41763071, n = 260, 4 wk), etifoxine 50 mg TID was non-inferior to alprazolam (HAM-A −13.5 vs −13.4; mild TEAEs 10% vs 7.7%). Over 12 weeks (PMID 33009629, n = 179, 24-wk follow-up, ~51% attrition), it was non-inferior to clonazepam with lower UKU side effects (SMD 0.58). In adjustment disorder, it matched lorazepam with less rebound anxiety (1 vs 8, p = 0.034; PMID 16625522), whereas day-28 HAM-A favored alprazolam in Biocodex-sponsored Stein 2015 (diff 1.78, 90% CI 0.23–3.33; PMID 25620535). In healthy elderly (PMID 30135030, n = 30) and resting-state fMRI (PMID 38822128, n = 34), alertness and networks were spared. No placebo-controlled chronic GAD or human longevity trials exist.",
  "pk_liver_fr": "Après une prise orale unique de 150 mg, la biodisponibilité avoisine 90 % avec une absorption rapide (Tmax 2–3 h) et une forte liaison aux protéines plasmatiques (88–95 %, sans fixation aux cellules sanguines) (PMID 31308671). Le métabolisme hépatique est rapide et produit un métabolite actif, la diéthyl-étifoxine, qui traverse la barrière placentaire. Demi-vie d'élimination : environ 6 h pour l'étifoxine et près de 20 h pour la diéthyl-étifoxine. Élimination surtout urinaire sous forme de métabolites, et partiellement biliaire (faible fraction inchangée). Sur le plan hépatique, le risque d'hépatite cytolytique idiosyncrasique (délai médian 18 jours, 11–61 j ; PMID 22633197) impose la contre-indication en insuffisance hépatique sévère et un contrôle biologique hépatique périodique.",
  "pk_liver_en": "After a single 150 mg oral dose, bioavailability is approximately 90% with rapid GI absorption (Tmax 2–3 h) and strong plasma protein binding (88–95%, no blood-cell binding) (PMID 31308671). Rapid hepatic metabolism generates an active metabolite, diethyl-etifoxine, which crosses the placental barrier. Elimination half-life is roughly 6 hours for parent etifoxine and nearly 20 hours for diethyl-etifoxine. Excretion occurs predominantly in urine as metabolites and partly via bile, with minimal unchanged drug. Because idiosyncratic cytolytic acute hepatitis (median onset 18 days, range 11–61 d; PMID 22633197) can rarely turn fulminant, severe hepatic impairment is contraindicated and baseline plus episodic liver-enzyme monitoring is advised.",
  "pmids": [
    "41763071",
    "33009629",
    "25620535",
    "16625522",
    "30135030",
    "38822128",
    "26588183",
    "22633197"
  ],
  "refs": [
    {
      "label": "Prabhakar et al. 2026 — GAD vs Alprazolam RCT (PMID 41763071)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41763071/"
    },
    {
      "label": "Vicente et al. 2020 — Anxiety vs Clonazepam RCT (PMID 33009629)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33009629/"
    },
    {
      "label": "Stein et al. 2015 — ADWA vs Alprazolam RCT (PMID 25620535)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25620535/"
    },
    {
      "label": "Deplanque et al. 2018 — Elderly Cognition Crossover (PMID 30135030)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30135030/"
    },
    {
      "label": "Cottin et al. 2016 — French Pharmacovigilance Survey (PMID 26588183)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26588183/"
    },
    {
      "label": "Moch et al. 2012 — Acute Hepatitis Case Series (PMID 22633197)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22633197/"
    }
  ]
}
```