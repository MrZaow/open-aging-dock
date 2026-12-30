<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_calcitriol_1_25_dihydroxyvitamin_d3 | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Executive Verdict
**CAUTION (Severity 3/4)** — Combining over-the-counter **vitamin D3 (cholecalciferol)** with prescription **calcitriol (1,25-dihydroxyvitamin D3)** represents a clinically significant **same-pathway pharmacodynamic duplication**. Per current FDA/DailyMed prescribing information for Rocaltrol (Validus Pharmaceuticals), **pharmacologic doses of vitamin D and its derivatives should be withheld during calcitriol therapy** to prevent additive hypercalcemia, hypercalciuria, and hyperphosphatemia. Once hypercalcemia or vitamin D toxicity is present, calcitriol is **contraindicated**. Because nephrology and endocrinology practice allows carefully supervised correction of nutritional 25(OH)D deficiency alongside active VDR activators in select patients under strict lab monitoring, this pair is classified as **CAUTION (severity 3)** rather than a blanket contraindication to every medically managed low-dose regimen.

### Pharmacokinetic & Pharmacodynamic Mechanism
- **No classic CYP/P-gp/UGT conflict**: The main hazard is not CYP3A4, P-gp, or UGT inhibition/induction, but **additive vitamin D receptor (VDR) agonism** across intestinal, renal, and skeletal targets.
- **Bypassed feedback regulation**: Native cholecalciferol requires hepatic 25-hydroxylation to 25(OH)D (long-lived reserve) and regulated renal 1α-hydroxylation (CYP27B1) to form active 1,25(OH)2D. Exogenous calcitriol (elimination half-life ~**5–8 hours** in normal subjects per FDA labeling) bypasses renal CYP27B1 regulation entirely.
- **Additive mineral load & prolonged washout**: Excess supplemental vitamin D3 expands the 25(OH)D pool, enabling unregulated extrarenal activation (e.g., granulomatous disease or CKD tissues) and, at toxic levels (>150 ng/mL or 375 nmol/L, hallmark of exogenous overdosing; PMID 30294301), driving hypercalcemia. Long-lived vitamin D stores prolong recovery (FDA labeling notes ergocalciferol levels may take several months to return to baseline after switching to calcitriol).

### Human Clinical Evidence Synthesis
- **Direct evidence gap**: No large randomized trial directly compares OTC vitamin D3 + calcitriol versus calcitriol alone on hard outcomes (fractures, vascular calcification, renal decline, hospitalization).
- **Calcitriol hypercalcemia liability**: A 2024 hemodialysis network meta-analysis (21 RCTs, n = 4,653; PMID 39002024) confirmed calcitriol increases serum calcium versus placebo. A 2025 double-blind RCT in kidney transplant recipients (n = 67, calcitriol 0.5 µg/day vs placebo, 12 months; PMID 40089990) showed no bone quality/strength benefit alongside significantly higher hypercalcemia (p < 0.001).
- **Cholecalciferol in CKD/dialysis**: A 2016 meta-analysis in dialysis (9 studies, n = 368; PMID 27076675) found cholecalciferol elevated 25(OH)D, endogenous 1,25(OH)2D, and **phosphorus**, without raising mean calcium. KDIGO 2017 CKD-MBD guidelines (PMID 30675420) emphasize hypercalcemia risk with calcitriol/VDR analogs; a CKD review (PMID 28346348) notes native vitamin D replacement may accompany VDRAs when secondary hyperparathyroidism persists.
- **Indirect dual-therapy data**: A 2015 hemodialysis study (n = 90 total; dual-therapy subgroup n = 34; PMID 25262147) combined supervised cholecalciferol (5,000 IU/week) with **paricalcitol** (median 10 µg/week)—**not calcitriol**—for 15 weeks using non-calcium phosphate binders and monthly monitoring; no hypercalcemia occurred. This does not support unmonitored OTC vitamin D3 + calcitriol.

### Regulatory Benchmarks & Clinical Safety Framing
- **EFSA general-population limit**: In 2023 (PMID 37560437), EFSA set a Tolerable Upper Intake Level of **100 µg/day (4,000 IU/day)** for adults and adolescents 11–17 years (50 µg/day for ages 1–10), based on persistent hypercalciuria. This threshold applies to healthy populations **not** taking calcitriol.
- **Physician/pharmacist discussion only**: Patients prescribed calcitriol should review all OTC supplements, multivitamins, and calcium products with their clinician or pharmacist and never start, stop, or alter therapy independently. FDA labeling specifies serum calcium checks at least twice weekly during calcitriol titration, plus phosphate/PTH tracking as directed. Red-flag toxicity symptoms require prompt evaluation: confusion, apathy, recurrent vomiting, abdominal pain, polyuria, polydipsia, and dehydration (PMID 30294301).

```json
{
  "id": "vitamin_d3_plus_calcitriol_1_25_dihydroxyvitamin_d3",
  "pair_a": "Vitamin D3",
  "pair_b": "Calcitriol (1,25-dihydroxyvitamin D3)",
  "interaction_type": "CAUTION",
  "severity": 3,
  "name_fr": "Vitamine D3 + Calcitriol (1,25-dihydroxyvitamine D3)",
  "name_en": "Vitamin D3 + Calcitriol (1,25-dihydroxyvitamin D3)",
  "subtitle_fr": "Redondance pharmacodynamique sur le récepteur VDR : risque additif d'hypercalcémie, d'hypercalciurie et d'hyperphosphatémie.",
  "subtitle_en": "Pharmacodynamic VDR pathway duplication: additive risk of hypercalcemia, hypercalciuria, and hyperphosphatemia.",
  "verdict_fr": "PRUDENCE MAJEURE (sévérité 3/4). Il n'existe pas de contre-indication absolue universelle à toute dose nutritionnelle supervisée de vitamine D3, mais l'étiquetage officiel FDA du Rocaltrol recommande de suspendre les doses pharmacologiques de vitamine D et de ses dérivés pendant un traitement par calcitriol afin d'éviter des effets additifs et une hypercalcémie. Le calcitriol devient contre-indiqué dès qu'une hypercalcémie ou une toxicité à la vitamine D est présente. L'ajout en automédication de vitamine D3 (vente libre) au calcitriol sur ordonnance expose à une surcharge calcique potentiellement sévère et ne doit jamais se faire sans accord médical ni suivi biologique.",
  "verdict_en": "MAJOR CAUTION (severity 3/4). Although there is no universal absolute contraindication to every physician-supervised nutritional vitamin D3 regimen, official FDA labeling for Rocaltrol advises withholding pharmacologic doses of vitamin D and its derivatives during calcitriol therapy to prevent additive effects and hypercalcemia. Calcitriol itself is contraindicated if hypercalcemia or vitamin D toxicity is present. Adding over-the-counter vitamin D3 to prescription calcitriol without medical oversight creates a meaningful risk of excessive calcium and phosphate elevation and requires physician or pharmacist review with laboratory monitoring.",
  "mechanism_fr": "Interaction pharmacodynamique par redondance sur la même voie hormonale (et non conflit CYP3A4, P-gp ou UGT classique). La vitamine D3 (cholécalciférol) est convertie par le foie en 25(OH)D (réserve circulante durable), puis en 1,25(OH)2D (calcitriol) via la 1α-hydroxylase (CYP27B1). Le calcitriol exogène (demi-vie d'élimination de 5 à 8 h chez le sujet sain selon la notice FDA) contourne la régulation rénale de CYP27B1 et active directement le récepteur VDR, stimulant l'absorption intestinale du calcium et du phosphate ainsi que la résorption osseuse. L'ajout de D3 accroît le substrat 25(OH)D disponible pour une activation extrarénale ou une liaison directe au VDR à forte dose, majorant l'hypercalcémie, l'hypercalciurie, l'hyperphosphatémie et le risque de calcifications.",
  "mechanism_en": "This is a same-pathway pharmacodynamic interaction rather than a classic CYP3A4, P-gp, or UGT conflict. Vitamin D3 (cholecalciferol) is converted hepatically to long-lived 25(OH)D and hydroxylated by 1α-hydroxylase (CYP27B1) to active 1,25(OH)2D (calcitriol). Exogenous calcitriol (serum half-life ~5–8 h in healthy adults per FDA labeling) bypasses renal CYP27B1 regulation and directly activates vitamin D receptors (VDR), boosting intestinal calcium and phosphate absorption and bone resorption. Adding OTC vitamin D3 expands circulating 25(OH)D available for unregulated extrarenal activation or direct VDR binding at supraphysiological levels, compounding hypercalcemia, hypercalciuria, hyperphosphatemia, and soft-tissue or vascular calcification risk.",
  "clinical_evidence_fr": "Aucun grand ECR n'a comparé la vitamine D3 libre ajoutée au calcitriol face au calcitriol seul sur des critères cliniques durs. Les données reposent sur : la notice FDA Rocaltrol (suspension des doses pharmacologiques de vitamine D) ; une méta-analyse en réseau (21 ECR, n=4 653, dialyse ; PMID 39002024) montrant une hausse de la calcémie sous calcitriol vs placebo ; un ECR double aveugle (n=67 greffés rénaux, 0,5 µg/j, 12 mois ; PMID 40089990) avec plus d'hypercalcémies (p < 0,001) sans gain osseux ; KDIGO 2017 (PMID 30675420) et une revue MRC (PMID 28346348) ; une méta-analyse du cholécalciférol en dialyse (9 études, n=368 ; PMID 27076675) notant une hausse du phosphore. Une cohorte supervisée (PMID 25262147, n=34) a associé D3 et paricalcitol (non calcitriol) sans hypercalcémie.",
  "clinical_evidence_en": "No large RCT has directly compared OTC vitamin D3 added to calcitriol versus calcitriol alone on hard endpoints. Evidence draws on: FDA Rocaltrol labeling (withhold pharmacologic vitamin D doses); a hemodialysis network meta-analysis (21 RCTs, n=4,653; PMID 39002024) showing calcitriol raises serum calcium vs placebo; a double-blind kidney-transplant RCT (n=67, 0.5 mcg/day, 12 mo; PMID 40089990) with higher hypercalcemia (p < 0.001) and no bone benefit; KDIGO 2017 guidelines (PMID 30675420) and a CKD review (PMID 28346348); and a dialysis cholecalciferol meta-analysis (9 studies, n=368; PMID 27076675) showing elevated phosphorus. One supervised cohort (PMID 25262147, n=34) paired weekly D3 with paricalcitol—not calcitriol—without hypercalcemia.",
  "guidance_fr": "À discuter exclusivement avec le médecin prescripteur ou le pharmacien avant toute association. N'ajoutez pas de vitamine D3 en vente libre (y compris multivitamines ou calcium+D3) sous calcitriol sans avis médical, et ne modifiez jamais votre prescription seul. Seule l'équipe soignante détermine si une correction supervisée de la 25(OH)D est justifiée et planifie le suivi biologique (calcémie, phosphorémie, PTH, calciurie ; la notice FDA prévoit un contrôle de calcémie au moins deux fois par semaine lors de la titration du calcitriol). La limite supérieure EFSA de 100 µg/j (4 000 UI/j ; PMID 37560437) vise l'adulte sain et ne s'applique pas sous calcitriol. Consultez rapidement en cas de nausées, vomissements, confusion, soif intense ou polyurie (PMID 30294301).",
  "guidance_en": "Discuss strictly with your prescribing physician or pharmacist before combining these agents. Do not start over-the-counter vitamin D3 (including multivitamins or calcium-plus-D3 products) while taking calcitriol without medical review, and never alter or stop a prescription on your own. Only a clinician can judge whether supervised 25(OH)D repletion is appropriate and schedule monitoring (serum calcium, phosphate, PTH, and urinary calcium as needed; FDA labeling specifies serum calcium checks at least twice weekly during calcitriol titration). EFSA's 100 mcg/day (4,000 IU/day) tolerable upper intake level (PMID 37560437) applies to healthy adults, not patients on calcitriol. Seek prompt evaluation for nausea, vomiting, confusion, excessive thirst, or polyuria (PMID 30294301).",
  "pmids": [
    "30675420",
    "39002024",
    "40089990",
    "25262147",
    "28346348",
    "27076675",
    "30294301",
    "37560437"
  ],
  "refs": [
    {
      "label": "FDA/DailyMed - Rocaltrol (calcitriol) Prescribing Information (Validus)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=d1013494-bf62-4e68-9f0c-e6571137f20f"
    },
    {
      "label": "KDIGO 2017 CKD-MBD Clinical Practice Guideline Update (PMID 30675420)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30675420/"
    },
    {
      "label": "Liu et al. 2024 - Active Vitamin D Analogs NMA in SHPT (PMID 39002024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39002024/"
    },
    {
      "label": "Khairallah et al. 2025 - Calcitriol RCT Post-Kidney Transplant (PMID 40089990)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40089990/"
    },
    {
      "label": "Dusilova-Sulkova et al. 2015 - Dual Vitamin D in Hemodialysis (PMID 25262147)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25262147/"
    },
    {
      "label": "EFSA NDA Panel 2023 - Vitamin D Tolerable Upper Intake Level (PMID 37560437)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    }
  ]
}
```