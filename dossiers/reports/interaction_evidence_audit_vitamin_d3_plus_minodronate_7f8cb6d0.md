<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_minodronate | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Minodronate

**Verdict:** `SYNERGY` | **Severity:** `2 / 4` (Moderate clinical relevance; complementary OTC×Rx pairing requiring fasting separation and medical oversight)

### 1. Pharmacodynamic Interplay
Minodronate (minodronic acid; marketed primarily in Japan as Recalbon/Bonoteo) is a potent third-generation oral nitrogen-containing bisphosphonate that inhibits osteoclast-mediated bone resorption. Short-term human data show potent antiresorptive therapy can increase demand for vitamin D and calcium: in a Japanese retrospective study (n=35; 18 on daily minodronate 1 mg/day, 17 on weekly risedronate 17.5 mg/week), 4 months of therapy lowered serum 25(OH)D3 by **14.7%** (21.8 to 18.4 ng/mL) and raised whole PTH by **32.1%** (23.4 to 30.0 pg/mL), with a significantly larger PTH increase and stronger bone turnover suppression (uNTX, TRACP-5b, BAP) under minodronate (PMID `28243105`).

Adequate vitamin D3 (cholecalciferol) status is therefore mechanistically complementary:
- **Hypocalcemia protection:** Severe vitamin D deficiency (<25 nmol/L) requires correction before potent antiresorptives to avoid hypocalcemia (PMID `32272593`). This safeguard is critical in renal impairment: in a Japan MID-NET new-user cohort (n=14,551 prescribed bisphosphonates including minodronic acid hydrate), the adjusted hazard ratio for corrected serum calcium <8.00 mg/dL reached **22.74** (95% CI 8.37–61.78) at eGFR <30 mL/min/1.73 m² versus eGFR ≥90 (PMID `38622507`).
- **OTC vitamin D3 vs Rx active analogs:** Published minodronate combination studies showing superior BMD gains primarily tested *prescription active vitamin D analogs* rather than OTC cholecalciferol—monthly minodronate plus eldecalcitol (n=193; lumbar spine BMD +6.55% vs +2.93%, p=0.0002; total hip +3.42% vs +0.66%, p=0.003; intact PTH −12.3% vs +14.0%, p=0.01; PMID `26303222`) and minodronate plus alfacalcidol in glucocorticoid-induced osteoporosis (n=152; PMID `31970477`). These active-analog data do not extrapolate one-to-one to OTC cholecalciferol, and stacking OTC D3 onto active Rx analogs without clinician oversight risks excess calcium load.

### 2. Pharmacokinetic & Absorption Profile
- **Metabolism:** No direct hepatic CYP/UGT interaction is established between cholecalciferol and minodronate.
- **Food & mineral interference:** Oral bisphosphonates have very low bioavailability. In healthy volunteers, a high-fat breakfast served 30 minutes after oral minodronic acid 4 mg reduced Cmax by **55%** and AUC0-∞ by **72%** versus fasting; systemic exposure was also **1.8-fold** higher in elderly versus young subjects (PMID `25748293`). A literature review confirms that food, beverages (coffee, juice, mineral water), and multivalent cations (calcium, magnesium, aluminum, iron) markedly impair oral bisphosphonate bioavailability, including minodronate (PMID `33805435`).
- **Formulation caveat:** Pure cholecalciferol does not chelate bisphosphonates, but oil-based softgels, meals, or combined calcium/mineral tablets taken alongside fasting minodronate reduce absorption.

### 3. Clinical Evidence Synthesis
- **Pivotal fracture RCT:** The 24-month phase III trial (n=704 Japanese postmenopausal women) co-administered 600 mg calcium plus 200 IU/day vitamin D3 to both arms and showed a **59%** vertebral fracture reduction (95% CI 36.6–73.3%; 74% from months 6–24) (PMID `19101754`).
- **Evidence gap:** Direct RCTs isolating OTC cholecalciferol add-on versus minodronate monotherapy remain scarce.

### 4. Safety & Physician/Pharmacist Discussion Points
All prescription and supplementation decisions belong to the prescribing physician or pharmacist:
- Review baseline and follow-up **25(OH)D, serum calcium, and eGFR**, especially in CKD or older adults.
- Keep **strict fasting separation** between minodronate (plain water) and meals, beverages, oil-based D3 products, or calcium/mineral supplements.
- Confirm whether an **active Rx vitamin D analog** (eldecalcitol, alfacalcidol) is already prescribed to avoid unmonitored stacking and hypercalcemia.
- Avoid excessive OTC doses (**>4,000 IU/day** linked to more falls/fractures; deficiency-reversal intakes in reviews are typically 400–800 IU/day, individualized medically; PMID `32272593`).

```json
{
  "id": "vitamin_d3_plus_minodronate",
  "pair_a": "Vitamin D3",
  "pair_b": "Minodronate",
  "interaction_type": "SYNERGY",
  "severity": 2,
  "name_fr": "Vitamine D3 + Minodronate",
  "name_en": "Vitamin D3 + Minodronate",
  "subtitle_fr": "Synergie osseuse complémentaire (prévention hypocalcémie et PTH) ; séparation à jeun indispensable si calcium/lipides associés",
  "subtitle_en": "Complementary bone synergy (hypocalcemia and PTH support); strict fasting separation required if paired with calcium or fats",
  "verdict_fr": "Association complémentaire cliniquement pertinente (synergie, importance modérée). Le minodronate, bisphosphonate oral puissant sur prescription, freine la résorption osseuse et peut abaisser la 25(OH)D3 sérique tout en élevant la PTH. Corriger ou maintenir un statut adéquat en vitamine D3 aide à prévenir l'hypocalcémie et soutient la minéralisation osseuse. Aucune interaction enzymatique directe n'est connue, mais la prise concomitante d'aliments, de lipides ou de cations multivalents (calcium, magnésium) réduit nettement la biodisponibilité du minodronate. Toute supplémentation, dose ou surveillance biologique doit être validée avec le médecin prescripteur ou le pharmacien, notamment en cas d'insuffisance rénale ou de co-prescription d'un analogue actif de la vitamine D.",
  "verdict_en": "Clinically meaningful complementary pairing (synergy, moderate relevance). Minodronate, a potent prescription oral bisphosphonate, strongly suppresses bone resorption and can lower serum 25(OH)D3 while elevating parathyroid hormone (PTH). Maintaining or correcting vitamin D3 status helps prevent hypocalcemia and supports skeletal mineralization. No direct enzymatic drug interaction is expected, yet food, dietary fats, or multivalent cations (calcium, magnesium) markedly reduce oral minodronate absorption if taken together. Any supplementation, dosing schedule, or laboratory monitoring must be reviewed with the prescribing physician or pharmacist, especially in chronic kidney disease or when an active prescription vitamin D analog is already prescribed.",
  "mechanism_fr": "Pharmacodynamie : en inhibant fortement la résorption ostéoclastique, le minodronate limite la libération de calcium osseux vers la circulation. Une carence en vitamine D3 réduit l'absorption intestinale du calcium, favorisant hypocalcémie et hyperparathyroïdie secondaire. Un statut adéquat en vitamine D3 soutient l'homéostasie phosphocalcique et atténue la hausse compensatrice de la PTH. Pharmacocinétique : le minodronate n'implique pas de métabolisme hépatique CYP documenté mais présente une biodisponibilité orale très faible, fortement diminuée par le bol alimentaire et les cations multivalents (calcium, magnésium, aluminium, fer). La vitamine D3 seule n'est pas un chélateur, mais ses formes huileuses, prises au repas ou combinées au calcium altèrent l'absorption du minodronate si elles sont ingérées simultanément.",
  "mechanism_en": "Pharmacodynamics: by potently inhibiting osteoclast-mediated bone resorption, minodronate restricts calcium efflux from bone into the bloodstream. Vitamin D3 deficiency impairs intestinal calcium absorption, predisposing patients to hypocalcemia and secondary hyperparathyroidism. Adequate vitamin D3 helps maintain calcium homeostasis and blunts compensatory PTH elevation. Pharmacokinetics: minodronate has no established hepatic CYP metabolism interaction with cholecalciferol, yet its oral bioavailability is inherently very low and sharply lowered by food and multivalent cations (calcium, magnesium, aluminum, iron). Native vitamin D3 itself does not chelate bisphosphonates, but oil-based softgels, meals, or combined calcium/mineral tablets taken alongside minodronate reduce its absorption.",
  "clinical_evidence_fr": "Les essais dédiés isolant le cholécalciférol seul avec le minodronate restent limités, mais les preuves convergent. Dans une étude rétrospective japonaise (n=35 ; 18 sous minodronate 1 mg/j, 17 sous risédronate), 4 mois de traitement ont réduit la 25(OH)D3 de 14,7 % (21,8 à 18,4 ng/mL) et élevé la PTH entière de 32,1 %, davantage sous minodronate (PMID 28243105). L'essai de phase III pivot (n=704 ; 24 mois) associait 600 mg de calcium et 200 UI/j de vitamine D3 dans chaque bras, montrant -59 % de fractures vertébrales (PMID 19101754). Avec des analogues actifs sur prescription (eldécalcitol, n=193 ; alfacalcidol, n=152), les gains de DMO lombaire et fémorale étaient supérieurs à la monothérapie (PMID 26303222, 31970477). Un risque accru d'hypocalcémie existe si DFGe < 30 mL/min (aHR 22,74 ; n=14 551, PMID 38622507) ou carence sévère < 25 nmol/L (PMID 32272593).",
  "clinical_evidence_en": "Trials isolating native cholecalciferol alone with minodronate are limited, yet human evidence aligns consistently. In a Japanese retrospective cohort (n=35; 18 on minodronate 1 mg/day, 17 on risedronate), 4 months of therapy reduced serum 25(OH)D3 by 14.7% (21.8 to 18.4 ng/mL) and raised whole PTH by 32.1%, with a larger PTH rise under minodronate (PMID 28243105). The pivotal 24-month phase III trial (n=704) co-administered 600 mg calcium plus 200 IU/day vitamin D3 in both arms, achieving a 59% vertebral fracture reduction (PMID 19101754). Prescription active vitamin D analogs (eldecalcitol, n=193; alfacalcidol, n=152) added greater lumbar spine and hip BMD gains versus monotherapy (PMID 26303222, 31970477). Hypocalcemia risk rises sharply with eGFR <30 mL/min (aHR 22.74; n=14,551, PMID 38622507) or severe deficiency <25 nmol/L (PMID 32272593).",
  "guidance_fr": "Discussion préalable indispensable avec le médecin prescripteur ou le pharmacien pour tout traitement par minodronate. Points à aborder : 1) vérifier calcémie, fonction rénale (DFGe) et 25(OH)D avant et pendant le suivi, surtout en cas d'insuffisance rénale ou de carence profonde ; 2) ne pas ingérer de compléments de vitamine D3 huileux, de calcium/minéraux ni d'aliments en même temps que le minodronate à jeun (un repas riche en graisses a réduit son AUC de 72 %, PMID 25748293 ; séparation stricte requise, PMID 33805435) ; 3) confirmer l'absence d'analogue actif de la vitamine D sur ordonnance (eldécalcitol, alfacalcidol) afin d'éviter un cumul non surveillé favorisant l'hypercalcémie ; 4) éviter les fortes doses libres (> 4 000 UI/j associées à davantage de chutes/fractures, PMID 32272593). Consulter sans délai en cas de paresthésies, crampes ou tétanie.",
  "guidance_en": "Review any vitamin D3 supplementation with the prescribing physician or pharmacist before combining with minodronate. Key discussion points: 1) check baseline and follow-up serum calcium, kidney function (eGFR), and 25(OH)D, especially in renal impairment or severe deficiency; 2) do not swallow oil-based vitamin D3 capsules, calcium/mineral supplements, or food simultaneously with fasting minodronate (a high-fat meal lowered minodronic acid AUC by 72%, PMID 25748293; strict spacing is required, PMID 33805435); 3) confirm no active prescription vitamin D analog (eldecalcitol, alfacalcidol) is already prescribed, to avoid unmonitored stacking and hypercalcemia; 4) avoid high unmonitored OTC doses (>4,000 IU/day linked to more falls and fractures, PMID 32272593). Seek prompt medical care for numbness, muscle cramps, or tetany.",
  "pmids": [
    "28243105",
    "19101754",
    "26303222",
    "31970477",
    "38622507",
    "25748293",
    "33805435",
    "32272593"
  ],
  "refs": [
    {
      "label": "Short-term BP (minodronate/risedronate) lowers 25(OH)D3 & raises PTH — Ther Clin Risk Manag 2017",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28243105/"
    },
    {
      "label": "Phase III RCT: minodronate + calcium/vitamin D3 on vertebral fractures — Osteoporos Int 2009",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19101754/"
    },
    {
      "label": "Monthly minodronate +/- eldecalcitol (active D analog) in osteoporosis — J Bone Miner Metab 2016",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26303222/"
    },
    {
      "label": "MID-NET Japan cohort: BP hypocalcemia risk by eGFR (incl. minodronate) — BMC Nephrol 2024",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38622507/"
    },
    {
      "label": "Minodronic acid PK: high-fat meal reduces Cmax -55% & AUC -72% — Clin Ther 2015",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25748293/"
    },
    {
      "label": "Calcium/vitamin D supplementation review before anti-resorptives — Nutrients 2020",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32272593/"
    }
  ]
}
```