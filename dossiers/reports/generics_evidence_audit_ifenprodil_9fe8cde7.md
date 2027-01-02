<!-- task_key=generics_evidence_audit:ifenprodil | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Ifenprodil — Clinical Evidence Audit (Rx-Only, Doctor-Discussion Summary)

> **Scope:** Academic physician-discussion summary for **prescription-only (`rx: true`)** repurposing research. **Not** medical advice, personal dosing guidance, or self-medication instruction.

## Verdict: TIER 3 — Exploratory / Insufficient Evidence for Longevity

Ifenprodil tartrate is an off-patent cerebral/peripheral vasodilator combining GluN2B-selective NMDA receptor negative allosteric modulation, GIRK channel blockade, σ1/serotonergic affinity, and α1-adrenergic antagonism. **Zero human RCTs** evaluate aging, healthspan, dementia, or mortality. Human RCTs address non-longevity indications with small samples and mixed or negative primary results. Regulatory reach is narrow: marketed in Japan (Cerocral), discontinued in France in May 2015 (Vadilex 20 mg), and **unapproved by FDA/EMA**.

*Audit note:* Pre-fetched PubMed hits reflected mainly preclinical analogs and a distinct NR2B modulator trial (onfasprodil/MIJ821, PMID 40767837). Live NCBI PubMed lookups verified the actual ifenprodil trials, stereochemistry, metabolism, and safety below.

## 1. Human Trials & Observed Trial Regimens

Regimens below are **observed trial regimens only** (never dosing advice).

| Indication | Design (Verified Source) | Observed Regimen | Key Result |
| :--- | :--- | :--- | :--- |
| PAD (Fontaine II) | DB-RCT, n=94, 6 mo (PMID 7745355) | 60 mg/day oral vs placebo | MWD: 126.0±18.5 m vs 46.4±20.2 m (p=0.005; +62.1% vs +21.0%); ≥50% gain 41.3% vs 12.5% (p=0.002). Post-exercise ABI NS. |
| Stage II arteriopathy | DB-RCT, n=20, TcPO2 (PMID 8328683) | Injectable vs placebo | Half-hypoxia area +34.9% vs -16.0% (p=0.01); recovery time +30.2% vs -3.6% (p<0.05). |
| Alcohol dependence | Rater-blinded RCT, n=68 / 46 valid, 3 mo (PMID 30106266) | 60 mg/day vs vit C + pantothenate | Lower alcohol use score and heavy drinking rate at 3 mo (substantial attrition). |
| Methamphetamine use disorder | Exploratory DB-RCT, 84 d (PMID 35068087) | Placebo vs 60 vs 120 mg/day | **Negative** primary/secondary outcomes; additional analyses suggested fewer follow-up use days and SRRS emotionality gain at 120 mg/day. |
| Adolescent PTSD | Pilot DB-RCT, n=10 (13–18 y), 4 wk (PMID 35263680) | 40 mg/day (n=6) vs placebo (n=4) | IES-R-J primary score: non-significant trend (p=0.0895; diff -9.314). |
| IPF/cough & COVID-19 | Phase 2 / 2-3 (NCT04318704; NCT04382924) | NP-120 repurposing | Exploratory; **not** approved for IPF or COVID-19. |

Open-label QoL data (ARTEMIS, n=4,494 analyzed, mean age 67, 20 mg TID × 1 yr, PMID 9844701) lacked a placebo arm and cannot establish efficacy or hard CV endpoints.

## 2. Pharmacology & Hepatic Metabolism

- **Selectivity:** Racemic ifenprodil shows broad off-target binding. Pure (1R,2R)-ifenprodil holds the highest GluN2B affinity (Ki=5.8 nM; TEVC IC50=223 nM) and superior selectivity over adrenergic, 5-HT, and σ1 receptors (PMID 33426889).
- **PK & Liver:** Rapid hepatic biotransformation and strong first-pass metabolism yield low oral bioavailability, high distribution volume, and ~4–5 h half-life. The labile phenol drives predominant phase II glucuronidation plus phase I metabolites (PMID 24042122). Not a major classical CYP2D6 marker substrate.

## 3. Contraindications, Safety & Lab Monitoring

- **Contraindications (Japanese label / exclusions):** Hypersensitivity, active/unstabilized intracranial or cerebral hemorrhage, pregnancy and lactation precautions.
- **Adverse Effects:** Orthostatic hypotension, dizziness, flushing, palpitations (α1 block), GI upset, headache/drowsiness, and rare eosinophilic pneumonia (PMID 11855087).
- **Cardiac Channels:** Experimental hERG inhibition (QTc/arrhythmia concern) and open-state hKv1.5 block in vitro (IC50 35.5–43.1 µM; PMID 37166464). Avoid with QTc-prolonging drugs or long-QT syndrome.
- **Monitoring (physician protocols):** Supine/standing BP, ECG (QTc), ALT/AST, eGFR/creatinine, and K+/Mg2+. Routine lipids/HbA1c reflect general care rather than an established ifenprodil-specific metabolic toxicity.

## 4. Regulatory & Off-Label Status

- **FDA (US):** Not approved (IPF Orphan Drug Designation ≠ approval).
- **EMA / France:** No centralized EU authorization; France discontinued **Vadilex** 20 mg in May 2015 after HAS judged peripheral vasodilators' SMR insufficient.
- **PMDA (Japan):** Approved legacy off-patent **Cerocral** for stabilized cerebrovascular sequelae; longevity, neurodegeneration, and addiction are off-label.

## 5. Bottom Line

Ifenprodil is **Tier 3**: GluN2B remains a relevant neuroprotection target, but racemic off-targets, short half-life, α1/QTc liabilities, narrow approval, and zero aging/mortality RCTs preclude clinical longevity use outside controlled trials.

```json
{
  "id": "ifenprodil",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Ifenprodil",
  "name_en": "Ifenprodil",
  "subtitle_fr": "Modulateur allostérique GluN2B / antagoniste α1 et GIRK (hors AMM FDA/EMA)",
  "subtitle_en": "GluN2B-selective NMDAR / α1-adrenergic & GIRK modulator (non-FDA/EMA)",
  "verdict_fr": "Niveau 3 — Preuves exploratoires insuffisantes pour la longévité : aucun ECR humain sur le vieillissement, la démence ou la mortalité ; retiré en France (2015) mais encore commercialisé au Japon (Cerocral). À aborder uniquement comme piste académique avec un médecin.",
  "verdict_en": "Tier 3 — Exploratory, insufficient evidence for longevity: zero human aging, dementia, or mortality RCTs; discontinued in France (2015) yet still marketed in Japan (Cerocral). Strictly an academic doctor-discussion summary, not a longevity prescription option.",
  "profile_fr": "L'ifenprodil (tartrate) est un ancien médicament hors brevet développé comme vasodilatateur cérébral et périphérique. Son profil pharmacologique est large : modulation allostérique négative sélective de la sous-unité GluN2B (NR2B) du récepteur NMDA (cible anti-excitotoxicité étudiée en neuroprotection), antagonisme des récepteurs α1-adrénergiques (à l'origine de la vasodilatation et du risque hypotensif), blocage des canaux GIRK (exploré dans les addictions), et affinité pour les récepteurs σ1 et sérotoninergiques (PMID 33426889). Aucune autorisation FDA ou EMA ; commercialisé au Japon (Cerocral) pour les séquelles vasculaires cérébrales, et arrêté en France en mai 2015 (Vadilex 20 mg) après réévaluation défavorable du SMR des vasodilatateurs périphériques.",
  "profile_en": "Ifenprodil tartrate is an off-patent legacy agent developed as a cerebral and peripheral vasodilator. It exhibits broad polypharmacology: GluN2B (NR2B)-selective negative allosteric modulation of NMDA receptors (motivating neuroprotection/anti-excitotoxicity hypotheses), α1-adrenergic receptor antagonism (driving vasodilation and hypotension risk), GIRK channel blockade (studied in substance use disorders), and σ1/serotonergic affinity (PMID 33426889). It holds no US FDA or centralized EMA approval; it remains marketed in Japan (Cerocral) for cerebrovascular sequelae, whereas France discontinued Vadilex 20 mg tablets in May 2015 after HAS judged peripheral vasodilators' clinical benefit insufficient.",
  "dose_form_fr": "Résumé strictement informatif des schémas observés en essais cliniques — AUCUN conseil de posologie personnelle ni d'automédication. Formes historiques/japonaises : comprimés et granulés fins à 4 % (tartrate d'ifenprodil, Cerocral) ; forme injectable abandonnée en France. Régimes étudiés dans les essais humains : 60 mg/j pendant 6 mois dans l'AOMI stade II (PMID 7745355) ; 60 mg/j pendant 3 mois dans la dépendance à l'alcool (PMID 30106266) ; 60 ou 120 mg/j pendant 84 jours dans le trouble lié à la méthamphétamine (PMID 35068087) ; 40 mg/j pendant 4 semaines dans le TSPT de l'adolescent (PMID 35263680). Toute exposition relève exclusivement d'un cadre médical autorisé (hors AMM en Amérique du Nord et en UE).",
  "dose_form_en": "Informational summary of observed trial regimens ONLY — NEVER personal dosing or self-medication advice. Legacy/Japanese formulations include oral tablets and 4% fine granules (ifenprodil tartrate, Cerocral); injectable forms were discontinued earlier in France. Published human trial regimens observed: 60 mg/day for 6 months in Fontaine stage II PAD (PMID 7745355); 60 mg/day for 3 months in alcohol dependence (PMID 30106266); 60 mg/day or 120 mg/day for 84 days in methamphetamine use disorder (PMID 35068087); and 40 mg/day for 4 weeks in adolescent PTSD (PMID 35263680). Any clinical use would remain strictly under physician supervision and regulatory authorization.",
  "safety_fr": "Contre-indications issues des notices japonaises (Cerocral) et protocoles cliniques : hypersensibilité connue, hémorragie intracrânienne/cérébrale active ou non stabilisée, grossesse et allaitement (principe de précaution). Effets indésirables et signaux clés : hypotension orthostatique, vertiges, bouffées vasomotrices et palpitations (antagonisme α1), troubles digestifs, somnolence/céphalées, et rare cas rapporté de pneumopathie à éosinophiles (PMID 11855087). Risque théorique d'allongement du QT par interaction avec les canaux potassiques cardiaques (hERG ; et hKv1.5 in vitro). Surveillance médicale à discuter avant toute étude : PA couchée/debout, ECG (QTc), bilan hépatique (ASAT/ALAT), eGFR/créatinine et électrolytes (K+, Mg2+) en cas de co-médications allongeant le QT.",
  "safety_en": "Contraindications from Japanese prescribing information (Cerocral) and trial protocols: hypersensitivity, active/unstabilized intracranial or cerebral hemorrhage, and pregnancy/lactation precautions. Key adverse effects and signals: orthostatic hypotension, dizziness, flushing, and palpitations (α1 blockade), GI upset, headache/drowsiness, and a rare case report of eosinophilic pneumonia (PMID 11855087). Cardiac repolarization liability includes experimental hERG potassium channel inhibition (and hKv1.5 block in vitro), warranting caution in long-QT syndrome or with QTc-prolonging drugs. Physician-guided monitoring if ever studied: supine/standing BP, ECG (QTc), liver enzymes (ALT/AST), renal function (eGFR), and serum K+/Mg2+ (note: no RCT-mandated metabolic/HbA1c/lipid effect established).",
  "human_evidence_fr": "Aucun essai randomisé contrôlé (ECR) humain n'a évalué l'ifenprodil sur la longévité, la durée de vie en bonne santé, la cognition liée à l'âge ou la mortalité. Preuves humaines limitées à des indications non gérontologiques : (1) AOMI stade II, ECR DB n=94, 6 mois (60 mg/j) : distance maximale de marche +62,1 % vs +21,0 % sous placebo (p=0,005), mais IPS post-effort non significatif (PMID 7745355) ; étude IV n=20 sur TcPO2 (PMID 8328683). (2) Dépendance à l'alcool, ECR à évaluateur aveugle n=68 (46 analysés), 3 mois : baisse du score d'usage et des épisodes d'alcoolisation massive (PMID 30106266). (3) Méthamphétamine, ECR DB 84 jours : critère principal négatif (PMID 35068087). (4) TSPT adolescent, pilote n=10 : tendance non significative (p=0,0895 ; PMID 35263680). Programmes de phase 2 IPF/toux (NCT04318704) et COVID-19 (NCT04382924) non validés en phase 3.",
  "human_evidence_en": "Zero human RCTs have evaluated ifenprodil for aging, healthspan, age-related dementia, or all-cause mortality. Human RCT evidence is restricted to small or legacy non-longevity indications: (1) Fontaine stage II PAD, DB-RCT n=94, 6 mo (60 mg/day): maximum walking distance improved +62.1% vs +21.0% placebo (p=0.005; >=50% gain 41.3% vs 12.5%, p=0.002), while post-exercise ABI was unchanged (PMID 7745355); IV TcPO2 DB-RCT n=20 (PMID 8328683). (2) Alcohol dependence, rater-blinded RCT n=68 (46 analyzed), 3 mo: reduced alcohol use score and heavy drinking rate (PMID 30106266). (3) Methamphetamine use disorder, DB-RCT 84 d: primary and secondary endpoints negative (PMID 35068087). (4) Adolescent PTSD pilot DB-RCT n=10: non-significant trend (p=0.0895; PMID 35263680). Phase 2 trials in IPF/cough (NCT04318704) and COVID-19 (NCT04382924) lack pivotal Phase 3 approval.",
  "pk_liver_fr": "Biotransformation hépatique rapide et effet de premier passage important entraînant une faible biodisponibilité orale et un grand volume de distribution. Demi-vie terminale estimée à ~4–5 heures chez l'humain/modèles pharmacocinétiques. La fonction phénolique est le principal point de vulnérabilité métabolique : clairance dominée par les voies hépatiques de phase I et surtout la glucuronoconjugaison de phase II (PMID 24042122), avec excrétion urinaire et fécale. L'ifenprodil n'est pas considéré comme un substrat clinique majeur classique du CYP2D6. Prudence en cas d'insuffisance hépatique sévère ou d'élévation franche des transaminases (critère d'exclusion fréquent dans les essais cliniques récents). Le racémate clinique présente une sélectivité inférieure à son stéréoisomère pur (1R,2R)-ifenprodil (PMID 33426889).",
  "pk_liver_en": "Rapid hepatic biotransformation with substantial first-pass metabolism yields low oral bioavailability and a large volume of distribution reflecting CNS and peripheral tissue partitioning. Estimated terminal elimination half-life is roughly 4–5 hours. The phenolic hydroxyl group is the primary metabolically labile site, driving extensive phase I modification and predominant phase II glucuronidation followed by urinary/fecal excretion (PMID 24042122). Ifenprodil is not classified as a major classical CYP2D6 marker substrate. Severe hepatic impairment or markedly elevated ALT/AST warrant strict caution and commonly trigger clinical trial exclusion. The marketed racemate shows lower target selectivity than enantiomerically pure (1R,2R)-ifenprodil (PMID 33426889).",
  "pmids": [
    "7745355",
    "8328683",
    "30106266",
    "35068087",
    "35263680",
    "33426889",
    "24042122",
    "11855087"
  ],
  "refs": [
    {
      "label": "PubMed 7745355 — PAD Stage II DB-RCT (1995)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7745355/"
    },
    {
      "label": "PubMed 30106266 — Alcohol Dependence RCT (2018)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30106266/"
    },
    {
      "label": "PubMed 35068087 — Methamphetamine Use Disorder RCT (2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35068087/"
    },
    {
      "label": "PubMed 35263680 — Adolescent PTSD Pilot DB-RCT (2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35263680/"
    },
    {
      "label": "ClinicalTrials.gov NCT04318704 — IPF & Cough Phase 2",
      "url": "https://clinicaltrials.gov/study/NCT04318704"
    },
    {
      "label": "ClinicalTrials.gov NCT04382924 — COVID-19 Phase 2/3",
      "url": "https://clinicaltrials.gov/study/NCT04382924"
    }
  ]
}
```