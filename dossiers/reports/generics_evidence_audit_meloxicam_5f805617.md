<!-- task_key=generics_evidence_audit:meloxicam | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Meloxicam — Translational Clinical Audit (`generics_evidence_audit`)

> Doctor-discussion summary only (`rx: true`). Not personal dosing or self-medication advice.

## 1. Verdict & Regulatory Status — TIER_4 (Unfavorable for Longevity)

Meloxicam is an off-patent oxicam preferential COX-2 inhibitor NSAID. FDA labeling (DailyMed `06a401f0-4380-4081-86ed-a309a25abf6b`, 2024-08-08) approves it solely for symptomatic osteoarthritis (OA), rheumatoid arthritis (RA), and juvenile RA (≥60 kg) — **not** aging, longevity, sarcopenia, frailty, or neuroprotection. ClinicalTrials.gov lists **0 trials** for aging, longevity, sarcopenia, frailty, or Alzheimer's. Despite a 2026 mouse muscle-aging signal, FDA boxed warnings and human CV/mortality risks make chronic off-label longevity use net unfavorable.

## 2. Human Evidence & Preclinical Signal

- **MELISSA (PMID 9783757)**: 28-day OA RCT (n=9,323; 7.5 mg vs diclofenac SR 100 mg). GI AEs 13% vs 19% (P<0.001); GI withdrawals 3.02% vs 6.14%; hospital days 5 vs 121; PUBs 5 vs 7 (NS). Small VAS pain edge favored diclofenac (4.5–9.01%); lack-of-efficacy withdrawals 80 vs 49 (P<0.01).
- **SELECT (PMID 9783758)**: 28-day OA RCT (n=8,656; 7.5 mg vs piroxicam 20 mg). Equivalent efficacy; AEs 22.5% vs 27.9%, GI AEs 10.3% vs 15.4% (P<0.001), PUBs 7 vs 16 (complicated 0 vs 4).
- **GI Meta-Analysis (PMID 10628593)**: 12 RCTs vs non-selective NSAIDs — GI AEs OR 0.64 (0.59–0.69), dyspepsia OR 0.73 (0.64–0.84), PUBs OR 0.52 (0.28–0.96), GI withdrawals OR 0.59 (0.52–0.67). Short follow-up, low doses.
- **CV/Renal Review (PMID 25515365)**: 19 studies — composite CV/renal OR' 1.14 (1.04–1.25), driven by **vascular risk** (OR' 1.35, 1.18–1.55); myocardial (OR' 1.13, 0.98–1.32) and renal (OR' 0.99, 0.72–1.35) non-significant.
- **MI Case-Control (PMID 29030657)**: UK THIN (9,291 MI cases, 30,676 controls) — current meloxicam **aOR 1.38 (1.17–1.63)** vs remote use, matching diclofenac (1.37) vs naproxen (1.12).
- **Elderly Mortality (PMID 21276041)**: Australian veterans (1997–2007) — all-cause mortality **aHR 1.49 (1.25–1.78)** vs non-NSAID reference (confounding possible; no advantage vs other COX-2 inhibitors).
- **GP GI Cohort (PMID 10886116)**: n=19,087 — month-1 dyspepsia 28.3/1,000 patient-months; 33 upper GI bleeds (0.4/1,000); prior GI disorder raised ulcer RR 4.0×.
- **Alzheimer's Class Review (PMID 22336816)**: Cochrane 2012 (14 RCTs; NSAIDs n=1,745; meloxicam in search scope, not confirmed as an included AD trial agent) — no cognitive benefit, higher creatinine/LFTs/HTN, mortality trend.
- **Preclinical Only (PMID 42587039)**: Bae et al. (*Exp Mol Med*, 2026) found Cdon falls in aged human muscle and meloxicam restores Cdon via AMPK in **mice** (redox/Gpx4, muscle mass, glucose, hepatic lipids). Untested in humans.

## 3. Observed Trial & Label Regimens (No Personal Advice)

Pivotal OA RCTs studied **7.5 mg PO daily** for 28 days (PMID 9783757, 9783758); PK/surgical studies tested 7.5–30 mg PO or 30 mg IV. FDA tablet labeling lists 7.5 mg/day starting (up to 15 mg/day OA/RA; 7.5 mg/day JRA ≥60 kg), lowest effective dose, shortest duration. Tablets are not mg-for-mg interchangeable with capsules or fine-particle/nanocrystal forms.

## 4. PK, CYP2C9 & Organ Impairment

Bioavailability ~89% (capsules, FDA label), protein binding >99.5%, t½ ~15–20 h, steady state 3–5 days, clearance 7–8 mL/min, balanced urinary/fecal excretion as 4 inactive metabolites (5'-carboxy 60%, 5'-hydroxymethyl 9%; PMID 9105543). Hepatic **CYP2C9** (minor CYP3A4) clearance: *CYP2C9\*1/\*13* gave 2.43× AUC, 1.84× t½, 37.9% clearance (PMID 21395648). CPIC 2020 (PMID 32189324) advises half starting dose or alternative at AS 1.0 and alternatives for poor metabolizers. No adjustment in mild–moderate hepatic (Child-Pugh I–II) or renal impairment (similar free AUC; PMID 9056050). Severe hepatic unstudied; severe CKD not recommended; hemodialysis cap 7.5 mg/day (non-dialyzable).

## 5. Boxed Warnings, Contraindications & Lab Monitoring

- **Boxed Warnings**: Fatal CV thrombotic events (MI, stroke) and silent fatal GI bleeding/ulceration/perforation.
- **Contraindications**: Meloxicam hypersensitivity/severe skin reactions, aspirin/NSAID-sensitive asthma or urticaria, CABG surgery. Avoid ≥30 weeks pregnancy (limit 20–30 wk), advanced CKD, severe heart failure; reversible infertility noted.
- **Monitoring (FDA 5.14)**: Periodic **CBC (Hb/Hct)**, **BMP (eGFR/Cr, K+)**, **AST/ALT**, BP, edema/HF signs, GI symptoms. **Lipids and HbA1c** are not primary NSAID targets but inform baseline CV risk.

```json
{
  "id": "meloxicam",
  "tier": 4,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Méloxicam",
  "name_en": "Meloxicam",
  "subtitle_fr": "AINS inhibiteur préférentiel COX-2 sur ordonnance — signal souris Cdon mais balance bénéfice-risque longévité défavorable",
  "subtitle_en": "Rx preferential COX-2 inhibitor NSAID — mouse Cdon signal but unfavorable longevity risk-benefit",
  "verdict_fr": "Tier 4 — Non recommandé hors AMM pour la longévité : aucun essai clinique humain sur le vieillissement ou la sarcopénie, tandis que les avertissements encadrés FDA (thrombose CV, saignement GI) et les signaux observationnels (IDM aOR 1,38 ; mortalité aHR 1,49) rendent l'usage chronique prophylactique défavorable.",
  "verdict_en": "Tier 4 — Not recommended off-label for longevity: zero human aging or sarcopenia trials exist, whereas FDA boxed warnings (CV thrombosis, GI bleed) and observational risk signals (MI aOR 1.38; mortality aHR 1.49) make chronic prophylactic use net unfavorable.",
  "profile_fr": "AINS de la famille des oxicams, inhibiteur préférentiel de la cyclo-oxygénase 2 (COX-2), hors brevet et disponible uniquement sur ordonnance. Indications AMM/FDA limitées au soulagement symptomatique de l'arthrose (OA), de la polyarthrite rhumatoïde (RA) et de l'arthrite juvénile (>=60 kg). L'intérêt académique récent en géroscience repose sur un criblage préclinique 2026 identifiant le méloxicam comme inducteur de Cdon via AMPK contre l'atrophie musculaire murine (PMID 42587039), sans aucune validation interventionnelle humaine à ce jour.",
  "profile_en": "Off-patent oxicam-class, preferential cyclooxygenase-2 (COX-2) inhibitor NSAID available strictly by prescription. FDA indications are limited to symptomatic relief of osteoarthritis (OA), rheumatoid arthritis (RA), and juvenile rheumatoid arthritis (>=60 kg). Recent geroscience interest stems from a 2026 preclinical screen identifying meloxicam as an AMPK-dependent Cdon inducer against mouse muscle atrophy (PMID 42587039), with zero human interventional validation to date.",
  "dose_form_fr": "Schémas observés en essais cliniques et notices uniquement (aucun conseil de posologie personnelle) : dans les essais pivots MELISSA et SELECT (28 jours, arthrose), un schéma oral de 7,5 mg/jour a été évalué ; la notice FDA mentionne 7,5 mg/jour à l'initiation (jusqu'à 15 mg/jour en OA/RA, 7,5 mg/jour en JRA >=60 kg), toujours à la dose minimale efficace et la durée la plus courte. Comprimés non interchangeables mg pour mg avec les capsules ou formulations à particules fines/nanocristaux. Aucun schéma validé pour la longévité.",
  "dose_form_en": "Observed trial and label regimens only (not personal dosing advice): pivotal 28-day OA trials MELISSA and SELECT evaluated oral meloxicam 7.5 mg once daily; FDA tablet labeling cites 7.5 mg/day starting (up to 15 mg/day for OA/RA; 7.5 mg/day for JRA >=60 kg), emphasizing lowest effective dose and shortest duration. Tablets are not mg-for-mg interchangeable with capsules or fine-particle/nanocrystal formulations. No longevity regimen exists.",
  "safety_fr": "Avertissements encadrés FDA : événements thrombotiques CV graves/fatals (IDM, AVC ; risque précoce croissant avec la durée) et saignements/ulcères/perforations GI parfois sans signe avant-coureur (risque majoré chez le sujet âgé). Contre-indications : hypersensibilité/réactions cutanées graves, asthme ou allergie à l'aspirine/AINS, chirurgie de pontage coronarien (CABG). Éviter dès 30 SA en grossesse (limiter 20-30 SA), en insuffisance rénale avancée et insuffisance cardiaque sévère. Suivi biologique long cours recommandé (FDA 5.14) : NFS (Hb/Ht), créatinine/DFGe, K+, ASAT/ALAT, PA et signes GI ; lipides/HbA1c utiles au seul bilan CV basal.",
  "safety_en": "FDA boxed warnings: serious/fatal CV thrombotic events (MI, stroke; early risk rising with duration) and GI bleeding, ulceration, or perforation without warning (higher in older adults). Contraindications: hypersensitivity/serious skin reactions, aspirin/NSAID-sensitive asthma or allergy, and perioperative CABG surgery. Avoid at >=30 weeks pregnancy (limit 20-30 weeks), advanced renal disease, and severe heart failure. Long-term monitoring (FDA 5.14): CBC (Hb/Hct), creatinine/eGFR, K+, AST/ALT, BP, and GI symptoms; lipids/HbA1c serve only baseline CV risk stratification.",
  "human_evidence_fr": "Zéro essai enregistré sur ClinicalTrials.gov pour vieillissement, longévité, sarcopénie ou fragilité. Les grands ECR portent uniquement sur la tolérance GI à court terme (28 jours) dans l'arthrose : MELISSA (n=9 323 ; EI GI 13% vs 19% sous diclofénac, PUB 5 vs 7 NS ; PMID 9783757), SELECT (n=8 656 ; EI GI 10,3% vs 15,4% sous piroxicam ; PMID 9783758) et méta-analyse 12 ECR (OR GI 0,64 ; PMID 10628593). Côté sécurité CV/mortalité : revue 19 études (risque vasculaire OR' 1,35 [1,18-1,55] ; PMID 25515365), étude UK THIN (IDM aOR 1,38 [1,17-1,63] ; PMID 29030657), cohorte vétérans âgés (mortalité aHR 1,49 [1,25-1,78] ; PMID 21276041). Revue Cochrane Alzheimer (classe AINS/COX-2) : nul sur la cognition, signal rénal/hépatique/mortalité (PMID 22336816).",
  "human_evidence_en": "Zero ClinicalTrials.gov studies for aging, longevity, sarcopenia, or frailty. Large human RCTs evaluate only short-term (28-day) OA GI tolerability: MELISSA (n=9,323; GI AEs 13% vs 19% diclofenac, PUBs 5 vs 7 NS; PMID 9783757), SELECT (n=8,656; GI AEs 10.3% vs 15.4% piroxicam; PMID 9783758), and 12-RCT meta-analysis (GI OR 0.64; PMID 10628593). CV/mortality signals are concerning: 19-study review (vascular OR' 1.35 [1.18-1.55]; PMID 25515365), UK THIN case-control (MI aOR 1.38 [1.17-1.63]; PMID 29030657), and elderly veterans cohort (all-cause mortality aHR 1.49 [1.25-1.78]; PMID 21276041). Cochrane AD class review found no cognitive benefit with higher Cr/LFTs/HTN and mortality trend (PMID 22336816).",
  "pk_liver_fr": "Biodisponibilité orale ~89% (capsules, notice FDA), liaison protéique >99,5%, demi-vie d'élimination ~15-20 h, état d'équilibre en 3-5 jours, clairance 7-8 mL/min et excrétion urinaire/fécale équilibrée sous forme de 4 métabolites inactifs (5'-carboxy 60%, 5'-hydroxyméthyl 9% ; PMID 9105543). Métabolisme hépatique majeur par CYP2C9 (mineur CYP3A4) : les variants génétiques réduisent nettement l'élimination (CYP2C9*1/*13 : ASC x2,43, clairance 37,9% ; CPIC : demi-dose initiale ou alternative si AS 1,0, alternative chez PM). Pas d'ajustement en insuffisance hépatique ou rénale légère à modérée (surveillance prudente) ; non recommandé si IR sévère, max 7,5 mg/j en hémodialyse (non dialysable).",
  "pk_liver_en": "Oral bioavailability ~89% (capsules, FDA label), >99.5% plasma protein binding, elimination t1/2 ~15-20 h, steady state in 3-5 days, clearance 7-8 mL/min, and balanced urinary/fecal excretion as 4 inactive metabolites (5'-carboxy 60%, 5'-hydroxymethyl 9%; PMID 9105543). Primarily hepatic CYP2C9 metabolism (minor CYP3A4): reduced-function variants markedly increase exposure (CYP2C9*1/*13: AUC 2.43x, clearance 37.9%; CPIC advises half starting dose or alternative at AS 1.0, and alternatives for PM). No adjustment in mild-moderate hepatic or renal impairment (caution/monitor); not recommended in severe renal impairment; 7.5 mg/day cap on hemodialysis (non-dialyzable).",
  "pmids": [
    "9783757",
    "9783758",
    "10628593",
    "25515365",
    "29030657",
    "21276041",
    "22336816",
    "42587039"
  ],
  "refs": [
    {
      "label": "FDA/DailyMed — Meloxicam Tablets USP Prescribing Information (2024)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=06a401f0-4380-4081-86ed-a309a25abf6b"
    },
    {
      "label": "CPIC Guideline — CYP2C9 and NSAIDs (Theken et al., 2020)",
      "url": "https://cpicpgx.org/guidelines/cpic-guideline-for-nsaids-based-on-cyp2c9-genotype/"
    },
    {
      "label": "MELISSA RCT — Hawkey et al., Br J Rheumatol 1998",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9783757/"
    },
    {
      "label": "CV/Renal Systematic Review — Asghar & Jamali, Inflammopharmacology 2015",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25515365/"
    },
    {
      "label": "MI Case-Control (UK THIN) — Dalal et al., Rheumatol Int 2017",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29030657/"
    },
    {
      "label": "Ageing Muscle Cdon/AMPK Study — Bae et al., Exp Mol Med 2026",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42587039/"
    }
  ]
}
```