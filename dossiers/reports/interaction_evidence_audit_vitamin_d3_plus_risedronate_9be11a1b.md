<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_risedronate | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 (Cholecalciferol) + Risedronate (OTC × Rx)

**Classification:** `SYNERGY` — **Severity:** `1 / 4` (mild/benign supportive clinical synergy; no direct adverse vitamin–drug interaction).

### 1. Pharmacokinetic Assessment
- **No CYP / metabolic interaction:** Per FDA Actonel (risedronate sodium) prescribing information (DailyMed SPL), risedronate has no evidence of systemic metabolism, neither induces nor inhibits hepatic cytochrome P450 (CYP) enzymes, and is excreted unchanged in urine (~50% of the absorbed dose within 24 h; 85% of an IV dose over 28 days).
- **Absorption nuance (food & divalent cations, not pure D3):** Mean absolute oral bioavailability of the 30 mg tablet is **0.63%** (90% CI: 0.54%–0.75%). Taking risedronate 0.5 h before breakfast lowers absorption by **55%** vs fasting (DailyMed; dosing PK study n=127, PMID `10583024`, found comparable extent 0.5–1 h pre-breakfast vs 2 h post-dinner, and 1.4–2.3× higher exposure 1–4 h pre-meal). **Divalent cations** (calcium, magnesium, iron, aluminum) strongly impair absorption via chelation. Pure cholecalciferol is non-ionic and lipophilic, so it does not chelate risedronate; separation matters when vitamin D3 is **co-formulated with calcium** or taken with meals.

### 2. Pharmacodynamic Relationship
- **Complementary bone physiology:** Risedronate inhibits osteoclast-mediated bone resorption, while cholecalciferol supports intestinal calcium absorption and mineralization—limiting compensatory **secondary hyperparathyroidism** and **hypocalcemia** when skeletal calcium efflux declines.
- **Label precautions:** Actonel is contraindicated in pre-existing **hypocalcemia** and not recommended in severe renal impairment (CrCl < 30 mL/min). Evaluating and treating vitamin D deficiency and hypocalcemia prior to initiation is standard FDA labeling guidance.

### 3. Human Clinical Evidence Synthesis
- **12-month multicenter RCT (n=841; PMID `31820121`):** Weekly risedronate 35 mg + cholecalciferol 5,600 IU (n=642) vs risedronate alone (n=199) increased lumbar spine, femoral neck, and total hip BMD in both arms with no overall between-group difference. Combination therapy raised 25(OH)D and **lowered PTH** (vs rising PTH on monotherapy), with subgroup gains favoring combination at lumbar spine in women and total hip in prior-fracture patients. Adverse events did not signal added harm.
- **16-week weekly DB-RCT (n=164; PMID `21521310`):** Weekly risedronate 35 mg + cholecalciferol 5,600 IU raised mean 25(OH)D (39.8 → 70.8 nmol/L) vs a decline on monotherapy (40.5 → 35.0 nmol/L) and blunted PTH elevation (4.8 vs 13.6 ng/L; P = 0.0005), with equivalent CTX/BSAP suppression and similar adverse events.
- **16-week monthly DB-RCT (n=150; PMID `23761968`):** Monthly risedronate 150 mg + cholecalciferol 30,000 IU increased 25(OH)D (17.8 → 26.8 ng/mL) and decreased PTH (46.0 → 36.7 pg/mL vs 38.0 → 40.6 pg/mL trend on monotherapy), matching bone-marker reductions and tolerability.
- **Short-term biomarker cohort (PMID `28243105`, retrospective, n=35):** Minodronate (n=18) or weekly risedronate 17.5 mg (n=17) significantly reduced 25(OH)D3 by **−14.7%** (21.8 → 18.4 ng/mL) and raised whole PTH by **+32.1%** (23.4 → 30.0 pg/mL) at 4 months (comparable 25(OH)D3 drop in both groups). Limited by small, retrospective design.
- **Pivotal fracture & background trials:** VERT-NA (3-year RCT, n=2,458; PMID `10527181`) reduced vertebral fractures by 41% (P = 0.003) and nonvertebral by 39% (P = 0.02) on calcium 1,000 mg/d plus cholecalciferol (up to 500 IU/d if low baseline 25(OH)D). In VERO (PMID `30659410`), risedronate with calcium/vitamin D maintained mean 25(OH)D (31.5 → 32.2 ng/mL at month 6), cutting insufficiency from 17.9% to 5.6%.
- **High-turnover hypocalcemia caveat (PMID `16769264`):** Polyostotic Paget's disease (ALP 1,971 IU/L) developed severe hypocalcemia (5.4 mg/dL) 10 days after risedronate 30 mg/d despite 1,000 mg calcium and 400 IU cholecalciferol (hungry-bone physiology).

### 4. Clinical Governance (Rx) & Limitations
Risedronate is a **prescription medication**. Adding vitamin D3 (standalone or with calcium), dosing, administration timing, and monitoring (calcium, 25(OH)D, PTH, renal function) require **prescribing physician or pharmacist** guidance—never self-directed adjustments. Fixed-dose RCTs studied mainly Korean cohorts over 16 weeks–12 months without fracture endpoints powered between arms.

```json
{
  "id": "vitamin_d3_plus_risedronate",
  "pair_a": "Vitamin D3",
  "pair_b": "Risedronate",
  "interaction_type": "SYNERGY",
  "severity": 1,
  "name_fr": "Vitamine D3 + Risédronate",
  "name_en": "Vitamin D3 + Risedronate",
  "subtitle_fr": "Synergie osseuse complémentaire (OTC × Rx) sans interaction CYP, avec vigilance horaire vis-à-vis des repas et du calcium",
  "subtitle_en": "Complementary bone-health synergy (OTC × Rx) without CYP interaction; separate dosing from food and calcium",
  "verdict_fr": "Association complémentaire et favorable (Synergie, sévérité 1/4). La vitamine D3 (cholécalciférol) soutient l'homéostasie phosphocalcique, limite l'élévation compensatoire de la PTH observée sous bisphosphonate seul et aide à prévenir l'hypocalcémie. Aucune interaction pharmacocinétique CYP n'est attendue avec la vitamine D3 pure. Le point pratique majeur concerne surtout les formes combinées au calcium et la prise à jeun du risédronate, à coordonner avec le médecin ou le pharmacien.",
  "verdict_en": "Complementary, favorable combination (Synergy, severity 1/4). Vitamin D3 (cholecalciferol) supports calcium-phosphate homeostasis, blunts compensatory PTH elevation seen with risedronate alone, and helps guard against bisphosphonate-related hypocalcemia. Pure vitamin D3 poses no CYP pharmacokinetic interaction with risedronate. The main practical nuance is separating fasting risedronate from meals and any co-formulated calcium, to be reviewed with the prescribing physician or pharmacist.",
  "mechanism_fr": "Sur le plan pharmacocinétique, le risédronate ne subit aucun métabolisme systémique, n'induit ni n'inhibe les enzymes du cytochrome P450 (CYP) et est éliminé inchangé par voie urinaire. La vitamine D3 pure, sécostéroïde liposoluble non ionique, ne chélate pas le risédronate, contrairement aux cations divalents (calcium, magnésium, fer, aluminium) et aux aliments qui réduisent fortement sa biodisponibilité orale (moyenne absolue de 0,63 %, diminuée de 55 % si pris 30 min avant le petit-déjeuner). Sur le plan pharmacodynamique, leurs mécanismes convergent : le risédronate freine la résorption ostéoclastique tandis que le cholécalciférol entretient l'absorption intestinale du calcium et freine l'hyperparathyroïdie secondaire induite par la baisse du calcium libéré par l'os.",
  "mechanism_en": "Pharmacokinetically, risedronate shows no systemic metabolism, neither induces nor inhibits cytochrome P450 (CYP) enzymes, and is excreted unchanged in urine. Pure vitamin D3 is a non-ionic, fat-soluble secosteroid and does not chelate risedronate—unlike divalent cations (calcium, magnesium, iron, aluminum) or food, which sharply cut risedronate's oral bioavailability (mean absolute 0.63%; reduced by 55% when dosed 0.5 h before breakfast vs fasting). Pharmacodynamically, their actions complement each other: risedronate inhibits osteoclast-mediated bone resorption, whereas cholecalciferol sustains intestinal calcium absorption and attenuates secondary hyperparathyroidism triggered by reduced bone-derived calcium efflux.",
  "clinical_evidence_fr": "Trois essais randomisés multicentriques ont comparé risédronate + cholécalciférol au risédronate seul. À 12 mois (n=841, PMID 31820121), le risédronate 35 mg + 5 600 UI hebdomadaire a augmenté la 25(OH)D et abaissé la PTH (en hausse sous risédronate seul), avec des gains globaux de DMO comparables et un avantage en sous-groupe au rachis chez les femmes et à la hanche après fracture. À 16 semaines (n=164 hebdo, PMID 21521310 ; n=150 mensuel, PMID 23761968), la co-formulation a élevé la 25(OH)D et freiné la hausse de PTH, sans modifier CTX/BSAP ni la tolérance. Une étude rétrospective (n=35, PMID 28243105) note −14,7 % de 25(OH)D3 et +32,1 % de PTH à 4 mois sous bisphosphonate. VERT-NA (n=2 458, PMID 10527181) et VERO (PMID 30659410) associaient vitamine D et risédronate. Un cas d'hypocalcémie (5,4 mg/dL, PMID 16769264) est décrit dans le Paget malgré Ca/D3.",
  "clinical_evidence_en": "Three multicenter RCTs compared fixed-dose risedronate + cholecalciferol vs risedronate alone. At 12 months (n=841, PMID 31820121), weekly risedronate 35 mg + 5,600 IU raised 25(OH)D and lowered PTH (which rose on monotherapy), with similar overall BMD gains and subgroup benefits at lumbar spine in women and total hip post-fracture. Over 16 weeks (weekly n=164, PMID 21521310; monthly n=150, PMID 23761968), co-formulations raised 25(OH)D and blunted PTH rises with comparable CTX/BSAP suppression and tolerability. A retrospective cohort (n=35, PMID 28243105) showed −14.7% 25(OH)D3 and +32.1% whole PTH at 4 months on bisphosphonates. VERT-NA (n=2,458, PMID 10527181) and VERO (PMID 30659410) used concomitant vitamin D. One Paget's case (PMID 16769264) reported severe hypocalcemia (5.4 mg/dL) despite Ca and D3.",
  "guidance_fr": "Le risédronate est un médicament de prescription (Rx) : tout ajout de vitamine D3 (seule ou avec calcium), ajustement ou horaire de prise doit être discuté avec le médecin prescripteur ou le pharmacien. Selon l'étiquetage FDA (DailyMed ACTONEL), toute hypocalcémie ou carence en vitamine D doit être évaluée et corrigée avant l'initiation, et le risédronate n'est pas recommandé si ClCr < 30 mL/min. Pour préserver l'absorption, le professionnel vérifie la prise à jeun avec de l'eau plate (position droite ≥ 30 min avant tout aliment ou autre produit) et le décalage du calcium, magnésium, fer ou antiacides à un autre moment de la journée. Le suivi biologique (calcémie, 25(OH)D, PTH, fonction rénale) relève du médecin, surtout en cas de fort remodelage osseux.",
  "guidance_en": "Risedronate is a prescription (Rx) medication: any decision to add vitamin D3 (alone or paired with calcium), adjust dosing, or schedule administration must be discussed with the prescribing physician or pharmacist. Per FDA labeling (DailyMed ACTONEL), pre-existing hypocalcemia and bone-mineral disturbances such as vitamin D deficiency should be evaluated and treated before initiating therapy, and risedronate is not recommended in severe renal impairment (CrCl < 30 mL/min). To protect oral absorption, clinicians typically review fasting administration with plain water while staying upright ≥ 30 minutes before food, drinks, or other products, keeping calcium, magnesium, iron, or antacids separated to a different time of day. Laboratory monitoring (serum calcium, 25(OH)D, PTH, renal function) belongs under medical supervision, especially in high-turnover bone disorders.",
  "pmids": [
    "31820121",
    "21521310",
    "23761968",
    "28243105",
    "30659410",
    "10527181",
    "10583024",
    "16769264"
  ],
  "refs": [
    {
      "label": "FDA DailyMed - ACTONEL (risedronate sodium) Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=24ed00e0-25e2-49a8-97fc-66c1b417dc0b"
    },
    {
      "label": "Arch Osteoporos 2019 - Weekly Risedronate + Cholecalciferol RCT (n=841)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31820121/"
    },
    {
      "label": "Clin Endocrinol 2011 - Weekly Risedronate + Cholecalciferol DB-RCT (n=164)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21521310/"
    },
    {
      "label": "Clin Interv Aging 2013 - Monthly Risedronate + Cholecalciferol DB-RCT (n=150)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23761968/"
    },
    {
      "label": "JAMA 1999 - VERT-NA Pivotal Risedronate Trial (n=2458)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10527181/"
    },
    {
      "label": "Br J Clin Pharmacol 1999 - Risedronate Food & Dosing PK (n=127)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10583024/"
    }
  ]
}
```