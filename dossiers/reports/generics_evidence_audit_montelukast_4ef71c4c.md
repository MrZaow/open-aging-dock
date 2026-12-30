<!-- task_key=generics_evidence_audit:montelukast | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Montelukast — Translational Evidence Audit (TIER_3, Rx-Only)

**Scope:** Off-patent Rx summary for **physician discussion only** (no personal dosing or self-medication advice). Longevity and dementia-prevention uses are **off-label**.

## Verdict: TIER_3 — Exploratory / Mixed Evidence & Boxed Warning

Montelukast is an approved, selective CysLT1 receptor antagonist indicated for maintenance asthma, exercise-induced bronchoconstriction, and allergic rhinitis (reserved when alternatives fail). Leukotriene-mediated neuroinflammation motivated repurposing for cognitive aging and vascular disease, but human efficacy remains unproven and bounded by an FDA Boxed Warning.

## 1. Landmark Human Trials & Cohorts

- **BUENA Phase 2A Dementia RCT (PMID 43201740, 2026; NCT03402503):** Double-blind, placebo-controlled, 26-week multicenter trial in 59 mild-to-moderate AD patients on stable AChEIs (>=3 mo). Tested an enhanced-bioavailability **mucoadhesive buccal film** (10 mg QD or 30 mg BID) vs placebo on the global NTB composite. **Primary ITT analysis was negative.** Only the **per-protocol** 30 mg BID group reached significance (effect size 0.71, p=0.036, 90% CI [0.07, 0.61]); **MMSE and other clinical scales did not improve**. Tolerability was favorable.
- **Phase 1a CSF/PK Study (PMID 33374646, 2020):** Oral mucoadhesive film improved bioavailability over tablets and yielded measurable **human CSF** levels (BBB penetration).
- **DREAM ADRD Cohort (PMID 39935003, 2025):** Medicare and UK CPRD active-comparator new-user cohorts found **likely no major difference in ADRD risk** for montelukast across four analytic designs.
- **Swedish Nationwide CV Cohort (PMID 22244598, 2012):** ~7M adults (2005–2008). Null for **incident** MI (n=6,910,923) and stroke (n=6,932,578). Exploratory secondary-prevention signals for **recurrent stroke** (HR 0.62, 95% CI 0.38–0.99; fully adjusted 0.39–1.00) and post-hoc male **recurrent MI** (HR 0.65, 0.43–0.99); unconfirmed by RCTs.
- **MIMIC-IV ICU Cohort (PMID 38256958, 2024):** Retrospective study (n=6,344): pre-ICU montelukast linked to lower delirium (OR 0.705, 0.497–0.999, p=0.049) and 90-day mortality (OR 0.554, 0.366–0.840, p=0.005); high confounding risk.

## 2. Observed Trial Regimens (Informational Only)

Approved forms: 10 mg adult tablets, 4/5 mg chewables, and granules. BUENA (PMID 43201740) used a **non-marketed buccal film** (10 mg QD or 30 mg BID, 26 weeks), **not bioequivalent** to standard generic tablets. Higher exposures remain investigational.

## 3. Safety, Contraindications & Boxed Warning

- **FDA Boxed Warning (2020):** Serious neuropsychiatric (NP) events — agitation, aggression, depression, anxiety, sleep/vivid dreams, hallucinations, and suicidal thoughts/behavior (including completed suicide). Discontinue immediately if symptoms occur.
- **Epidemiology:** Danish adult cohort (PMID 36948487, 2023): higher NP drug initiation (HR 1.14, 1.08–1.20) and hospital NP diagnoses at ages 18–29 (HR 1.28, 1.12–1.47) and 30–44 (HR 1.16, 1.02–1.31). Systematic review (PMID 37758273, 2023; 59 studies): null ICD suicide/depression, but antidepressant-prescription and adult anxiety/sleep signals. EAACI 2026 pediatric meta-analysis (PMID 43229762; 70 studies, very low certainty): null ICD composite NPAEs (HR 0.96, 0.87–1.07) with symptom-level sleep/behavioral signals.
- **Label warnings (DailyMed):** Hypersensitivity is the sole formal contraindication. Not for acute asthma attacks. Rare eosinophilia/EGPA (Churg-Strauss), especially on steroid taper. Chewables contain phenylalanine (PKU). Trial ALT/AST matched placebo (2.1%/1.6% vs 2.0%/1.2%); rare postmarketing hepatitis reported.

## 4. Pharmacokinetics & Interactions

10 mg tablet bioavailability **64%** (Tmax 3–4 h), protein binding **>99%**, Vd **8–11 L**, clearance **45 mL/min**, t1/2 **2.7–5.5 h** (healthy adults); **86% fecal/biliary** excretion (<0.2% urine). Hepatic metabolism: **CYP2C8** (major), **CYP3A4**, **CYP2C9**; no in vivo CYP2C8 inhibition (rosiglitazone probe). Mild-to-moderate cirrhosis: AUC **+41%** (90% CI 7%–85%), t1/2 **7.4 h**; severe hepatic impairment unstudied. No renal adjustment needed. Phenobarbital lowers AUC ~40% (monitor potent CYP inducers).

## 5. Lab Monitoring & Off-Label Status

No routine montelukast-specific **eGFR, lipids, HbA1c, or K+** monitoring is required. Focus on **neuropsychiatric screening**, baseline/symptomatic **ALT/AST**, and **EGPA/eosinophilia** vigilance during steroid taper. Off-label longevity or dementia-prevention use is **not supported** by current human RCT outcomes.

```json
{
  "id": "montelukast",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Montélukast",
  "name_en": "Montelukast",
  "subtitle_fr": "Antagoniste CysLT1 sur ordonnance · Repositionnement cérébral exploratoire",
  "subtitle_en": "Prescription CysLT1 antagonist · Exploratory brain-aging repurposing",
  "verdict_fr": "PREUVE PRÉLIMINAIRE / MIXTE — Encadré FDA neuropsychiatrique ; hors AMM longévité (discussion médicale uniquement)",
  "verdict_en": "PRELIMINARY / MIXED EVIDENCE — FDA neuropsychiatric Boxed Warning; off-label longevity (physician discussion only)",
  "profile_fr": "Médicament générique sur ordonnance bloquant le récepteur CysLT1 des cystéinyl-leucotriènes, approuvé dans l'asthme chronique, la bronchoconstriction d'effort et la rhinite allergique (en recours). En géroscience, l'intérêt porte sur la neuro-inflammation et la barrière hémato-encéphalique (pénétration LCR démontrée en phase 1a chez l'humain). Aucun bénéfice clinique de longévité ou de prévention de la démence n'est établi à ce jour.",
  "profile_en": "Off-patent prescription cysteinyl leukotriene receptor 1 (CysLT1) antagonist approved for maintenance asthma, exercise-induced bronchoconstriction, and allergic rhinitis (reserved when alternatives fail). Geroscience interest focuses on leukotriene-driven neuroinflammation and blood-brain barrier integrity, with CSF penetration shown in humans (Phase 1a). No clinical longevity or dementia-prevention efficacy is established.",
  "dose_form_fr": "Aucune recommandation posologique personnelle. Formes approuvées : comprimés pelliculés 10 mg (adulte), comprimés à croquer 4/5 mg (phénylalanine) et granulés. Dans l'essai de phase 2A BUENA (démence d'Alzheimer, PMID 43201740), les schémas observés utilisaient un film buccal muco-adhésif non commercialisé à biodisponibilité augmentée (10 mg/j ou 30 mg ×2/j pendant 26 semaines), non bioéquivalent aux comprimés génériques standards.",
  "dose_form_en": "No personal dosing advice. Approved reference forms: 10 mg film-coated tablets (adults), 4/5 mg chewable tablets (phenylalanine caution), and oral granules. In the Phase 2A BUENA dementia trial (PMID 43201740), observed regimens used an investigational enhanced-bioavailability mucoadhesive buccal film (10 mg once daily or 30 mg twice daily for 26 weeks), which is not bioequivalent to marketed generic tablets.",
  "safety_fr": "Encadré noir FDA (mars 2020) : événements neuropsychiatriques graves (agitation, dépression, anxiété, troubles du sommeil, hallucinations, idées/comportements suicidaires) ; arrêt immédiat si symptômes. Contre-indication : hypersensibilité. Autres risques : non indiqué en crise d'asthme aiguë, vascularite à éosinophiles/EGPA (surtout lors du sevrage corticoïde), hépatite rare (ALAT 2,1 % vs 2,0 % placebo en essai). Aucun suivi spécifique eGFR/lipides/HbA1c/K+ requis ; surveillance neuropsychiatrique, bilan hépatique si indiqué et vigilance éosinophilie.",
  "safety_en": "FDA Boxed Warning (March 2020): serious neuropsychiatric events (agitation, depression, anxiety, sleep disturbances, hallucinations, suicidal thoughts/behavior); discontinue immediately if symptoms arise. Contraindication: hypersensitivity. Not for acute asthma attacks; watch for rare EGPA/Churg-Strauss vasculitis (especially on steroid taper) and rare hepatitis (trial ALT 2.1% vs 2.0% placebo). No montelukast-specific eGFR/lipids/HbA1c/K+ monitoring required; focus on neuropsychiatric screening, LFTs if indicated, and eosinophilia vigilance.",
  "human_evidence_fr": "Preuves humaines exploratoires et mitigées. Essai randomisé phase 2A BUENA (PMID 43201740, 2026, n=59 Alzheimer léger à modéré, 26 sem.) : critère principal ITT négatif (NTB) ; amélioration uniquement en per-protocole à 30 mg ×2/j (d=0,71, p=0,036, IC 90 % [0,07 ; 0,61]), sans effet sur le MMSE. Cohorte active DREAM 2025 (PMID 39935003, Medicare/CPRD) : probablement aucune différence majeure sur l'incidence des démences. Cohorte suédoise CV 2012 (PMID 22244598, ~7 M) : nul en prévention primaire ; signal secondaire sur l'AVC récurrent (HR 0,62, IC 95 % 0,38–0,99) et l'IDM récurrent masculin (HR 0,65, 0,43–0,99). Côté sécurité : risque NP accru sous ordonnance chez l'adulte danois (HR 1,14, PMID 36948487), mais méta-analyse pédiatrique EAACI 2026 (PMID 43229762) nulle sur les codes CIM (HR 0,96, certitude très faible).",
  "human_evidence_en": "Human evidence is exploratory and mixed. BUENA Phase 2A RCT (PMID 43201740, 2026, n=59 mild-to-moderate AD, 26 weeks): primary ITT NTB endpoint was negative; only per-protocol 30 mg BID improved NTB (effect size 0.71, p=0.036, 90% CI [0.07, 0.61]), with no MMSE gain. Active-comparator DREAM cohort (PMID 39935003, 2025, Medicare/CPRD): likely no major ADRD risk difference. Swedish 7M cohort (PMID 22244598, 2012): null for incident MI/stroke; exploratory signal for recurrent stroke (HR 0.62, 95% CI 0.38–0.99) and post-hoc male recurrent MI (HR 0.65, 0.43–0.99). Safety: Danish adult cohort (PMID 36948487) showed higher NP medication initiation (HR 1.14), whereas the 2026 EAACI pediatric meta-analysis (PMID 43229762) showed null ICD-coded composite NPAEs (HR 0.96, very low certainty).",
  "pk_liver_fr": "Biodisponibilité orale du comprimé 10 mg : 64 % (Tmax 3–4 h, non modifiée par un repas standard). Liaison protéique >99 %, Vd 8–11 L, clairance 45 mL/min, demi-vie 2,7–5,5 h chez l'adulte sain. Métabolisme hépatique extensif via CYP2C8 (majeur), CYP3A4 et CYP2C9 ; aucune inhibition in vivo du CYP2C8 (étude sonde rosiglitazone). Élimination quasi exclusivement biliaire/fécale (86 %, <0,2 % urinaire). Insuffisance hépatique légère à modérée avec cirrhose : ASC +41 % (IC 90 % 7–85 %), demi-vie 7,4 h (sans ajustement recommandé) ; atteinte sévère/hépatite non étudiée. Aucun ajustement rénal. Le phénobarbital réduit l'ASC d'environ 40 %.",
  "pk_liver_en": "Oral 10 mg tablet bioavailability averages 64% (Tmax 3–4 h, unaffected by standard meal). Protein binding >99%, Vd 8–11 L, clearance 45 mL/min, and half-life 2.7–5.5 h in healthy adults. Extensive hepatic metabolism via CYP2C8 (major), CYP3A4, and CYP2C9; no clinically relevant in vivo CYP2C8 inhibition (rosiglitazone probe study). Excretion is almost exclusively biliary/fecal (86%, <0.2% urine). Mild-to-moderate hepatic insufficiency with cirrhosis increases AUC 41% (90% CI 7%–85%; t1/2 7.4 h; no dose adjustment recommended); severe impairment/hepatitis is unstudied. No renal dose adjustment required. Phenobarbital reduces AUC ~40%.",
  "pmids": [
    "43201740",
    "39935003",
    "33374646",
    "22244598",
    "38256958",
    "43229762",
    "37758273",
    "36948487"
  ],
  "refs": [
    {
      "label": "DailyMed FDA Label — Singulair (Montelukast Sodium)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=482dcc92-b47f-4ea6-854a-f5ac2aea7842"
    },
    {
      "label": "FDA Boxed Warning Safety Communication (2020)",
      "url": "https://www.fda.gov/drugs/drug-safety-and-availability/fda-requires-boxed-warning-about-serious-mental-health-side-effects-asthma-and-allergy-drug"
    },
    {
      "label": "BUENA Phase 2A Dementia RCT (PubMed 43201740, 2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43201740/"
    },
    {
      "label": "DREAM ADRD Cohort Study (PubMed 39935003, 2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39935003/"
    },
    {
      "label": "ClinicalTrials.gov — BUENA Trial (NCT03402503)",
      "url": "https://clinicaltrials.gov/study/NCT03402503"
    },
    {
      "label": "EAACI 2026 LTRA Neuropsychiatric Meta-Analysis (PubMed 43229762)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43229762/"
    }
  ]
}
```