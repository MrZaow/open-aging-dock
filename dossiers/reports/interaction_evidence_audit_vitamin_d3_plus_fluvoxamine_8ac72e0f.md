<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_fluvoxamine | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 (Cholecalciferol) + Fluvoxamine

### Overall Verdict: `NEUTRAL` (Severity 1/4)
No direct clinical pharmacokinetic (PK) or pharmacodynamic (PD) interaction has been demonstrated between vitamin D3 (cholecalciferol) and the selective serotonin reuptake inhibitor (SSRI) fluvoxamine. Although minor enzymatic overlap exists at CYP3A4 and broader SSRI-class studies suggest nutritional relevance for mood and bone health, human evidence specific to this exact pair is absent; therefore, **NEUTRAL (severity 1)** accurately reflects compatibility without overstating an unproven fluvoxamine-specific synergy.

### 1. Direct Literature Search
Live PubMed searches combining `(vitamin D OR cholecalciferol)` with `fluvoxamine` returned no dedicated PK interaction trials, case reports of toxicity, or adjunctive psychiatric randomized controlled trials (RCTs). Direct matches were limited to general COVID-19 outpatient review articles discussing both agents separately (e.g., among repurposed or supportive therapies), providing no clinical interaction signal.

### 2. Pharmacokinetic Evaluation
- **Fluvoxamine profile**: Fluvoxamine exhibits ~50% oral bioavailability due to hepatic first-pass metabolism, 77% plasma protein binding, nonlinear steady-state pharmacokinetics (reached in 5–10 days), and a single-dose terminal half-life of 12–15 hours prolonged by 30–50% at steady state; CYP2D6 plays a clinically insignificant role in its own metabolism (van Harten, 1995; PMID `8846617`). As a perpetrator, fluvoxamine is a **potent CYP1A2 inhibitor**, a **moderate CYP2C19 and CYP3A4 inhibitor**, and a **weak CYP2D6 inhibitor** (Figgitt, 2000; PMID `11085201`).
- **Vitamin D3–CYP3A4 interplay**: Vitamin D regulates CYP3A4 expression, and CYP3A4 participates in the metabolism/inactivation of vitamin D metabolites (Wang, 2013; PMID `22985909`). A recurrent gain-of-function `CYP3A4` missense mutation (c.902T>C, p.I301T) oxidized 1,25-dihydroxyvitamin D with 10-fold higher activity than wild-type CYP3A4 and 2-fold higher activity than the principal inactivator CYP24A1, causing vitamin D-dependent rickets type 3 (Roizen, 2018; PMID `29461981`). Crucially, clinically relevant depletion is linked to CYP3A4 *induction* or gain-of-function. Moderate CYP3A4 *inhibition* by fluvoxamine affects only a secondary catabolic pathway and has not been linked to clinical hypervitaminosis D or altered fluvoxamine clearance.

### 3. Pharmacodynamic & SSRI-Class Context
- **No additive adverse PD mechanism**: Cholecalciferol does not carry documented bleeding, hyponatremia, QT-prolongation, or serotonin-syndrome synergy with SSRIs.
- **Mood / adjunctive evidence (class-level, indirect)**: In a small 8-week double-blind RCT (n = 42, 40 completers) in major depressive disorder, 1,500 IU/day vitamin D3 plus 20 mg/day fluoxetine produced greater HDRS and BDI improvements from week 4 than fluoxetine alone (Khoraminya, 2013; PMID `23093054`). Across 41 RCTs (n = 53,235), vitamin D modestly lowered depressive symptoms versus placebo (Hedges' g = -0.317, 95% CI -0.405 to -0.230, p < 0.001, I² = 88.16%), **with GRADE certainty rated very low** (Mikola, 2023; PMID `35816192`). No direct RCT establishes benefit for fluvoxamine augmentation.
- **Bone health context (observational)**: An updated meta-analysis of 37 observational studies (14 case-control, 23 cohort) linked SSRI use to increased fracture risk (RR = 1.62, 95% CI 1.52–1.73, I² = 90.8%; Kumar, 2020; PMID `32556910`). Ensuring adequate vitamin D status is therefore nutritionally sensible during long-term SSRI exposure, though observational confounding precludes claiming a proven drug-pair synergy.

### 4. Clinical Discussion Framing (Rx Agent)
Fluvoxamine is a prescription medication with potent CYP1A2 and moderate CYP2C19/CYP3A4 inhibition liabilities. Patients considering concurrent vitamin D3 should **discuss supplementation with their prescribing physician or pharmacist** to review all concomitant Rx/OTC agents, evaluate baseline serum 25(OH)D status, avoid unsupervised high-dose cholecalciferol, and assess whether bone-health monitoring is appropriate during prolonged SSRI treatment. Do not initiate, stop, or alter fluvoxamine without medical oversight.

### Key Verified PMIDs
`11085201`, `8846617`, `22985909`, `29461981`, `23093054`, `35816192`, `32556910` (all verified live via NCBI PubMed `esummary.fcgi`).

```json
{
  "id": "vitamin_d3_plus_fluvoxamine",
  "pair_a": "Vitamin D3",
  "pair_b": "Fluvoxamine",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Fluvoxamine",
  "name_en": "Vitamin D3 + Fluvoxamine",
  "subtitle_fr": "Aucune interaction clinique directe démontrée ; chevauchement CYP3A4 mineur et piste osseuse/thymique à confirmer",
  "subtitle_en": "No direct clinical interaction established; minor CYP3A4 overlap and unproven SSRI-class adjunctive rationale",
  "verdict_fr": "Neutre (sévérité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique cliniquement significative n'a été documentée chez l'humain entre le cholécalciférol (vitamine D3) et la fluvoxamine. Bien que la fluvoxamine inhibe modérément le CYP3A4, qui participe de façon secondaire au catabolisme de la vitamine D, aucun signal de toxicité ni de perte d'efficacité n'est rapporté. Les données adjuvantes sur l'humeur ou la santé osseuse proviennent de la classe des ISRS et restent non démontrées pour la fluvoxamine seule, d'où une classification neutre plutôt que synergique.",
  "verdict_en": "Neutral (severity 1/4): no clinically significant pharmacokinetic or pharmacodynamic interaction has been established in humans between cholecalciferol (vitamin D3) and fluvoxamine. Although fluvoxamine moderately inhibits CYP3A4—a secondary pathway in vitamin D catabolism—no clinical hypervitaminosis D, altered fluvoxamine exposure, or efficacy loss is documented. Mood and bone-health signals stem from broader SSRI-class data rather than fluvoxamine-specific trials, justifying a neutral rather than synergy classification.",
  "mechanism_fr": "La fluvoxamine est un inhibiteur puissant du CYP1A2, modéré du CYP2C19 et du CYP3A4, et faible du CYP2D6 (Figgitt, 2000). Elle subit un métabolisme oxydatif hépatique à pharmacocinétique non linéaire, avec un rôle clinique négligeable du CYP2D6 (van Harten, 1995). La vitamine D3 active régule l'expression du CYP3A4 et est partiellement métabolisée par cette enzyme, en complément du CYP24A1 qui assure l'inactivation principale (Wang, 2013 ; Roizen, 2018). Si l'induction du CYP3A4 peut favoriser un déficit en vitamine D, une inhibition modérée par la fluvoxamine n'affecte théoriquement qu'une voie secondaire de clairance. Aucun risque additif de saignement, d'hyponatrémie ou de syndrome sérotoninergique n'est documenté avec le cholécalciférol.",
  "mechanism_en": "Fluvoxamine is a potent CYP1A2 inhibitor, moderate CYP2C19 and CYP3A4 inhibitor, and weak CYP2D6 inhibitor (Figgitt, 2000). It undergoes hepatic oxidative metabolism with nonlinear steady-state pharmacokinetics, and CYP2D6 plays a clinically insignificant role in its clearance (van Harten, 1995). Vitamin D exhibits bidirectional interplay with CYP3A4: vitamin D regulates CYP3A4 expression, and CYP3A4 contributes to vitamin D metabolite inactivation alongside the primary catabolic enzyme CYP24A1 (Wang, 2013; Roizen, 2018). Whereas CYP3A4 induction can deplete vitamin D metabolites, moderate inhibition by fluvoxamine affects only a minor secondary pathway. No additive bleeding, hyponatremia, or serotonin syndrome mechanism is established.",
  "clinical_evidence_fr": "La recherche PubMed directe n'identifie aucun essai clinique d'interaction ni essai psychiatrique évaluant spécifiquement l'association vitamine D3 + fluvoxamine (seules des revues COVID-19 citent les deux agents séparément). À l'échelle de la classe des ISRS, un essai randomisé en double aveugle (n = 42, 40 analysés, 8 semaines) a observé une amélioration supérieure des scores HDRS et BDI avec 1 500 UI/j de vitamine D3 ajoutés à 20 mg/j de fluoxétine (Khoraminya, 2013). Une méta-analyse de 41 ECR (n = 53 235) retrouve un effet modeste de la vitamine D sur les symptômes dépressifs (Hedges' g = -0,317 ; IC 95 % [-0,405 ; -0,230] ; I² = 88,16 %), mais avec une certitude GRADE très faible (Mikola, 2023). Enfin, 37 études observationnelles associent les ISRS à un risque accru de fracture (RR = 1,62 ; IC 95 % [1,52 ; 1,73] ; Kumar, 2020), rendant le statut vitaminique D pertinent en suivi clinique.",
  "clinical_evidence_en": "Direct PubMed searches identify no dedicated pharmacokinetic interaction study or psychiatric RCT evaluating vitamin D3 specifically with fluvoxamine (only COVID-19 reviews mention both drugs independently). In the broader SSRI class, one small 8-week double-blind RCT (n = 42; 40 completers) reported larger HDRS and BDI score reductions with 1,500 IU/day vitamin D3 added to 20 mg/day fluoxetine versus fluoxetine alone (Khoraminya, 2013). A meta-analysis of 41 RCTs (n = 53,235) found reduced depressive symptoms with vitamin D versus placebo (Hedges' g = -0.317, 95% CI -0.405 to -0.230, I² = 88.16%), though GRADE certainty was very low (Mikola, 2023). Separately, 37 observational studies link SSRI exposure to higher fracture risk (RR = 1.62, 95% CI 1.52–1.73; Kumar, 2020), supporting attention to baseline vitamin D status.",
  "guidance_fr": "La fluvoxamine étant un médicament de prescription, toute supplémentation concomitante en vitamine D3 doit être discutée avec le médecin prescripteur ou le pharmacien afin d'évaluer l'ensemble des traitements associés, notamment ceux métabolisés par CYP1A2, CYP2C19 ou CYP3A4. Une évaluation biologique du statut en 25(OH)D avant de supplémenter et un évitement des fortes doses non supervisées (au regard du risque d'hypercalcémie lié au cholécalciférol lui-même) constituent une approche prudente. Chez les patients sous ISRS au long cours présentant des facteurs de risque osseux, le médecin peut apprécier la pertinence d'un suivi de la santé osseuse et des apports en calcium et vitamine D. Ne jamais modifier la posologie de la fluvoxamine sans avis médical.",
  "guidance_en": "Because fluvoxamine is a prescription medication, any concurrent vitamin D3 supplementation should be discussed with the prescribing physician or pharmacist as part of a full medication review—particularly checking co-medications cleared by CYP1A2, CYP2C19, or CYP3A4. Checking baseline serum 25(OH)D status and avoiding unsupervised high-dose cholecalciferol (to prevent intrinsic vitamin D excess or hypercalcemia) is a prudent approach to raise with a clinician. For patients on long-term SSRI therapy with bone-fragility risk factors, a physician can determine whether bone health monitoring and vitamin D/calcium optimization are warranted. Never adjust fluvoxamine without medical supervision.",
  "pmids": [
    "11085201",
    "8846617",
    "22985909",
    "29461981",
    "23093054",
    "35816192",
    "32556910"
  ],
  "refs": [
    {
      "label": "Figgitt DP (Drugs, 2000) — Fluvoxamine CYP inhibition review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11085201/"
    },
    {
      "label": "Wang Z (J Steroid Biochem Mol Biol, 2013) — Vitamin D & CYP3A4 interplay",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22985909/"
    },
    {
      "label": "Roizen JD (J Clin Invest, 2018) — CYP3A4 inactivation of vitamin D metabolites",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29461981/"
    },
    {
      "label": "Khoraminya N (Aust N Z J Psychiatry, 2013) — Vitamin D3 + fluoxetine RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23093054/"
    },
    {
      "label": "Mikola T (Crit Rev Food Sci Nutr, 2023) — Vitamin D & depression meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35816192/"
    },
    {
      "label": "Kumar M (Eur J Clin Pharmacol, 2020) — SSRIs & fracture risk meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32556910/"
    }
  ]
}
```