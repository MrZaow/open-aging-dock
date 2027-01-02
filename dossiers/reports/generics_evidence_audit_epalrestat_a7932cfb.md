<!-- task_key=generics_evidence_audit:epalrestat | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Epalrestat — Translational Clinical Evidence Audit (TIER 3)

> **Rx-Only Notice:** Clinician-discussion evidence summary only — **not** personal dosing advice, a prescription, or self-medication guidance. Epalrestat is **not FDA- or EMA-approved** for diabetic neuropathy or longevity.

## 1. Classification & Regulatory Status
- **Verdict:** `TIER_3` (indication-restricted human RCTs; zero human longevity/mortality trials).
- **Category:** `cells` (reversible noncompetitive aldose reductase [AKR1B1/ALR2] inhibitor targeting polyol pathway flux, intracellular sorbitol accumulation, oxidative/glycation stress, and PMM2 enzyme stabilization).
- **Approvals:** Marketed on prescription in Japan (PMDA, 1992, *Kinedak*), China, and India for diabetic peripheral neuropathy (DPN). **Not approved** by the FDA (US) or EMA (EU). FDA granted Orphan Drug Designation for pediatric PMM2-CDG; Phase 3 trial **NCT04925960** is listed as `TERMINATED` on ClinicalTrials.gov without verified pivotal efficacy outcomes here.
- **Off-Label / Longevity Status:** Strictly experimental; no RCTs in healthy aging, mortality, frailty, cognition, or primary CVD prevention.

## 2. Landmark Human Trials & Evidence
- **ADCT 3-Year Multicenter RCT (Hotta et al., *Diabetes Care* 2006, PMID 16801576; Matsuoka et al., 2007, PMID 17599629):** Open-label RCT across 112 Japanese sites (603 randomized; n=289 epalrestat vs n=305 control analyzed) in mild DPN (median MNCV >=40 m/s, HbA1c <=9.0%). Between-group 3-year median MNCV difference was **1.6 m/s (P<0.001)**, with slower decline in F-wave latency, vibration perception threshold, and subjective symptoms (numbness, cramping). Cardiovascular autonomic measures were non-significant. Open-label design carries bias risk.
- **ADCT Subgroup & Microvascular Sub-Analyses (PMID 18644069; Hotta et al., *Diabet Med* 2012, PMID 22507139):** Largest benefit occurred at **HbA1c <=7.0%** (OR ~4:1 vs ~2:1 overall) and absent/mild retinopathy. Post-hoc multivariate analysis (n=52 vs n=57) showed lower retinopathy/nephropathy progression (OR 0.323, P=0.014); small sample limits certainty.
- **Japan Post-Marketing Surveillance (*J Diabetes Complications* 1996, PMID 8807467):** Observational cohort (3–12 months) reported 75% subjective symptom improvement, 36% nerve test improvement, and **129/5,249 (2.5%)** adverse drug reactions (none severe in that cohort).
- **Combination Meta-Analyses & Other RCTs:** Triple therapy (ALA + epalrestat + mecobalamin; 9 RCTs, N=1,153; Ran et al. 2024, PMID 38330524) yielded OR 3.74 (95% CI 2.57–5.45) vs mono/dual therapy. ALA + epalrestat (20 RCTs, N=1,894; Zhao et al. 2018, PMID 29926837) improved response and nerve conduction velocity. In early diabetic nephropathy (3-mo RCT, n=120; Liu et al. 2020, PMID 32444327), renal Doppler flow improved while **FBG, BP, LDL, TG, TC, HDL, uric acid, WC, and BMI showed no significant change**. A 12-wk RCT (n=80, PMID 41961401) noted add-on benefit with tadalafil in diabetic neurovascular ED. Most recent RCTs are Chinese and methodologically modest.
- **Preclinical Repurposing Signals:** Epalrestat boosted mutant PMM2 activity 30–400% in patient fibroblasts (Iyer et al. 2019, PMID 31636082). Mouse liver data conflict: oxidative stress/profibrotic markers (Le et al. 2018, PMID 28204799) vs NLRP3/NASH attenuation (Shi et al. 2023, PMID 37805545).

## 3. Observed Trial Regimens (No Personal Dosing Advice)
- Japan-labeled and ADCT regimen: **50 mg orally TID before meals (150 mg/day)**; historical retinopathy studies (PMID 8312678) tested up to 300 mg/day for 1–3 years. No longevity regimen exists.

## 4. PK, Contraindications, Safety & Lab Monitoring
- **Pharmacokinetics (PMDA *Kinedak*; PMID 37971280):** Tmax ~1–1.05 h, t1/2 ~1.1–1.8 h, plasma protein binding **90.1%**. Extensive hepatic Phase I hydroxylation and Phase II glucuronidation/sulfation; renal excretion of conjugated metabolites. Major CYP450 isoenzymes remain uncharacterized; limited PK data in severe hepatic or renal impairment.
- **Contraindications & Warnings:** Known hypersensitivity (contraindication). Pregnancy/lactation: avoid unless benefit outweighs risk (rat milk transfer). Serious warnings include **fulminant hepatitis, marked AST/ALT elevation, jaundice, hepatic failure, and rare thrombocytopenia**, plus GI upset and rash. Preclinical liver fibrosis signal (PMID 28204799) reinforces caution.
- **Lab Monitoring (Clinician Discussion):** (1) **Liver panel (AST, ALT, ALP, bilirubin)** baseline/periodic; (2) **CBC/platelets** periodically; (3) **eGFR/creatinine & K+** (renal clearance; K+ per standard diabetes/RAAS/SGLT2i care — no established direct hyperkalemia risk); (4) **HbA1c & lipids** (efficacy strongest <=7.0%; neutral lipids in PMID 32444327); (5) **Urinalysis:** benign brownish-yellow to red urine may cause **false-positive qualitative bilirubin/ketone dipsticks**.

```json
{
  "id": "epalrestat",
  "tier": 3,
  "category": "cells",
  "rx": true,
  "name_fr": "Épalrestat",
  "name_en": "Epalrestat",
  "subtitle_fr": "Inhibiteur de l'aldose réductase (voie des polyols) — neuropathie diabétique",
  "subtitle_en": "Aldose reductase inhibitor (polyol pathway) — diabetic neuropathy",
  "verdict_fr": "Tier 3 — Preuves cliniques restreintes à la neuropathie diabétique ; aucun ECR de longévité humaine.",
  "verdict_en": "Tier 3 — Human evidence limited to diabetic neuropathy; no human longevity RCTs.",
  "profile_fr": "L'épalrestat est un dérivé d'acide carboxylique inhibiteur réversible non compétitif de l'aldose réductase (AKR1B1/ALR2). En réduisant le flux dans la voie des polyols sous hyperglycémie, il limite l'accumulation intracellulaire de sorbitol, le stress oxydatif et la dysfonction microvasculaire. Il est approuvé sur ordonnance au Japon (Kinedak, 1992), en Chine et en Inde pour la neuropathie diabétique périphérique, mais n'est pas approuvé par la FDA ni par l'EMA (désignation orpheline FDA uniquement pour le PMM2-CDG). Aucune donnée clinique n'établit un bénéfice de longévité chez le sujet sain ; son profil relève de la discussion médicale spécialisée hors indication.",
  "profile_en": "Epalrestat is a carboxylic acid derivative acting as a reversible, noncompetitive inhibitor of aldose reductase (AKR1B1/ALR2). By curbing hyperglycemia-driven polyol pathway flux, it lowers intracellular sorbitol accumulation, oxidative stress, and microvascular injury. It is prescription-approved in Japan (Kinedak, 1992), China, and India for diabetic peripheral neuropathy, but is not approved by the FDA or EMA (FDA Orphan Drug Designation only for PMM2-CDG). No human evidence supports longevity benefits in healthy adults; it remains strictly a physician-discussion topic for off-label or exploratory research.",
  "dose_form_fr": "Voie orale sur ordonnance (comprimés de 50 mg au Japon/Asie). Schéma observé dans l'essai pivot ADCT et l'étiquetage japonais : 50 mg trois fois par jour avant les repas (150 mg/jour). Des essais historiques en rétinopathie ont évalué jusqu'à 300 mg/jour (PMID 8312678). Aucune posologie de longévité n'est validée ; ces schémas d'essai ne constituent en aucun cas un conseil posologique personnel ni une incitation à l'automédication.",
  "dose_form_en": "Prescription oral tablet (50 mg in Japan/Asia). The regimen observed in the landmark ADCT trial and Japanese labeling is 50 mg three times daily before meals (150 mg/day). Historical retinopathy studies explored up to 300 mg/day (PMID 8312678). No longevity regimen is established; these observed trial regimens are purely descriptive and are not personal dosing advice or an endorsement of self-medication.",
  "safety_fr": "Contre-indication : hypersensibilité connue. Prudence/éviction pendant la grossesse et l'allaitement (passage lacté chez le rat). Effets indésirables notables : élévations des transaminases (AST/ALT), rares hépatites fulminantes, ictère, insuffisance hépatique, thrombocytopénie rare et troubles digestifs. Chez la souris, un signal préclinique de stress oxydatif et de fibrogenèse hépatique a été observé (PMID 28204799). Suivi biologique à discuter avec le médecin : bilan hépatique (AST/ALT, PAL, bilirubine), NFS/plaquettes, DFG/créatinine et K+ (suivi diabétique standard), HbA1c et bilan lipidique (neutre dans PMID 32444327). Coloration brun-jaune à rouge des urines pouvant fausser les bandelettes bilirubine/cétones.",
  "safety_en": "Contraindication: known hypersensitivity. Caution/avoidance in pregnancy and lactation (rat milk transfer). Key warnings include AST/ALT elevations, rare fulminant hepatitis, jaundice, liver failure, rare thrombocytopenia, and GI upset. A murine study flagged hepatic oxidative stress and profibrotic signaling (PMID 28204799). Lab monitoring to discuss with a clinician: liver panel (AST/ALT, ALP, bilirubin), CBC/platelets, eGFR/creatinine and K+ (standard diabetic/RAAS care), HbA1c, and lipids (neutral in PMID 32444327). Benign brownish-yellow to red urine discoloration can interfere with bilirubin/ketone dipsticks.",
  "human_evidence_fr": "L'essai pivot ouvert ADCT (3 ans, Japon, n=289 vs n=305 analysés ; PMID 16801576, 17599629) a montré une différence de vitesse de conduction motrice médiane de 1,6 m/s (P<0,001) et une amélioration des symptômes neuropathiques, surtout si HbA1c <=7,0 % et microangiopathie débutante ; la fonction autonome cardiaque restait non significative. Une sous-analyse (n=109 ; PMID 22507139) suggère une moindre progression rétinopathie/néphropathie (OR 0,323). La surveillance japonaise (n=5 249 ; PMID 8807467) relève 2,5 % d'effets indésirables non sévères. Une méta-analyse 2024 (9 ECR, N=1 153 ; PMID 38330524) favorise la trithérapie avec acide alpha-lipoïque et mécobalamine (OR 3,74). Aucun ECR sur la mortalité ni le vieillissement. L'essai de phase 3 PMM2-CDG (NCT04925960) figure comme TERMINATED.",
  "human_evidence_en": "The landmark 3-year open-label ADCT RCT (Japan, n=289 vs n=305 analyzed; PMIDs 16801576, 17599629) showed a 1.6 m/s median motor nerve conduction difference (P<0.001) and improved neuropathy symptoms, strongest at HbA1c <=7.0% with mild microangiopathy; cardiovascular autonomic outcomes were not significant. A small sub-analysis (n=109; PMID 22507139) suggested slower retinopathy/nephropathy progression (OR 0.323). Japanese post-marketing data (n=5,249; PMID 8807467) noted 2.5% non-severe ADRs. A 2024 meta-analysis (9 RCTs, N=1,153; PMID 38330524) favored triple therapy with alpha-lipoic acid and mecobalamin (OR 3.74). No mortality or healthy-aging RCTs exist; PMM2-CDG Phase 3 trial NCT04925960 is listed as TERMINATED.",
  "pk_liver_fr": "Absorption orale rapide (Tmax ~1 à 1,05 h) avec demi-vie terminale courte (~1,1 à 1,8 h) et forte liaison aux protéines plasmatiques (90,1 % selon la notice PMDA Kinedak). Biotransformation hépatique marquée (hydroxylation phase I puis glucurono-/sulfoconjugaison phase II) ; les isoenzymes CYP450 majeures ne sont pas clairement caractérisées. Excrétion principalement rénale sous forme de métabolites conjugués. Les données pharmacocinétiques restent limitées en insuffisance hépatique ou rénale sévère, justifiant un suivi hépatique (AST/ALT, bilirubine) et rénal (DFG) attentif en cas d'usage prolongé.",
  "pk_liver_en": "Rapid oral absorption (Tmax ~1–1.05 h), short terminal half-life (~1.1–1.8 h), and high plasma protein binding (90.1% per PMDA Kinedak labeling). Undergoes extensive hepatic biotransformation (Phase I hydroxylation followed by Phase II glucuronidation/sulfation), with specific major CYP450 isoenzymes not definitively characterized. Cleared primarily via renal excretion as conjugated metabolites. Formal PK data in severe hepatic or renal impairment are limited, warranting periodic liver enzyme (AST/ALT, bilirubin) and renal function (eGFR) monitoring during prolonged physician-supervised therapy.",
  "pmids": [
    "16801576",
    "17599629",
    "22507139",
    "8807467",
    "38330524",
    "32444327",
    "28204799",
    "31636082"
  ],
  "refs": [
    {
      "label": "ADCT 3-year RCT (Hotta et al., Diabetes Care 2006)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16801576/"
    },
    {
      "label": "ADCT microvascular sub-analysis (Hotta et al., Diabet Med 2012)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22507139/"
    },
    {
      "label": "Japan post-marketing study, n=5,249 (J Diabetes Complications 1996)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8807467/"
    },
    {
      "label": "Triple-therapy DPN meta-analysis (Ran et al., 2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38330524/"
    },
    {
      "label": "Murine hepatic safety study (Le et al., Toxicol Sci 2018)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28204799/"
    },
    {
      "label": "PMM2-CDG Phase 3 trial (NCT04925960, ClinicalTrials.gov)",
      "url": "https://clinicaltrials.gov/study/NCT04925960"
    }
  ]
}
```