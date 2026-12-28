<!-- task_key=generics_evidence_audit:pioglitazone | type=generics_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

# Pioglitazone — Translational Clinical Evidence Audit (`TIER_2`, Rx-Only)

> **Medical Safety Notice:** Evidence summary **for physician discussion only** — **no personal dosing advice, self-medication, or prescribing**. Longevity, aging prevention, and MASH are **off-label** indications.

## 1. Verdict: `TIER_2` (Category: `cardio`)
Pioglitazone (off-patent PPARγ agonist / thiazolidinedione) meets **Tier 2**: large indication-specific RCTs demonstrate meaningful stroke/MI, diabetes-prevention, and MASH benefits, yet **all-cause mortality is unchanged**, the phase 3 Alzheimer's prevention RCT in healthy older adults (**TOMMORROW**) **stopped for futility**, and **serious harms** (heart failure, edema, weight gain, female fractures, bladder-cancer restrictions) make risk-benefit unfavorable in healthy adults without insulin resistance.

## 2. Landmark RCTs & Meta-Analyses (Hard Endpoints vs. Surrogates)

| Study (PMID) | Population | Regimen Studied | Key Outcome |
| :--- | :--- | :--- | :--- |
| **IRIS** (`26886418`, NEJM 2016) | n=3,876 non-DM, stroke/TIA, HOMA-IR >3.0 (4.8 y) | Target 45 mg/d PO | Stroke/MI **HR 0.76** (0.62–0.93, p=0.007); T2DM **HR 0.48** (p<0.001); mortality **HR 0.93** (NS) |
| **PROactive** (`16214598`, Lancet 2005) | n=5,238 T2DM + macrovascular (34.5 mo) | 15→45 mg/d PO | Primary **HR 0.90** (p=0.095, NS); secondary MACE **HR 0.84** (p=0.027); HF hosp. **6% vs 4%** |
| **Lincoff** (`17848652`, JAMA 2007) | 19 RCTs, n=16,390 T2DM (4 mo–3.5 y) | vs placebo/control | Death/MI/stroke **HR 0.82** (p=0.005); serious HF **HR 1.41** (1.14–1.76, p=0.002) |
| **ACT NOW** (`21428766`, NEJM 2011) | n=602 IGT (2.4 y) | Pioglitazone PO | T2DM **HR 0.28** (2.1% vs 7.6%/y, p<0.001); carotid IMT −31.5% (p=0.047) |
| **Cusi** (`27322798`, Ann Intern Med 2016) | n=101 biopsy-proven MASH (18+18 mo) | 45 mg/d PO + diet | ≥2-pt NAS drop **58%**; MASH resolution **51% vs 19%** (p<0.001); fibrosis −0.5 (p=0.039) |
| **TOMMORROW** (`34146512`, Lancet Neurol 2021) | n=3,494 healthy ages 65–83 | 0.8 mg/d SR PO | **Futility stop**: MCI/AD **HR 0.80** (99% CI 0.45–1.40, p=0.307) |
| **Acta Diabetol 2026** (`43111554`) | 15 RCTs (n=10,215 quant.; 2 CVOTs n=9,114) | GRADE synthesis | MACE **RR 0.85** (0.74–0.98, **Low**); MASH **51% vs 19%** (**Low**); T2DM **−72%** (**Mod.**); weight +2–5 kg (**High**); HF hosp. up (**Mod.**) |

**Surrogates vs. aging endpoints:** Consistent surrogate gains (HbA1c, fasting glucose, HDL-C +7.35 mg/dL, diastolic BP −2.0 mmHg, hepatic TG 19%→7%) exist, yet **no dedicated frailty or healthy-lifespan RCTs exist**. Observational cohorts suggest lower dementia risk in T2DM (heterogeneous review `43145911`), unconfirmed by TOMMORROW (though tested at ultra-low 0.8 mg/d SR and stopped early).

## 3. Pharmacokinetics & Drug-Drug Interactions
Per FDA labeling and StatPearls (`31335007`):
- **Absorption & binding:** Bioavailability >80% (~83%); food delays Tmax (2→3–4 h), AUC unchanged. Protein binding >99% (parent) and >98% (active metabolites **M-III** keto, **M-IV** hydroxy).
- **Metabolism & half-life:** Extensive hepatic oxidation/hydroxylation via **CYP2C8** (major) and **CYP3A4** (minor). Half-life **3–7 h** (parent) and **16–24 h** (M-III/M-IV).
- **Elimination:** Mainly **biliary/fecal**; 15–30% urinary metabolites (negligible unchanged renal excretion). No renal dose adjustment required (half-lives unchanged in moderate-to-severe CKD). Avoid/contraindicated in active liver disease or **ALT >2.5× ULN**.
- **DDIs:** Strong **CYP2C8 inhibitors** (e.g., **gemfibrozil**) raise AUC ~3× (FDA ceiling 15 mg/d). CYP2C8 inducers lower exposure. Additive hypoglycemia/edema with insulin or sulfonylureas.

## 4. Safety, Regulatory Status & Monitoring
- **Regulatory divergence:** **Suspended and unmarketed in France since June 2011** (Afssaps/ANSM, bladder-cancer signal). Authorized under restrictions by **EMA** and **FDA** (boxed warning: **NYHA III–IV HF contraindicated**).
- **Fractures (`19073651`, CMAJ 2009):** 10 RCTs (n=13,715), **OR 1.45** overall; **women OR 2.23** (1.65–3.01) vs men OR 1.00 (NS), with lumbar/hip BMD loss (−1.11%/−1.24%). IRIS surgical/hospitalized fractures: **5.1% vs 3.2%** (p=0.003).
- **Cancers (`26197187`, JAMA 2015):** KPNC cohort (n=193,099) showed bladder cancer **HR 1.06** (0.89–1.26, NS; modest risk not excluded) plus weak prostate (HR 1.13) and pancreatic (HR 1.41) signals without dose-duration patterns.
- **Weight & edema (IRIS):** >4.5 kg gain **52.2% vs 33.7%**; edema **35.6% vs 24.9%**.
- **Required monitoring:** **HbA1c**, fasting glucose, **lipids**, **ALT/AST**, **eGFR/creatinine**, **K+**, weight/edema/dyspnea/HF signs, **bone density (DXA)** in women, and **urinalysis** for unexplained hematuria.

```json
{
  "id": "pioglitazone",
  "tier": 2,
  "category": "cardio",
  "rx": true,
  "name_fr": "Pioglitazone",
  "name_en": "Pioglitazone",
  "subtitle_fr": "Agoniste PPARγ (thiazolidinedione) : essais cardiovasculaires et MASH solides, mais risques d'insuffisance cardiaque, fractures et suspension en France",
  "subtitle_en": "PPARγ agonist (thiazolidinedione): strong cardiometabolic and MASH trial data offset by heart failure, fracture, and bladder-safety trade-offs",
  "verdict_fr": "Preuves cliniques de niveau Tier 2, strictement spécifiques à l'indication : aucun bénéfice démontré sur la mortalité toutes causes (PROactive, IRIS) ni sur la prévention de la maladie d'Alzheimer chez le sujet âgé sain (TOMMORROW négatif), mais réduction significative du risque d'AVC/infarctus chez des patients insulinorésistants non diabétiques (IRIS) et forte prévention du diabète de type 2. Hors AMM pour la longévité ; rapport bénéfice-risque défavorable chez l'adulte sain compte tenu des œdèmes, de la prise de poids, de l'insuffisance cardiaque et des fractures. Synthèse destinée uniquement à une discussion médicale.",
  "verdict_en": "Tier 2, strictly indication-specific clinical evidence: no demonstrated reduction in all-cause mortality (PROactive, IRIS) and no benefit for Alzheimer's prevention in healthy older adults (TOMMORROW stopped for futility), yet significant stroke/MI reduction in non-diabetic insulin-resistant patients (IRIS) and robust type 2 diabetes prevention. Off-label for longevity; unfavorable risk-benefit balance in healthy adults given edema, weight gain, heart failure, and fracture risks. Evidence summary for physician discussion only.",
  "profile_fr": "La pioglitazone est un générique hors brevet de la classe des thiazolidinediones agissant comme agoniste du récepteur nucléaire PPARγ. Elle améliore la sensibilité à l'insuline dans le tissu adipeux, le muscle squelettique et le foie, abaisse la glycémie à jeun et l'HbA1c avec un faible risque d'hypoglycémie en monothérapie, et réduit la stéatohépatite métabolique (MASH). En géroscience, elle est étudiée comme modulateur métabolique et anti-inflammatoire vasculaire, mais son intérêt dépend étroitement du profil d'insulinorésistance et ne transpose pas vers l'adulte sain sans pathologie métabolique.",
  "profile_en": "Pioglitazone is an off-patent thiazolidinedione acting as a nuclear PPARγ agonist. It improves insulin sensitivity across adipose tissue, skeletal muscle, and liver, lowers fasting glucose and HbA1c with low monotherapy hypoglycemia risk, and improves metabolic dysfunction-associated steatohepatitis (MASH). In geroscience, it is studied as a metabolic and vascular anti-inflammatory modulator, though real-world relevance depends closely on underlying insulin resistance and does not generalize to healthy adults without metabolic disease.",
  "dose_form_fr": "Protocoles étudiés dans les essais cliniques (à discuter avec un médecin uniquement, aucune recommandation posologique personnelle ni automédication) : comprimés oraux de 15 mg, 30 mg ou 45 mg en une prise quotidienne. Dans PROactive, titration de 15 mg à 45 mg/j ; dans IRIS et l'essai MASH de Cusi (2016), dose cible de 45 mg/j sur 18 à 58 mois ; dans TOMMORROW (Alzheimer), micro-dose à libération prolongée de 0,8 mg/j (arrêté pour futilité). Selon l'étiquetage FDA, l'association à un inhibiteur puissant du CYP2C8 (gemfibrozil) limite le schéma étudié à 15 mg/j maximum.",
  "dose_form_en": "Regimens studied in published clinical trials (for physician discussion only — no personal dosing advice or self-medication): oral tablets of 15 mg, 30 mg, or 45 mg once daily. PROactive titrated 15 mg to 45 mg/day; IRIS and the Cusi (2016) MASH trial targeted 45 mg/day over 18–58 months; TOMMORROW tested sustained-release 0.8 mg/day for Alzheimer's prevention (terminated for futility). Per FDA labeling, concomitant strong CYP2C8 inhibition (gemfibrozil) restricts the studied ceiling to 15 mg/day.",
  "safety_fr": "Usage hors AMM pour le vieillissement, la longévité et la MASH (non approuvée par la FDA pour MASH). Statut réglementaire clé : suspendue et non commercialisée en France depuis juin 2011 (ANSM/Afssaps, signal cancer de la vessie), mais autorisée ailleurs en UE (EMA) et aux États-Unis (FDA) sous restrictions. Contre-indications majeures : insuffisance cardiaque NYHA III–IV (encadré noir FDA), cancer de la vessie actif ou antécédent, insuffisance hépatique/ALAT > 2,5× LSN. Risques établis : œdèmes (35,6 % vs 24,9 % dans IRIS), hospitalisation pour IC (+40 % env.), prise de poids (+2 à 5 kg), fractures (OR 2,23 chez la femme). Surveillance médicale requise : HbA1c, bilan lipidique, ALAT/ASAT, DFGe, K+, poids/œdèmes/dyspnée, densité osseuse (DXA chez la femme), hématurie/bilan vésical.",
  "safety_en": "Off-label for aging, longevity, and MASH (not FDA-approved specifically for MASH). Key regulatory context: suspended and unmarketed in France since June 2011 (Afssaps/ANSM, bladder cancer signal), while remaining authorized under restrictions by the EMA and FDA. Major contraindications: NYHA Class III–IV heart failure (FDA boxed warning), active or prior bladder cancer, and active liver disease or ALT > 2.5× ULN. Established harms: edema (35.6% vs 24.9% in IRIS), HF hospitalization (~1.4×), weight gain (+2–5 kg), and fractures (OR 2.23 in women). Required clinical/lab monitoring: HbA1c, lipids, ALT/AST, eGFR, potassium (K+), weight/edema/dyspnea, bone density/DXA (especially in women), and urinalysis for unexplained hematuria.",
  "human_evidence_fr": "Essais randomisés majeurs : IRIS (2016, n=3 876, AVC/AIT non diabétiques insulinorésistants, 4,8 ans) réduit AVC/IDM (HR 0,76 ; p=0,007) et diabète incident (HR 0,48 ; p<0,001), sans effet sur la mortalité globale (HR 0,93 ; p=0,52). PROactive (2005, n=5 238, DT2 macrovasculaire) : critère principal NS (HR 0,90 ; p=0,095), MACE secondaire réduit (HR 0,84 ; p=0,027), IC hospitalisée 6 % vs 4 %. ACT NOW (2011, n=602 intolérance au glucose) : conversion en DT2 réduite (HR 0,28 ; p<0,001). Cusi (2016, n=101 MASH) : résolution histologique 51 % vs 19 %. TOMMORROW (2021, n=3 494 âgés sains) : négatif/arrêt futilité (HR 0,80 ; p=0,307). Méta-analyse GRADE 2026 : MACE RR 0,85 (GRADE faible), prévention DT2 -72 % (modéré), IC accrue (modéré).",
  "human_evidence_en": "Landmark RCTs: IRIS (2016, n=3,876 non-diabetic insulin-resistant stroke/TIA, 4.8 y) lowered stroke/MI (HR 0.76, p=0.007) and incident diabetes (HR 0.48, p<0.001) without mortality change (HR 0.93, p=0.52). PROactive (2005, n=5,238 T2DM + macrovascular disease): primary composite NS (HR 0.90, p=0.095), main secondary MACE lowered (HR 0.84, p=0.027), HF hospitalization 6% vs 4%. ACT NOW (2011, n=602 IGT): T2DM conversion HR 0.28 (p<0.001). Cusi (2016, n=101 biopsy-proven MASH): resolution 51% vs 19%. TOMMORROW (2021, n=3,494 healthy older adults): futility stop (HR 0.80, p=0.307). 2026 GRADE meta-analysis: MACE RR 0.85 (Low certainty), T2DM -72% (Moderate), HF up (Moderate).",
  "pk_liver_fr": "Biodisponibilité orale > 80 % (~83 %) ; l'alimentation retarde le Tmax (2 h à 3–4 h) sans modifier l'ASC. Liaison protéique très élevée (> 99 % pioglitazone ; > 98 % métabolites actifs M-III et M-IV). Métabolisme hépatique extensif via CYP2C8 (principal) et CYP3A4 (secondaire). Demi-vie de 3–7 h (molécule mère) et 16–24 h (M-III/M-IV). Élimination majoritairement biliaire/fécale ; 15–30 % dans les urines sous forme de métabolites (excrétion rénale inchangée négligeable). Aucun ajustement requis en insuffisance rénale, mais contre-indiquée/déconseillée en atteinte hépatique active (ALAT > 2,5× LSN). Interactions clés : gemfibrozil (inhibiteur fort CYP2C8, ASC ×3), inducteurs CYP2C8, et insuline/sulfonylurées (œdèmes, hypoglycémie).",
  "pk_liver_en": "Oral bioavailability exceeds 80% (~83%); food delays Tmax (2 h to 3–4 h) without altering AUC. Plasma protein binding is >99% (parent) and >98% (active metabolites M-III keto and M-IV hydroxy). Extensive hepatic metabolism occurs predominantly via CYP2C8 and secondarily CYP3A4. Half-life is 3–7 h (parent) and 16–24 h (M-III/M-IV). Excretion is mainly biliary/fecal, with 15–30% recovered in urine as metabolites (negligible unchanged renal clearance). Renal impairment does not change half-lives or require dose adjustment; avoid/contraindicated in active hepatic disease or ALT >2.5× ULN. Key DDIs: gemfibrozil (strong CYP2C8 inhibitor, ~3× AUC), CYP2C8 inducers, and insulin/sulfonylureas (edema, hypoglycemia).",
  "pmids": [
    "26886418",
    "16214598",
    "21428766",
    "27322798",
    "34146512",
    "19073651",
    "26197187",
    "43111554"
  ],
  "refs": [
    {
      "label": "IRIS Trial — Pioglitazone after Stroke/TIA (NEJM 2016, PMID 26886418)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26886418/"
    },
    {
      "label": "PROactive Trial — Macrovascular Prevention in T2DM (Lancet 2005, PMID 16214598)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16214598/"
    },
    {
      "label": "ACT NOW — Diabetes Prevention in IGT (NEJM 2011, PMID 21428766)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21428766/"
    },
    {
      "label": "Cusi et al. — Long-Term MASH/NASH RCT (Ann Intern Med 2016, PMID 27322798)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27322798/"
    },
    {
      "label": "TOMMORROW — AD Prevention Phase 3 RCT (Lancet Neurol 2021, PMID 34146512)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34146512/"
    },
    {
      "label": "EMA — Actos (pioglitazone) EPAR & Safety Information",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/actos"
    }
  ]
}
```