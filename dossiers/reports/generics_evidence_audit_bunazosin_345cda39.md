<!-- task_key=generics_evidence_audit:bunazosin | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Bunazosin — Translational Clinical Evidence Audit (Rx, Off-Label Longevity Review)

> **Doctor-Discussion Summary Only:** Bunazosin (rx: true) is a prescription-only selective α1-adrenoceptor antagonist. This audit summarizes clinical trials strictly for clinician discussion—**never** personal dosing or self-medication advice.

## Verdict: TIER_3 — Limited Surrogate Evidence; No Longevity Outcome Basis

Bunazosin (CAS 52712-76-2; C19H27N5O3, MW 373.4; Detantol R) is **not FDA-approved** (no US NDA/ANDA) and lacks **centralized EMA approval** (ChEMBL `first_approval: null`), though marketed regionally in Asia (e.g., Japan) for hypertension and glaucoma (0.01% eye drops). **Longevity or primary-prevention use in normotensive adults is strictly off-label and unsupported**: zero human lifespan, mortality, or MACE trials exist, and no preclinical lifespan-extension studies are indexed in PubMed.

## Landmark Human Clinical Trials & Observed Regimens

*(Study protocols only—never prescribing advice.)*

- **Valsartan Add-on RCT — Yang et al., 2013 (PMID 27122680; NCT00130156, Phase 4):** In 93 patients uncontrolled on valsartan 80 mg/d, 8 weeks of ER bunazosin (n=47; mean 2.8 mg/d) vs ER doxazosin (n=46; mean 3.6 mg/d) lowered BP comparably (-13.2/-9.3 vs -9.2/-8.5 mmHg, p<0.001). In stage 2 HTN, bunazosin cut sitting SBP more (-14.4 ± 8.1 vs -6.6 ± 13.8 mmHg, p=0.015) and improved night-day BP ratios (p=0.04). Metabolic markers were unchanged; drug-related AEs were 6% vs 20% (p=0.058).
- **BP & Orthostatic Tolerance RCT — Langenfeld et al., 1996 (PMID 9140791):** Multicenter double-blind RCT (n=358, 12 wk) vs nitrendipine showed similar DBP (-6.1 vs -6.9 mmHg) and SBP (-4.4 vs -7.0 mmHg) drops (NS). Provocative first-dose pre-collapse was higher on bunazosin (17 vs 2, p<0.05), but daily-life orthostasis was equal (0.8%), with fewer AEs (43.8% vs 63.6%) and dropouts (1.3% vs 13.6%, p<0.001).
- **Lipids RCT — Schmitz et al., 1996 (PMID 8973753):** Double-blind RCT (n=174, 6 mo) vs atenolol. Bunazosin raised HDL-C with neutral LDL-C/TG/ApoB, improving atherogenic index vs atenolol (which worsened lipids).
- **Insulin Sensitivity RCTs — Eriksson et al., 1996 (PMID 8986932) & Bönner et al., 1997 (PMID 9140673):** In T2DM + HTN (n=47, 16 wk; ER 3–12 mg/d studied), clamp glucose utilization beat atenolol (3.52 vs 2.86, p<0.05) with stable HbA1c. In obese nondiabetic HTN (n=32, 12 wk; 6–12 mg/d studied), ivGTT glucose AUC fell 30% vs +26.8% on atenolol and clamp sensitivity rose +13.2% vs -21.9% (p<0.05). *Caveat:* atenolol impairs insulin sensitivity, inflating relative contrast; superiority vs RAS blockers or SGLT2i is unproven.
- **Glaucoma RCT — Kobayashi et al., 2004 (PMID 14704548):** In 120 eyes on latanoprost or timolol, topical bunazosin 0.01% BID cut IOP an extra ~2.8 mmHg at 12 wk vs placebo (p<0.01).

## Class-Level Cardiovascular Warning (ALLHAT)

No outcome trial proves bunazosin avoids the quinazoline α1-blocker class warning. In **ALLHAT (PMID 10789664; n=24,335, median 3.3 y)**, doxazosin stopped early vs chlorthalidone for doubled heart failure risk (**RR 2.04**, 95% CI 1.79–2.32, p<0.001), higher stroke (RR 1.19, p=0.04), and combined CVD (RR 1.25, p<0.001), with no mortality benefit (RR 1.03, p=0.56). Rat-heart data (PMID 18427952) suggest milder electrophysiological effects vs doxazosin, but human clinical equivalence is unproven.

## Pharmacokinetics, Contraindications & Lab Monitoring

- **PK / Clearance:** ER bioavailability ~81% vs IR, tmax ~4 h, t1/2 ~12 h (PMID 8929232). Mainly hepatic metabolism; unchanged urine excretion <1.1% on ER (PMID 7848330) vs ~10% in review (PMID 8929232). Specific human CYP isoforms are **not established in indexed PubMed records**. After 6 mg oral dosing (n=37, PMID 7908631), mean AUC rose ~1.6× in cirrhosis and ~3.1× in moderate CKD (GFR ~38 mL/min, p<0.05).
- **Contraindications / Precautions:** Hypersensitivity; orthostatic hypotension/syncope history; decompensated HF or high-risk CVD monotherapy; severe hepatic/renal impairment without specialist review; planned cataract surgery (IFIS risk, PMID 18653615); additive hypotension with PDE5 inhibitors/vasodilators.
- **Monitoring:** Supine/standing BP (first-dose & titration), ambulatory night-day BP, HF signs/weight/edema, eGFR/creatinine, AST/ALT/bilirubin, K+/Na+ (with diuretic/ARB), fasting lipids, HbA1c/glucose, and ophthalmic surgical screening.

```json
{
  "id": "bunazosin",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Bunazosine",
  "name_en": "Bunazosin",
  "subtitle_fr": "Alpha-1 bloquant quinazoline — essais PA & insulinosensibilité, sans données longévité",
  "subtitle_en": "Quinazoline alpha-1 blocker — BP & insulin-sensitivity RCTs, no longevity outcomes",
  "verdict_fr": "Tier 3 : substituts cardiométaboliques modestes, zéro essai mortalité/longévité, alerte IC de classe (ALLHAT).",
  "verdict_en": "Tier 3: modest cardiometabolic surrogates, zero mortality/longevity trials, class HF warning (ALLHAT).",
  "profile_fr": "La bunazosine (CAS 52712-76-2, Detantol R) est un antagoniste sélectif des récepteurs alpha-1 adrénergiques de la famille des quinazolines (rx uniquement). Elle n'est pas approuvée par la FDA ni par l'EMA de manière centralisée, mais commercialisée en Asie (ex. Japon) contre l'hypertension artérielle et en collyre à 0,01 % dans le glaucome. En médecine de la longévité, tout usage est strictement hors AMM et sans preuve de prolongation de vie ou de réduction de mortalité. Malgré des essais de phase 3/4 sur la pression artérielle, le HDL-C et la sensibilité à l'insuline (comparée à l'aténolol), l'absence d'essai clinique d'événements cardiovasculaires majeurs et le signal d'insuffisance cardiaque de classe des alpha-1 bloquants (ALLHAT) limitent son intérêt à la discussion médicale spécialisée.",
  "profile_en": "Bunazosin (CAS 52712-76-2, Detantol R) is a prescription-only quinazoline selective alpha-1 adrenoceptor antagonist. It is not FDA-approved (no US NDA/ANDA) and lacks centralized EMA approval, though marketed regionally in Asia (e.g., Japan) for essential hypertension and as a 0.01% ophthalmic solution for glaucoma. Any longevity or primary-prevention use in healthy adults is strictly off-label with zero lifespan, all-cause mortality, or MACE outcome trials. While RCTs show antihypertensive efficacy and neutral-to-favorable HDL-C and insulin-sensitivity surrogates relative to atenolol, the absence of bunazosin outcome data and the quinazoline alpha-1 blocker heart-failure class warning (ALLHAT) restrict its role to physician-guided clinical discussion.",
  "dose_form_fr": "Synthèse destinée au médecin uniquement — aucune posologie personnelle. Formulations étudiées : comprimés à libération prolongée (LP) et collyre 0,01 %. Schémas observés dans les essais cliniques : 2,8 mg/j en moyenne (LP) ajoutés au valsartan sur 8 semaines (PMID 27122680) ; 3, 6 ou 12 mg/j (LP) sur 16 semaines chez le diabétique de type 2 hypertendu (PMID 8986932) ; 6 ou 12 mg/j sur 12 semaines chez l'hypertendu obèse (PMID 9140673) ; collyre 0,01 % deux fois par jour en appoint du latanoprost ou du timolol (PMID 14704548). La marge orthostatique initiale impose toute titration exclusivement sous supervision médicale.",
  "dose_form_en": "Doctor-discussion summary only — not personal dosing advice. Studied formulations: extended-release (ER) oral tablets and 0.01% eye drops. Observed clinical trial regimens: mean 2.8 mg/day ER added to valsartan for 8 weeks (PMID 27122680); 3, 6, or 12 mg/day ER for 16 weeks in hypertensive T2DM (PMID 8986932); 6 or 12 mg/day for 12 weeks in obese nondiabetic hypertension (PMID 9140673); and topical 0.01% twice daily adjunct to latanoprost or timolol (PMID 14704548). First-dose orthostatic risk requires clinician-only supervision for any initiation or titration.",
  "safety_fr": "Effets indésirables notables : hypotension orthostatique de première dose (pré-collapsus provoqué plus fréquent que la nitrendipine : 17 vs 2, p<0,05, mais fréquence quotidienne identique à 0,8 %, PMID 9140791), vertiges, céphalées. Alerte majeure de classe (ALLHAT, doxazosine vs chlorthalidone, PMID 10789664) : risque doublé d'insuffisance cardiaque (RR 2,04), hausse des AVC (RR 1,19) et des événements CV combinés (RR 1,25). Contre-indications/précautions : hypersensibilité, antécédent de syncope orthostatique, insuffisance cardiaque, chirurgie de la cataracte prévue (risque de syndrome de l'iris flasque peropératoire, IFIS), association aux inhibiteurs de PDE5. Suivi biologique et clinique : PA couchée/debout, signes d'IC, eGFR/créatinine, bilan hépatique, K+/Na+ (si diurétique/ARA2), bilan lipidique, HbA1c/glycémie.",
  "safety_en": "Key risks: first-dose orthostatic hypotension (more provocative pre-collapses than nitrendipine: 17 vs 2, p<0.05, though identical 0.8% daily-life rate, PMID 9140791), dizziness, headache. Major class warning (ALLHAT, doxazosin vs chlorthalidone, PMID 10789664): doubled heart failure risk (RR 2.04), increased stroke (RR 1.19), and combined CVD (RR 1.25). Contraindications/precautions: hypersensitivity, orthostatic syncope history, decompensated HF, high-risk CVD monotherapy, planned cataract surgery (alpha-1 blocker IFIS risk), additive hypotension with PDE5 inhibitors or vasodilators. Monitoring: supine/standing BP, HF symptoms/weight, eGFR/creatinine, liver enzymes, K+/Na+ (with diuretics/ARBs), fasting lipids, and HbA1c/glucose.",
  "human_evidence_fr": "Essais randomisés disponibles (aucun critère de mortalité ou longévité) : (1) Add-on au valsartan 80 mg/j (n=93, 8 sem., PMID 27122680) : baisse PA -13,2/-9,3 vs -9,2/-8,5 mmHg (doxazosine) et meilleure PAS en HTA stade 2 (-14,4 vs -6,6 mmHg, p=0,015), métabolisme neutre. (2) Double aveugle vs nitrendipine (n=358, 12 sem., PMID 9140791) : efficacité PA similaire, moins d'arrêts pour effets indésirables (1,3 % vs 13,6 %, p<0,001). (3) Double aveugle vs aténolol (n=174, 6 mois, PMID 8973753) : hausse HDL-C et index athérogène favorable vs bêtabloquant. (4) Clamp euglycémique vs aténolol chez DT2 (n=47, PMID 8986932) et obèses (n=32, PMID 9140673) : meilleure sensibilité à l'insuline (biais : l'aténolol la dégrade). (5) Collyre 0,01 % (n=120, PMID 14704548) : -2,8 mmHg de PIO supplémentaire à 12 semaines.",
  "human_evidence_en": "Published human RCTs (zero mortality or lifespan endpoints): (1) Add-on to valsartan 80 mg/d (n=93, 8 wk, PMID 27122680): BP fell -13.2/-9.3 vs -9.2/-8.5 mmHg (doxazosin), greater stage-2 SBP drop (-14.4 vs -6.6 mmHg, p=0.015), neutral metabolic profile. (2) Double-blind vs nitrendipine (n=358, 12 wk, PMID 9140791): similar BP reduction, fewer AE discontinuations (1.3% vs 13.6%, p<0.001). (3) Double-blind vs atenolol (n=174, 6 mo, PMID 8973753): higher HDL-C and better atherogenic index vs beta-blocker. (4) Euglycemic clamp vs atenolol in T2DM (n=47, PMID 8986932) and obese HTN (n=32, PMID 9140673): superior insulin sensitivity (confounded by atenolol's adverse metabolic effect). (5) Eye drops 0.01% (n=120, PMID 14704548): extra -2.8 mmHg IOP reduction at 12 weeks.",
  "pk_liver_fr": "La forme LP présente une biodisponibilité relative d'environ 81 % face à la forme immédiate, un Tmax proche de 4 h et une demi-vie d'élimination voisine de 12 h (données publiées). L'élimination est principalement hépatique ; l'excrétion urinaire sous forme inchangée est faible (<1,1 % mesurée sous forme LP, jusqu'à ~10 % citée en revue). Les isoformes humaines exactes du cytochrome P450 (CYP) impliquées ne sont pas caractérisées dans la littérature PubMed indexée : prudence face aux inhibiteurs/inducteurs enzymatiques. Après dose orale unique de 6 mg (n=37, PMID 7908631), l'exposition (AUC) est multipliée par ~1,6 en cas de cirrhose hépatique et par ~3,1 en cas d'insuffisance rénale modérée (DFG ~38 mL/min, p<0,05), justifiant un suivi étroit et un avis médical spécialisé.",
  "pk_liver_en": "The extended-release (ER) formulation shows ~81% relative bioavailability vs immediate release, Tmax ~4 h, and elimination half-life ~12 h in published PK reviews. Clearance is predominantly hepatic, with low unchanged urinary excretion (<1.1% measured with ER dosing; ~10% cited in older review literature). Specific human CYP isoforms responsible for bunazosin metabolism are not established in indexed PubMed literature, warranting general caution with strong CYP modulators. Following a single 6 mg oral dose (n=37, PMID 7908631), mean AUC rose ~1.6-fold in biopsy-proven liver cirrhosis and ~3.1-fold in moderate renal impairment (GFR ~38 mL/min, p<0.05), underscoring the need for careful clinical dose consideration in hepatic or renal disease.",
  "pmids": [
    "27122680",
    "9140791",
    "8973753",
    "8986932",
    "9140673",
    "14704548",
    "7908631",
    "10789664"
  ],
  "refs": [
    {
      "label": "PubMed — Yang et al. 2013 (ER bunazosin vs doxazosin + valsartan)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27122680/"
    },
    {
      "label": "PubMed — Langenfeld et al. 1996 (vs nitrendipine, n=358)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9140791/"
    },
    {
      "label": "PubMed — Eriksson et al. 1996 (T2DM insulin clamp RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8986932/"
    },
    {
      "label": "PubMed — Halabi et al. 1993 (hepatic/renal impairment PK)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7908631/"
    },
    {
      "label": "PubMed — ALLHAT 2000 (alpha-1 blocker CHF class warning)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10789664/"
    },
    {
      "label": "ClinicalTrials.gov — NCT00130156 (Phase 4 valsartan add-on)",
      "url": "https://clinicaltrials.gov/study/NCT00130156"
    }
  ]
}
```