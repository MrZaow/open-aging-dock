<!-- task_key=generics_evidence_audit:moxonidine | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Moxonidine — Translational Clinical Evidence Audit (Rx-Only)

**Verdict:** `TIER_3` (Surrogate-only longevity evidence; non-first-line antihypertensive outside the US, **not** supported for off-label longevity use)
**Status:** Prescription-only (`Rx`). Approved in EU, UK, Australia (*Physiotens*/generics) for **mild-to-moderate essential hypertension**. **Not FDA-approved** in the US. Off-label for insulin resistance or aging.

> **Clinical Notice:** Doctor-discussion summary only; **no personal dosing or self-medication advice**.

## 1. Mechanism & Longevity Rationale
Moxonidine is a selective central I1-imidazoline receptor agonist (SIRA) with lower alpha-2 affinity than clonidine, reducing sympathetic outflow, vascular resistance, and heart rate. Geroscience interest largely reflects its cousin **rilmenidine**, which extended *C. elegans* lifespan via the nischarin I1 receptor (Bennett 2023; PMID 36670049). **No human lifespan, healthspan, epigenetic clock, or hard CV/renal mortality trials exist for moxonidine.**

## 2. Landmark Human Clinical Evidence
- **MARRIAGE RCT (Valensi 2024; PMID 38828542):** Double-blind trial (12 wk monotherapy + 12 wk add-on) in overweight adults with HTN and IFG/T2D. Studied oral regimen: moxonidine 0.4 mg vs ramipril 5 mg daily, or combined. BP lowering was equivalent (~50% responders; ~15/10 mmHg drop in responders). HR fell -3.5 bpm (p=0.017). HbA1c improved in both arms; OGTT glucose/insulin remained neutral; combination lowered BP further.
- **ALMAZ RCT (Chazova 2006; PMID 16776753):** 16-wk randomized open-label, blinded-endpoint trial (age >=40 y, BMI >=27 kg/m2, IGT or diet-treated T2D): moxonidine 0.2 mg BID vs metformin 500 mg BID. Per-protocol OGTT insulin AUC fell (p=0.025; 16.2% diff, 95% CI 0.1-35.0), strongest when HR >80 bpm. Metformin beat moxonidine on FPG/HbA1c; both raised Matsuda ISI.
- **Network Meta-Analysis (Érszegi 2024; PMID 38807350):** Across 27 studies, 8 wk moxonidine lowered sitting SBP MD 23.80 mmHg (95% CI 17.45-30.15) and DBP MD 10.90 mmHg (95% CI 8.45-13.35) vs placebo (similar to enalapril). Somnolence was less frequent vs rilmenidine (OR 0.63, 95% CI 0.17-2.31); dry mouth affected all SIRAs. **Not first-line** and not recommended as monotherapy; reserve for resistant HTN.
- **International Position Statement (Schlaich 2024; PMID 38747424):** Twelve Europe/Australia experts affirmed BP efficacy and metabolic neutrality, yet explicitly warned that **"hard outcome data in hypertension, such as prevention of stroke, heart and kidney diseases, are not available with SIRAs."**
- **MOXCON Mortality Trial (Cohn 2003; PMID 14607206):** Critical negative safety trial. Double-blind RCT (planned n=4,533; stopped early at n=1,934) in NYHA II-IV HFrEF, SR moxonidine up to 1.5 mg BID. Despite norepinephrine falling -18.8% (vs +6.9% placebo), mortality rose (54 [5.5%] vs 32 [3.4%]; P=0.012), with higher HF hospitalization and acute MI.
- **Formulation Caveat (Skibitskiy 2024; PMID 39262350):** Non-randomized 12-wk observational study (n=120) noted higher 24-h BP normalization with *Physiotens* (66.7%) vs generics (23.2%-46.7%); interpret cautiously.

## 3. Observed Regimens & Pharmacokinetics
EU/UK SmPC (*Physiotens*) and trials study immediate-release oral doses of 0.2 mg/day up to 0.4-0.6 mg/day (single <=0.4 mg; divided daily max 0.6 mg). Moderate CKD (eGFR 30-60 mL/min) caps single doses at <=0.2 mg and daily at <=0.4 mg. Oral absorption ~90% (bioavailability ~88%, no first-pass/food effect), protein binding ~7%, plasma t1/2 ~2.2-2.5 h (renal ~2.6-2.8 h). >90% renal excretion in 24 h (50-75% unchanged); minor hepatic/CYP metabolism (10-20%).

## 4. Safety, Contraindications & Lab Monitoring
- **Contraindications (SmPC):** Heart failure (MOXCON), sick sinus/SA block, bradycardia (<50 bpm), 2nd/3rd-degree AV block, severe CKD (eGFR <30 mL/min), hypersensitivity.
- **Adverse Effects & Withdrawal:** Dry mouth, somnolence, dizziness, headache, asthenia. Do not stop abruptly (taper over 2 wk); with a beta-blocker, stop the beta-blocker first, then moxonidine days later.
- **Monitoring:** Baseline/periodic eGFR & creatinine, electrolytes (K+/Na+ with RAASi/diuretics), fasting glucose/HbA1c, lipids, resting/orthostatic BP & HR, and ECG (PR interval, AV conduction).

## 5. Bottom Line
Useful non-first-line adjunct for selected sympathetically driven or resistant hypertension outside the US, **not** an evidence-based longevity therapy (`TIER_3`).

```json
{
  "id": "moxonidine",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Moxonidine",
  "name_en": "Moxonidine",
  "subtitle_fr": "Agoniste I1-imidazoline central — antihypertenseur hors 1re intention (non approuvé FDA)",
  "subtitle_en": "Central I1-imidazoline agonist — non-first-line antihypertensive (not FDA-approved)",
  "verdict_fr": "Niveau 3 (données de longévité indirectes/substitutives uniquement, médicament sur ordonnance). Efficace sur la tension artérielle et l'hyperactivité sympathique dans l'HTA essentielle (UE/UK/Australie), avec un profil métabolique neutre à modestement favorable (ALMAZ, MARRIAGE). Cependant, aucun essai clinique de mortalité ou de morbi-mortalité CV/rénale n'existe en HTA, et l'essai MOXCON a montré une surmortalité dans l'insuffisance cardiaque. Usage longévité hors AMM non étayé.",
  "verdict_en": "Tier 3 (surrogate-only longevity evidence, prescription-only). Effective for BP lowering and sympathetic tone in essential hypertension (EU/UK/Australia), with neutral to modestly favorable metabolic signals (ALMAZ, MARRIAGE). However, no hard CV/renal or mortality outcome trials exist in hypertension, and MOXCON showed excess mortality in heart failure. Off-label longevity use is unsupported; discuss with a physician only for approved resistant or sympathetically driven hypertension.",
  "profile_fr": "Agoniste sélectif central des récepteurs I1 aux imidazolines (SIRA), présentant une affinité alpha-2-adrénergique réduite par rapport à la clonidine. Il freine le tonus sympathique bulbaire, abaissant les résistances vasculaires périphériques et la fréquence cardiaque. Commercialisé hors États-Unis (ex. Physiotens et génériques) pour l'HTA essentielle légère à modérée ; non approuvé par la FDA. L'intérêt géroscientifique dérive surtout d'un analogue, la rilménidine (C. elegans, PMID 36670049), sans données humaines de longévité propres à la moxonidine.",
  "profile_en": "Selective central I1-imidazoline receptor agonist (SIRA) with lower alpha-2-adrenergic affinity than clonidine. Reduces brainstem sympathetic outflow, lowering systemic vascular resistance and heart rate. Marketed outside the US (e.g., Physiotens, generics) for mild-to-moderate essential hypertension; not FDA-approved. Geroscience interest largely reflects its cousin rilmenidine (C. elegans lifespan, PMID 36670049), with no human longevity or lifespan data specific to moxonidine.",
  "dose_form_fr": "Synthèse informative des schémas étudiés et autorisés (aucune recommandation posologique personnelle). Comprimés à libération immédiate (0,2 mg / 0,4 mg). Dans les essais (MARRIAGE, ALMAZ) et les RCP UE/UK, les schémas observés s'étendent de 0,2 mg/j jusqu'à 0,4–0,6 mg/j (prise unique <=0,4 mg ; maximum journalier fractionné 0,6 mg/j). En insuffisance rénale modérée (DFG 30–60 mL/min), les RCP plafonnent la prise unique à 0,2 mg et la dose quotidienne à 0,4 mg. Forme LP à forte dose (1,5 mg x2/j dans MOXCON) non validée et associée à un excès de mortalité.",
  "dose_form_en": "Informational summary of studied and labeled regimens only (no personal dosing advice). Immediate-release oral tablets (0.2 mg / 0.4 mg). In clinical trials (MARRIAGE, ALMAZ) and EU/UK labeling, observed regimens range from 0.2 mg/day up to 0.4-0.6 mg/day (single dose <=0.4 mg; divided daily max 0.6 mg/day). In moderate CKD (eGFR 30-60 mL/min), SmPCs cap single doses at 0.2 mg and total daily dose at 0.4 mg. High-dose sustained-release (1.5 mg BID in MOXCON) is unapproved and linked to excess mortality.",
  "safety_fr": "Contre-indications majeures (RCP) : insuffisance cardiaque (signal de surmortalité MOXCON, PMID 14607206), maladie du sinus/bloc SA, bradycardie <50 bpm, bloc AV de 2e/3e degré, insuffisance rénale sévère (DFG <30 mL/min). Effets fréquents : sécheresse buccale, somnolence, vertiges, asthénie. Ne jamais interrompre brutalement (décroissance sur 2 semaines ; sous bêtabloquant associé, arrêter le bêtabloquant d'abord). Suivi médical : créatinine/DFG, ionogramme (K+/Na+), glycémie à jeun/HbA1c, bilan lipidique, TA/FC et ECG (intervalle PR, conduction).",
  "safety_en": "Key contraindications (SmPC): heart failure (MOXCON mortality signal, PMID 14607206), sick sinus syndrome/SA block, bradycardia (<50 bpm), 2nd/3rd-degree AV block, severe CKD (eGFR <30 mL/min). Common adverse effects: dry mouth, somnolence, dizziness, asthenia. Never stop abruptly (taper over 2 weeks; if combined with a beta-blocker, stop the beta-blocker first). Physician monitoring: creatinine/eGFR, electrolytes (K+/Na+), fasting glucose/HbA1c, lipids, BP/HR, and ECG (PR interval, AV conduction).",
  "human_evidence_fr": "Aucun essai de longévité ni d'événements CV majeurs en HTA (consensus international 2024, PMID 38747424). MARRIAGE (2024, PMID 38828542, double aveugle) : 0,4 mg/j équivalent au ramipril 5 mg/j sur la TA (~50 % de répondeurs), FC -3,5 bpm, profil OGTT neutre. ALMAZ (2006, PMID 16776753, ouvert) : réduction de l'AUC insulinique post-charge (p=0,025, surtout si FC >80 bpm), mais metformine supérieure sur GAJ et HbA1c. Méta-analyse 2024 (27 études, PMID 38807350) : -23,8/-10,9 mmHg vs placebo, non recommandé en 1re intention. MOXCON (2003, PMID 14607206) : surmortalité en ICFEr (5,5 % vs 3,4 %, p=0,012).",
  "human_evidence_en": "No longevity or hard CV/renal outcome trials in hypertension (2024 position statement, PMID 38747424). MARRIAGE (2024, PMID 38828542, double-blind): 0.4 mg/day matched ramipril 5 mg/day for BP (~50% responders), HR -3.5 bpm, neutral OGTT profile. ALMAZ (2006, PMID 16776753, open-label): reduced OGTT insulin AUC (p=0.025, strongest if HR >80 bpm), though metformin was superior on FPG and HbA1c. 2024 NMA (27 studies, PMID 38807350): -23.8/-10.9 mmHg vs placebo, not first-line. MOXCON (2003, PMID 14607206): excess mortality in HFrEF (5.5% vs 3.4%, p=0.012).",
  "pk_liver_fr": "Absorption orale ~90 %, biodisponibilité absolue ~88 % sans effet de premier passage hépatique ni influence alimentaire notable. Liaison aux protéines plasmatiques très faible (~7 %). Demi-vie d'élimination plasmatique de 2,2 à 2,5 h (rénale 2,6–2,8 h). Élimination quasi exclusivement rénale (>90 % en 24 h, dont 50–75 % sous forme inchangée) : ajustement impératif si DFG 30–60 mL/min et contre-indication si <30 mL/min. Métabolisme hépatique/CYP mineur (10–20 %), peu modifié en insuffisance hépatique légère à modérée. Étude observationnelle 2024 (PMID 39262350) suggérant une variabilité possible entre princeps et génériques.",
  "pk_liver_en": "Oral absorption ~90% with ~88% absolute bioavailability, no first-pass metabolism, and minimal food effect. Very low plasma protein binding (~7%). Plasma elimination half-life ~2.2-2.5 h (renal 2.6-2.8 h). Almost exclusively renally excreted (>90% within 24 h; 50-75% unchanged), mandating dose caps at eGFR 30-60 mL/min and contraindication below 30 mL/min. Minor hepatic/CYP metabolism (10-20%) with minimal PK change in mild-to-moderate hepatic impairment. A small 2024 observational study (PMID 39262350) flagged possible originator-vs-generic BP profile differences.",
  "pmids": [
    "38828542",
    "38807350",
    "38747424",
    "14607206",
    "16776753",
    "39262350",
    "36670049"
  ],
  "refs": [
    {
      "label": "PubMed — MARRIAGE RCT (Valensi et al., 2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38828542/"
    },
    {
      "label": "PubMed — Imidazoline Agonists NMA (Érszegi et al., 2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38807350/"
    },
    {
      "label": "PubMed — Moxonidine Position Statement (Schlaich et al., 2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38747424/"
    },
    {
      "label": "PubMed — MOXCON HF Trial (Cohn et al., 2003)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/14607206/"
    },
    {
      "label": "PubMed — ALMAZ RCT (Chazova et al., 2006)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16776753/"
    },
    {
      "label": "PubMed — Rilmenidine C. elegans Lifespan (Bennett et al., 2023)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36670049/"
    }
  ]
}
```