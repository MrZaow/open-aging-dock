<!-- task_key=generics_evidence_audit:maxacalcitol | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Verdict: `TIER_3` (Rx-Only Doctor-Discussion Summary)

Maxacalcitol (22-oxacalcitriol, OCT; **Oxarol**) is a synthetic active vitamin D3 analog and VDR activator approved **only in Japan** (PMDA: IV injection 2000, topical ointment 2001, plus generics) and **Taiwan** (IV, 2018) for secondary hyperparathyroidism (SHPT) in hemodialysis and topical plaque psoriasis. It is **NOT approved by the US FDA or EU EMA**, has **zero human RCTs assessing aging, lifespan, frailty, or healthspan**, and **is unsupported for off-label longevity use**.

## 1. Landmark Human Clinical Evidence

- **Calcification Propensity & Functional Endpoints — VICTORY (`PMID: 33685864`, *Clin J Am Soc Nephrol* 2021; UMIN000030636 / jRCTs051180156):** Multicenter, open-label, blinded-endpoint RCT across 23 Japanese dialysis centers (425 screened, 326 randomized, 321 ITT; median age 66 y, 35% women), 12 months. Median serum calcification propensity (**T50**, CKD calcification/mortality surrogate) rose from 116 (IQR 90–151) to 131 min (102–176) on IV maxacalcitol vs 123 (98–174) to 166 min (127–218) on IV etelcalcetide — **significantly inferior to etelcalcetide** (difference in change: **20 min, 95% CI 7–34, P=0.004**). **No significant difference** in handgrip strength or cognition (Dementia Assessment Sheet).
- **SHPT Active-Comparator RCTs:**
  - **Phase 3 M11-517 (`PMID: 25363733`, *Ther Apher Dial* 2015):** Double-blind, 12-week RCT (n=255: 127 paricalcitol, 128 maxacalcitol). Target iPTH without hypercalcemia (last 3 weeks): **30.5% maxacalcitol vs 27.7% paricalcitol** (95% CI −14.34% to 8.79%, P=0.353; paricalcitol failed −5% non-inferiority). Comparable safety.
  - **Crossover vs Calcitriol (`PMID: 17269594`, *Clin Nephrol* 2007):** 12-week multicenter crossover (n=31). Equivalent control at a **5.5:1 monthly dose ratio** (49.3±23.7 vs 9.0±3.8 µg/month); similar Ca (2.40 vs 2.42 mmol/L, p=0.71), P (1.97 vs 2.00 mmol/L, p=0.64), iPTH (267 vs 343 pg/mL, p=0.11).
  - **1-Year Durability (`PMID: 11576942`, *Am J Kidney Dis* 2001):** >60% sustained >30% iPTH reduction up to 1 year with lower bone turnover markers, requiring vigilance for hypercalcemia and PTH oversuppression.
- **Dermatologic RCTs & Meta-Analysis:**
  - **Phase II Psoriasis (`PMID: 10468799`, *Br J Dermatol* 1999):** Double-blind left-vs-right RCT (n=144, 8 wk). All strengths (6–50 µg/g) beat placebo (P<0.01); **25 µg/g** showed highest marked improvement/clearance (**55%** vs 46% calcipotriol 50 µg/g). 12 AE withdrawals (4 drug-related).
  - **Phase III PPP (`PMID: 26282062`, *J Dermatol* 2016) & Cochrane 2020 (`PMID: 31958161`):** Moderate/severe palmoplantar pustulosis RCT (n=188, 8 wk) reduced total skin score vs placebo (5.0±0.20 vs 6.9±0.20, P<0.0001; AEs 11.6% vs 9.7%). Cochrane 2020: clearance **RR 7.83 (95% CI 1.85–33.12; low-certainty)**, adverse effects **RR 0.87 (0.64–1.19; moderate-certainty)**.
- **Preclinical/Observational Signal (`PMID: 33206298`):** Retrospective dialysis cohort suggested slower LVH progression alongside calcineurin–NFAT inhibition in rats; hypothesis-generating only.

## 2. Observed Trial Regimens *(NOT Personal Dosing Advice)*

- **IV SHPT (hemodialysis):** 2.5, 5, or 10 µg ampoules; VICTORY tested **5 or 10 µg thrice weekly** IV (`PMID: 33685864`), titrated strictly to iPTH and corrected Ca²⁺.
- **Topical (dermatology):** **25 µg/g ointment** once daily (psoriasis, `PMID: 10468799`) or twice daily for 8 wk (PPP, `PMID: 26282062`).

## 3. PK, Lab Monitoring & Contraindications

- **PK/Liver:** C22-oxygen substitution markedly reduces DBP binding vs calcitriol, accelerating clearance and shortening plasma half-life while retaining parathyroid VDR activity. Metabolized via **CYP3A4** and **CYP24A1**. Population PK-PD modeling (`PMID: 34488237`) showed ~40% higher exposure in Taiwanese vs Japanese subjects with no clinically relevant simulated Ca/PTH difference. Severe hepatic impairment data are limited.
- **Contraindications & Interactions:** Hypercalcemia, vitamin D toxicity/hypervitaminosis D, hypersensitivity. Key interactions: **digitalis glycosides** (hypercalcemia-induced arrhythmias), calcium-based phosphate binders, CYP3A4 inhibitors/inducers. Extensive topical application risks systemic absorption.
- **Lab Monitoring (Rx use):** Albumin-corrected **Ca²⁺**, **phosphate**, **iPTH**, **eGFR/creatinine**, **ALP**, **albumin**, **25(OH)D**; **K⁺ and ECG** in CKD or on digitalis. **Lipids/HbA1c** serve only as routine cardiometabolic baseline, not drug-specific toxicity markers.

## 4. Off-Label Status & Takeaway

Off-label globally for longevity and unapproved by FDA/EMA. Inferiority to etelcalcetide on T50, null grip/cognition outcomes, absent mortality RCTs, and calcemic/vascular-calcification risks support **TIER_3**: specialist discussion strictly for approved SHPT/dermatology indications only.

```json
{
  "id": "maxacalcitol",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Maxacalcitol (22-oxacalcitriol)",
  "name_en": "Maxacalcitol (22-oxacalcitriol)",
  "subtitle_fr": "Analogue actif de la vitamine D3 (VDRA) — approuvé Japon/Taïwan (SHPT, psoriasis), non approuvé FDA/EMA, sans essai de longévité",
  "subtitle_en": "Active vitamin D3 analog (VDRA) — approved in Japan/Taiwan (SHPT, psoriasis), not FDA/EMA-approved, zero longevity RCTs",
  "verdict_fr": "TIER 3 — Aucun essai de longévité humaine ; usage Rx restreint (SHPT/psoriasis), inférieur à l’ételcalcétide sur T50 (calcification).",
  "verdict_en": "TIER 3 — Zero human longevity trials; narrow Rx niche (SHPT/psoriasis), inferior to etelcalcetide on T50 calcification propensity.",
  "profile_fr": "Le maxacalcitol (22-oxacalcitriol, OCT, Oxarol) est un analogue synthétique de la vitamine D3 active, activateur du récepteur VDR conçu au Japon pour freiner la PTH et la prolifération kératinocytaire tout en limitant l'hypercalcémie prolongée par rapport au calcitriol. Sur le plan translationnel, l'intérêt cardiorénal repose sur des signaux précliniques et observationnels (calcification vasculaire, hypertrophie ventriculaire gauche via calcineurine-NFAT, protection podocytaire). Toutefois, aucun essai randomisé n'évalue la longévité, la fragilité ou la mortalité chez l'adulte vieillissant sans dialyse. Non approuvé par la FDA ni l'EMA, il est hors AMM et non étayé pour la longévité générale.",
  "profile_en": "Maxacalcitol (22-oxacalcitriol, OCT, Oxarol) is a synthetic active vitamin D3 analog and vitamin D receptor activator (VDRA) developed in Japan to suppress parathyroid hormone (PTH) and keratinocyte proliferation with less prolonged hypercalcemia than calcitriol. Translational cardiorenal interest stems from preclinical and observational signals (vascular mineralization, left ventricular hypertrophy via calcineurin-NFAT, and podocyte protection). However, zero randomized trials evaluate lifespan, frailty, healthspan, or mortality in non-dialysis aging adults. It lacks FDA and EMA marketing authorization and remains strictly off-label and unsupported for general longevity discussion.",
  "dose_form_fr": "Synthèse de discussion médicale uniquement — aucune posologie personnelle ni auto-médication. Formes commercialisées au Japon (Oxarol et génériques) et à Taïwan (IV) : solution injectable IV (2,5 / 5 / 10 µg) pour l'hyperparathyroïdie secondaire (SHPT) sous hémodialyse, et pommade topique à 25 µg/g (0,0025 %) pour le psoriasis en plaques. Schémas observés dans les essais : IV 5 ou 10 µg trois fois par semaine en dialyse (essai VICTORY, PMID 33685864), ou ratio de dose mensuel 5,5:1 face au calcitriol IV (PMID 17269594) ; pommade 25 µg/g une à deux fois par jour pendant 8 semaines en dermatologie (PMID 10468799, 26282062). Hors AMM et non validé en longévité.",
  "dose_form_en": "Doctor-discussion summary only — no personal dosing or self-medication advice. Regional marketed forms in Japan (Oxarol and generics) and Taiwan (IV): intravenous injection (2.5 / 5 / 10 µg) for hemodialysis secondary hyperparathyroidism (SHPT), and topical ointment 25 µg/g (0.0025%) for plaque psoriasis. Observed trial regimens only: IV 5 or 10 µg thrice weekly during hemodialysis (VICTORY, PMID 33685864), or a 5.5:1 monthly dose ratio versus IV calcitriol (PMID 17269594); topical ointment 25 µg/g once or twice daily for 8 weeks in psoriasis/PPP RCTs (PMID 10468799, 26282062). Off-label and unsupported for longevity.",
  "safety_fr": "Contre-indications absolues : hypercalcémie préexistante, intoxication/hypervitaminose D, hypersensibilité. Risques majeurs : hypercalcémie, hyperphosphatémie, calcification vasculaire ou métastatique, suppression excessive de la PTH (maladie osseuse adynamique), et absorption systémique possible si application topique étendue. Interactions : digitaliques (risque d'arythmie favorisé par l'hypercalcémie), chélateurs calciques du phosphate, modulateurs CYP3A4 (variation théorique d'exposition). Surveillance biologique requise en usage Rx : calcium corrigé, phosphore, PTH intacte (iPTH), DFGe/fonction rénale, phosphatases alcalines, albumine, 25(OH)D ; kaliémie/ECG si insuffisance rénale ou digitaliques ; lipides/HbA1c en bilan de base uniquement.",
  "safety_en": "Absolute contraindications: pre-existing hypercalcemia, vitamin D toxicity/hypervitaminosis D, and hypersensitivity. Key risks: hypercalcemia, hyperphosphatemia, vascular/metastatic calcification, PTH oversuppression (adynamic bone disease), and systemic absorption with extensive topical use. Interactions: digitalis glycosides (hypercalcemia-precipitated arrhythmia), calcium-based phosphate binders, and CYP3A4 inhibitors/inducers (theoretical exposure shifts). Rx lab monitoring: albumin-corrected calcium, phosphate, intact PTH (iPTH), eGFR/renal function, alkaline phosphatase, and 25(OH)D; potassium/ECG if CKD or cardiac glycosides; lipids and HbA1c as routine cardiometabolic baseline only, not drug-specific toxicity markers.",
  "human_evidence_fr": "Zéro ECR de longévité humaine. En dialyse/SHPT, l'ECR multicentrique VICTORY (PMID 33685864 ; n=326 randomisés, 321 ITT, 12 mois) compare le maxacalcitol IV à l'ételcalcétide : la propension sérique à la calcification (T50) passe de 116 à 131 min sous maxacalcitol vs 123 à 166 min sous ételcalcétide (différence 20 min, IC 95 % 7-34, p=0,004 en faveur du calcimimétique), sans différence sur la force de préhension ni la cognition. En phase 3 SHPT (PMID 25363733, n=255, 12 sem.), iPTH cible sans hypercalcémie : 30,5 % vs 27,7 % paricalcitol (p=0,353). À 1 an, >60 % baissent l'iPTH >30 % (PMID 11576942). En pustulose palmo-plantaire (PMID 26282062, n=188), score cutané réduit vs placebo (5,0 vs 6,9, p<0,0001) ; Cochrane 2020 (PMID 31958161) : RR blanchiment 7,83 (preuve faible), EI similaires (RR 0,87, preuve modérée).",
  "human_evidence_en": "Zero human longevity RCTs. In hemodialysis SHPT, the multicenter VICTORY RCT (PMID 33685864; n=326 randomized, 321 ITT, 12 months) compared IV maxacalcitol vs etelcalcetide: median serum calcification propensity (T50) rose from 116 to 131 min with maxacalcitol vs 123 to 166 min with etelcalcetide (between-group difference 20 min, 95% CI 7-34, p=0.004 favoring etelcalcetide), with no difference in handgrip strength or cognition. Phase 3 M11-517 (PMID 25363733, n=255, 12 wk) showed target iPTH without hypercalcemia in 30.5% vs 27.7% paricalcitol (p=0.353). Over 1 year, >60% reduced iPTH >30% (PMID 11576942). In PPP (PMID 26282062, n=188, 8 wk), total skin score improved vs placebo (5.0 vs 6.9, p<0.0001); Cochrane 2020 (PMID 31958161) rated clearance low-certainty (RR 7.83) with similar adverse events (RR 0.87).",
  "pk_liver_fr": "La substitution d'un oxygène en position 22 réduit fortement l'affinité pour la protéine de liaison à la vitamine D (DBP) comparé au calcitriol, ce qui accélère la clairance systémique et raccourcit nettement la demi-vie plasmatique tout en permettant un effet prolongé sur le VDR parathyroïdien. L'inactivation métabolique hépatique et tissulaire implique les cytochromes CYP3A4 et CYP24A1. Une modélisation PK-PD bicompartimentale (PMID 34488237 ; approbation Taïwan 2018) note une exposition ~40 % supérieure chez les sujets taïwanais vs japonais (différence de clairance), mais sans impact cliniquement pertinent prédit sur la calcémie ou la PTH via la boucle de rétrocontrôle PTH/Ca. Pas de données spécifiques complètes d'insuffisance hépatique sévère dans ces essais ; prudence clinique.",
  "pk_liver_en": "Oxygen substitution at carbon-22 markedly lowers affinity for vitamin D-binding protein (DBP) relative to calcitriol, driving rapid systemic clearance and a substantially shorter circulating half-life while preserving parathyroid VDR suppression. Oxidative metabolic clearance involves hepatic and tissue CYP3A4 and CYP24A1 pathways. A two-compartment population PK-PD model (PMID 34488237; Taiwan 2018 approval) identified an ethnic clearance covariate yielding ~40% higher exposure in Taiwanese vs Japanese subjects, yet simulations using a PTH/Ca feedback loop showed no clinically relevant difference in serum calcium or PTH. Dedicated severe hepatic impairment dosing data are limited in the audited trials, warranting caution.",
  "pmids": [
    "33685864",
    "25363733",
    "17269594",
    "11576942",
    "26282062",
    "31958161",
    "10468799",
    "34488237"
  ],
  "refs": [
    {
      "label": "VICTORY RCT — CJASN 2021 (PMID: 33685864)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33685864/"
    },
    {
      "label": "Phase 3 Paricalcitol vs Maxacalcitol — Ther Apher Dial 2015 (PMID: 25363733)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25363733/"
    },
    {
      "label": "Cochrane Review: Chronic PPP 2020 (PMID: 31958161)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31958161/"
    },
    {
      "label": "Maxacalcitol PK-PD Modeling — Drug Res 2022 (PMID: 34488237)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34488237/"
    },
    {
      "label": "Phase III PPP RCT — J Dermatol 2016 (PMID: 26282062)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26282062/"
    },
    {
      "label": "PubChem: Maxacalcitol (CID 6398761)",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/6398761"
    }
  ]
}
```