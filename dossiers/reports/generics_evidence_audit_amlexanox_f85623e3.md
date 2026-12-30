<!-- task_key=generics_evidence_audit:amlexanox | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Amlexanox — Translational Clinical Evidence Audit

**Verdict:** TIER_3 (Preliminary Human Proof-of-Concept Only — Not Validated for Longevity)
**Status:** Off-patent Rx (rx: true); **not approved** for metabolic disease, MASLD, or aging by FDA/EMA. Doctor-discussion summary only — never personal dosing or self-medication advice.

## 1. Regulatory & Access Status
- **US (FDA):** 5% topical oral paste (*Aphthasol*, NDA 020511) for aphthous ulcers is **discontinued**; no oral tablet is FDA-approved.
- **Japan (PMDA, historical):** Oral tablets (*Solfa* 25 mg / 50 mg) were approved for asthma (1987) and allergic rhinitis (1989), plus 0.25% nasal/ophthalmic solutions — not metabolic disease. Commercial supply has largely ceased.
- **EU (EMA):** No centralized marketing authorization.

## 2. Mechanism & Preclinical Signals
Amlexanox is an anti-allergic, anti-inflammatory tricyclic carboxylic acid acting as a moderate dual **IKKε/TBK1** inhibitor (human TBK1 IC50 0.6 μM; PMID 30828860), downstream of cGAS-STING and NF-κB. In obese mice, inhibition boosts cAMP/FGF21/IL-6 signaling, energy expenditure, and insulin sensitivity (PMID 23396211; 25581158; 33822771). 2025 mouse studies report reduced MASH/HCC in Ldlr-/- mice (PMID 40519640) and attenuated renal fibrosis (PMID 41110750). However, a 2026 *Mol Metab* mouse study (PMID 42480839) found **no halt of advanced plaque progression** and **sex-divergent liver effects** — steatosis improved in males but **worsened in females**.

## 3. Landmark Human Clinical Evidence
- **T2D / Obesity / NAFLD Phase 2 RCT (NCT01975935; Oral et al., *Cell Metab* 2017; PMID 28683283):** Double-blind, placebo-controlled, n=42 (BMI 27–45 kg/m2, T2D on no therapy or stable metformin/DPP-4i; n=21/arm; 20 vs 18 completed). Observed trial regimen: encapsulated *Solfa* tablets, **25 mg TID (75 mg/d) × 2 wk, then 50 mg TID (150 mg/d) × 10 wk** (12 wk total). ClinicalTrials.gov primary outcome: HbA1c 7.68% (SD 0.97) → 7.44% (SD 0.95) vs 7.77% (SD 1.07) → 7.76% (SD 1.23) on placebo (t-test p=0.05). *Cell Metab* reported significant HbA1c and fructosamine reductions, with insulin-sensitivity and liver-fat gains limited to an exploratory responder subset with higher baseline adipose inflammation. Secondary endpoints were non-significant: MRI liver fat 18.0% → 16.22% (n=11) vs 12.82% → 12.88% (n=9/8; p=0.38); weight 100.95 → 100.81 kg vs 100.24 → 97.94 kg (p=0.51).
- **Open-Label Pilot (NCT01842282, Terminated):** Single-arm Phase 2 (n=7 started, 6 completed) showed 12-wk mean HbA1c change 0% (range -0.6 to +0.6%), MRI liver fat -2.2% (-5.9 to +0.3%), and weight -2.2 kg (-5.7 to -0.1 kg).
- **Historical/Topical Trials:** 5% paste in minor aphthous ulcers is backed by multicenter RCTs (n=1,335; PMID 9117754), a 38-trial NMA (n=2,773; PMID 38035895), and a 25-RCT meta-analysis (n=1,474; PMID 41408255). One double-blind RCT (n=15; PMID 8230896) showed acute FEV1 gain only in aspirin-induced asthma.
- **Longevity Endpoints:** **Zero** human RCTs on lifespan, healthspan, epigenetic clocks, MACE, CKD progression, or mortality; no Phase 3 metabolic trial in nearly a decade.

## 4. Safety, PK, Contraindications & Monitoring
- **PK & Clearance:** 5% paste studies (100 mg dose, GI-absorbed after swallowing; PMID 9117755, n=991 safety-exposed) show Cmax 120 ng/mL, Tmax 2.4 h, t1/2 ~3.5 h, no accumulation. Human liver microsome t1/2 >60 min (PMID 30828860); FDA summaries note hepatic hydroxylation (M-1), low CYP450 interaction risk, and ~17–20% urinary recovery.
- **Adverse Events (NCT01975935, n=21/arm):** No deaths or drug-related SAEs (1 leg injury on drug; 1 NSTEMI on placebo). Non-serious AEs higher on drug: skin rash (4 vs 3; transient perivascular rash noted), pruritus (2 vs 0), respiratory infection (3 vs 0), ankle edema (2 vs 0), fatigue (2 vs 0), elevated CK (2 vs 0). Rare fixed drug eruption documented (PMID 9506216). NCT01842282 (n=7): rash (2), URI (2), elevated triglycerides (1), nausea (1).
- **Contraindications / Exclusions:** Hypersensitivity to amlexanox/excipients. NCT01975935 excluded advanced liver disease (abnormal PT/albumin), viral hepatitis, ESRD or creatinine >1.5 mg/dL, active cancer, NYHA >II CHF, active CAD, chronic infection, HIV, marrow abnormalities, proliferative retinopathy, and pregnancy/lactation.
- **Monitoring (specialist/research oversight only):** HbA1c, fasting glucose/insulin, ALT/AST/bilirubin/albumin/PT, eGFR/creatinine, K+, fasting lipids, CK, CBC, skin/respiratory surveillance.

## 5. Bottom Line
TIER_3 — small human metabolic proof-of-concept with clean short-term safety, offset by borderline overall efficacy, no EU/US systemic supply, sex-divergent 2026 mouse MASLD data, and zero longevity outcomes. Not recommended outside clinical trials.

```json
{
  "id": "amlexanox",
  "tier": 3,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Amlexanox",
  "name_en": "Amlexanox",
  "subtitle_fr": "Inhibiteur IKKε/TBK1 hors AMM · Preuve métabolique humaine préliminaire",
  "subtitle_en": "Off-label IKKε/TBK1 inhibitor · Preliminary human metabolic proof-of-concept",
  "verdict_fr": "TIER 3 — Signal métabolique humain préliminaire (n=42), sans preuve longévité ni AMM systémique UE/US.",
  "verdict_en": "TIER 3 — Preliminary human metabolic signal (n=42), no longevity outcomes or EU/US systemic approval.",
  "profile_fr": "L’amlexanox est une petite molécule anti-inflammatoire et anti-allergique hors brevet, inhibitrice modérée des kinases IKKε et TBK1 (IC50 TBK1 humaine ~0,6 μM ; PMID 30828860), en aval des voies cGAS-STING et NF-κB. Historiquement commercialisé au Japon en comprimés oraux (Solfa, asthme/rhinite allergique, largement arrêté) et aux États-Unis en pâte buccale 5 % (Aphthasol, NDA 020511, discontinuée), il ne dispose d’aucune AMM centralisée EMA ni d’autorisation métabolique ou géroprotectrice. Son intérêt translationnel repose sur la modulation de l’inflammation métabolique chronique, mais aucune donnée humaine de longévité, mortalité ou vieillissement biologique n’existe. Résumé destiné à la discussion médicale uniquement.",
  "profile_en": "Amlexanox is an off-patent anti-inflammatory, anti-allergic small molecule acting as a moderate dual inhibitor of non-canonical IκB kinases IKKε and TBK1 (human TBK1 IC50 ~0.6 μM; PMID 30828860), downstream of cGAS-STING and NF-κB signaling. Historically marketed in Japan as oral tablets (Solfa, asthma/allergic rhinitis, largely ceased) and in the US as 5% oral paste (Aphthasol, NDA 020511, discontinued), it holds no centralized EMA approval and no metabolic or longevity indication anywhere. Translational interest targets chronic metabolic inflammation, yet human lifespan, mortality, and biological-aging trials are absent. Doctor-discussion summary only; not personal treatment advice.",
  "dose_form_fr": "Aucune posologie recommandée pour la longévité ni pour l’usage systémique hors AMM. Schémas observés strictement dans les essais cliniques publiés : dans l’essai de phase 2 diabète de type 2 / NAFLD (NCT01975935 ; PMID 28683283), comprimés oraux encapsulés Solfa à 25 mg trois fois par jour (75 mg/j) pendant 2 semaines puis 50 mg trois fois par jour (150 mg/j) pendant 10 semaines (12 semaines au total). Dans les aphtes buccaux récidivants, pâte topique 5 % appliquée localement 4 fois/j (PMID 9117754). Aucune forme orale autorisée n’est actuellement disponible en pharmacie UE ou US ; toute utilisation relève exclusivement d’un protocole de recherche encadré par un médecin.",
  "dose_form_en": "No recommended dose exists for longevity or off-label systemic use. Regimens observed strictly in published clinical trials: in the Phase 2 T2D/NAFLD RCT (NCT01975935; PMID 28683283), encapsulated oral Solfa tablets at 25 mg three times daily (75 mg/day) for 2 weeks followed by 50 mg three times daily (150 mg/day) for 10 weeks (12 weeks total). In recurrent minor aphthous ulcers, 5% topical oral paste was applied four times daily (PMID 9117754). No approved oral formulation is currently marketed in the EU or US; systemic evaluation belongs solely inside physician-supervised clinical research.",
  "safety_fr": "Dans NCT01975935 (n=21 vs 21), aucun décès ni EIG lié au médicament (1 blessure sportive sous amlexanox, 1 NSTEMI sous placebo). Effets indésirables notables sous amlexanox vs placebo : éruption cutanée (4 vs 3), prurit (2 vs 0), infection respiratoire (3 vs 0), œdème des chevilles (2 vs 0), fatigue (2 vs 0) et élévation de la CK (2 vs 0) ; éruption fixe médicamenteuse rare décrite (PMID 9506216). Contre-indication absolue : hypersensibilité connue. Exclusions de l’essai : hépatopathie avancée, hépatite virale, IRT/créatinine >1,5 mg/dL, cancer actif, IC NYHA >II, coronaropathie active, grossesse/allaitement. Bilan biologique à discuter si suivi médical : HbA1c, ALT/AST/albumine/TP, eGFR/K+, lipides, CK et NFS. Alerte préclinique 2026 : stéatose aggravée chez la souris femelle (PMID 42480839).",
  "safety_en": "In NCT01975935 (n=21 vs 21), no deaths or drug-related SAEs occurred (1 leg injury on amlexanox; 1 NSTEMI on placebo). Non-serious events more frequent on amlexanox vs placebo: skin rash (4 vs 3), pruritus (2 vs 0), respiratory tract infection (3 vs 0), ankle edema (2 vs 0), fatigue (2 vs 0), and elevated CK (2 vs 0); rare fixed drug eruption is reported (PMID 9506216). Absolute contraindication: known hypersensitivity. Trial exclusions included advanced liver disease, viral hepatitis, ESRD or creatinine >1.5 mg/dL, active cancer, NYHA >II CHF, active CAD, and pregnancy/breastfeeding. Labs for medical oversight: HbA1c, ALT/AST/albumin/PT, eGFR/K+, fasting lipids, CK, and CBC. 2026 mouse warning: worsened hepatic steatosis in females (PMID 42480839).",
  "human_evidence_fr": "Preuve métabolique humaine limitée à un seul essai de phase 2 randomisé en double aveugle (NCT01975935 ; Oral et al., Cell Metab 2017 ; PMID 28683283, n=42 obèses DT2/NAFLD, 12 sem.). Sur ClinicalTrials.gov, l’HbA1c a évolué de 7,68 % à 7,44 % sous amlexanox vs 7,77 % à 7,76 % sous placebo (p=0,05) ; baisse d’HbA1c et fructosamine rapportée dans l’article, avec gains métaboliques concentrés chez un sous-groupe exploratoire à forte inflammation adipeuse basale. Critères secondaires globaux non significatifs : stéatose IRM (p=0,38) et poids (p=0,51). Pilote ouvert NCT01842282 interrompu (n=7, HbA1c 0 %). Preuves solides uniquement pour la pâte topique 5 % dans les aphtes (NMA 38 essais, n=2 773 ; PMID 38035895 ; 25 RCT, n=1 474 ; PMID 41408255) et 1 petit RCT asthme (n=15 ; PMID 8230896). Aucun essai phase 3 ni critère de longévité.",
  "human_evidence_en": "Human metabolic evidence rests on one small double-blind Phase 2 RCT (NCT01975935; Oral et al., Cell Metab 2017; PMID 28683283; n=42 obese T2D/NAFLD adults, 12 weeks). On ClinicalTrials.gov, HbA1c moved from 7.68% to 7.44% with amlexanox vs 7.77% to 7.76% with placebo (p=0.05); the paper reported HbA1c and fructosamine reductions, with insulin-sensitivity and liver-fat gains restricted to an exploratory subset with high baseline adipose inflammation. Overall secondary endpoints were null: MRI liver fat (p=0.38) and weight (p=0.51). Terminated open-label pilot NCT01842282 (n=7) showed 0% HbA1c change. Strong RCT evidence exists only for topical 5% paste in aphthous ulcers (NMA 38 trials, n=2,773, PMID 38035895; 25 RCTs, n=1,474, PMID 41408255) plus one tiny asthma RCT (n=15, PMID 8230896). Zero Phase 3 or longevity trials.",
  "pk_liver_fr": "Données pharmacocinétiques humaines issues des études de pâte 5 % (100 mg de pâte, absorption principalement gastro-intestinale après déglutition ; PMID 9117755, n=991 exposés pour la sécurité) : Cmax moyenne 120 ng/mL atteinte à 2,4 h, demi-vie d’élimination ~3,5 h, sans accumulation après applications répétées. Stabilité élevée sur microsomes hépatiques humains (t1/2 >60 min ; PMID 30828860). Selon les synthèses réglementaires FDA, métabolisation hépatique par hydroxylation (métabolite principal M-1 et conjugués mineurs), faible potentiel d’inhibition ou d’induction des CYP450, et récupération urinaire d’environ 17–20 % (fraction inchangée et métabolites). Aucune étude PK humaine dédiée dans l’insuffisance hépatique ou rénale sévère n’étaye un usage systémique chronique : prudence hépatique et rénale requise.",
  "pk_liver_en": "Human pharmacokinetic data from 5% oral paste studies (100 mg paste dose, mainly absorbed via the GI tract after swallowing; PMID 9117755, 991 safety-exposed subjects) show mean Cmax 120 ng/mL at Tmax 2.4 h, elimination half-life ~3.5 h, and no accumulation with repeated dosing. High stability is seen in human liver microsomes (t1/2 >60 min; PMID 30828860). Regulatory FDA summaries describe hepatic hydroxylation (major metabolite M-1 plus minor conjugates), minimal CYP450 inhibition/induction risk, and roughly 17–20% urinary recovery (unchanged drug and metabolites). No dedicated systemic PK/safety studies establish dosing in severe hepatic or renal impairment, warranting organ-function caution and exclusion of advanced liver disease or ESRD outside formal trials.",
  "pmids": [
    "28683283",
    "9117755",
    "9117754",
    "38035895",
    "41408255",
    "8230896",
    "42480839",
    "30828860"
  ],
  "refs": [
    {
      "label": "Oral et al., Cell Metab 2017 (PMID 28683283)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28683283/"
    },
    {
      "label": "NCT01975935 — Phase 2 T2D/NAFLD RCT",
      "url": "https://clinicaltrials.gov/study/NCT01975935"
    },
    {
      "label": "NCT01842282 — Open-Label Pilot (Terminated)",
      "url": "https://clinicaltrials.gov/study/NCT01842282"
    },
    {
      "label": "Khandwala et al., 1997 PK & Safety (PMID 9117755)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9117755/"
    },
    {
      "label": "Cheng et al., 2023 RAU NMA (PMID 38035895)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38035895/"
    },
    {
      "label": "Mungo et al., Mol Metab 2026 (PMID 42480839)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42480839/"
    }
  ]
}
```