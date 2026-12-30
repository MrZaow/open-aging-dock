<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_chlorthalidone | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Verdict & Classification
- **Classification:** `CAUTION` | **Severity:** `2 / 4` (moderate, context-dependent risk)
- **Scope:** OTC vitamin D3 (cholecalciferol) + Rx chlorthalidone (thiazide-like diuretic)
- **Clinical framing:** Not an absolute contraindication at typical physiological vitamin D3 intakes, nor a general wellness synergy. Additive risk of elevated serum calcium warrants physician or pharmacist review, especially with high-dose vitamin D, active analogs (calcitriol), calcium supplements, renal impairment, older age, or underlying parathyroid disease.

### Pharmacological Mechanism
- **Pharmacodynamic (dominant):** Cholecalciferol undergoes hepatic 25-hydroxylation and renal 1α-hydroxylation to active 1,25(OH)₂D, increasing intestinal calcium absorption. Chlorthalidone inhibits the apical Na⁺/Cl⁻ cotransporter (NCC) in the distal convoluted tubule, reducing urinary calcium excretion (hypocalciuric effect). Together, greater gut influx and lower renal clearance shift calcium balance upward.
- **Pharmacokinetic:** No clinically meaningful CYP450, P-gp, UGT, or chelation PK interaction is established between vitamin D3 and chlorthalidone. However, chlorthalidone binds erythrocyte carbonic anhydrase and exhibits a markedly longer elimination half-life than hydrochlorothiazide (PMID 22314115; FDA/NCBI pharmacology references cite ~40–60 h vs ~6–15 h), prolonging tubular exposure.
- **Therapeutic exception:** In surgical hypoparathyroidism, specialists occasionally leverage chlorthalidone hypocalciuria intentionally to blunt severe hypercalciuria (>350 mg/24 h) on high-dose vitamin D3 (PMID 1669167). This does not generalize to normoparathyroid OTC use.

### Human Clinical Evidence
- **Direct pair — severe toxicity case (PMID 33178509, *Cureus* 2020):** A 57-year-old woman 3 weeks post-parathyroidectomy taking cholecalciferol 10,000 IU/day, calcitriol 0.5 mcg BID, calcium carbonate 1 g TID, chlorthalidone 25 mg/day, and irbesartan 300 mg/day presented with nausea, vomiting, confusion, gait difficulty, and numbness. Labs confirmed Calcium Alkali Thiazide Syndrome (CATS): total calcium 23 mg/dL, ionized calcium 12.03 mg/dL, pH 7.59, HCO₃⁻ 33, creatinine 1.9 mg/dL (baseline 0.8), and PTH 0. Resolved after IV fluids and furosemide.
- **Direct pair — specialized series (PMID 1669167, *Pol Tyg Lek* 1991):** In 130 surgical hypoparathyroidism patients on high-dose vitamin D3 (4,200–195,000 IU/day) plus oral calcium, hydrochlorothiazide (43 ± 17 mg/day) or chlorthalidone (60 ± 22 mg/day) normalized severe hypercalciuria (>350 mg/24 h).
- **Class evidence — RCT post-hoc analysis (PMID 24657333, *Am J Med* 2014):** In a 3-month double-blind trial of 328 Black adults (median age 51) randomized to placebo or 1,000, 2,000, or 4,000 IU/day vitamin D3, 84 took hydrochlorothiazide (HCTZ). Mean 3-month serum calcium was +0.2 mg/dL higher in HCTZ users vs 44 non-HCTZ comparators (*P* < .001), yet only 1/84 (1.2%) developed hypercalcemia (vs 0/44). Limitations: HCTZ rather than chlorthalidone, short follow-up, and no baseline calcium in comparators.
- **Class evidence — population cohort (PMID 26751196, *J Clin Endocrinol Metab* 2016):** In Olmsted County (1992–2010), 221 residents developed thiazide-associated hypercalcemia (mean 5.2 years after initiation; mean age 67; 86.4% women), an incidence of 12 per 100,000 person-years (peak 20/100,000 in 2006). No severe hypercalcemia occurred; 71% remained hypercalcemic after stopping thiazides and 24% had primary hyperparathyroidism.
- **Systematic review & upper limits (PMID 23307906, *Nutr Clin Pract* 2013):** Across 109 reports (mostly class C/D quality), thiazides plus calcium and vitamin D may cause hypercalcemia in older adults, renal impairment, or hyperparathyroidism. Both NIH ODS (FNB) and EFSA (2012, reaffirmed 2023) set the adult vitamin D tolerable upper intake level at 100 µg/day (4,000 IU/day) from all sources; NIH ODS advises caution and calcium monitoring with thiazides.

### Physician / Pharmacist Discussion Points
- Review total daily vitamin D intake (supplements, multivitamins, fortified foods, active analogs) plus calcium supplements or alkali antacids before starting or adjusting supplementation.
- Ask whether baseline and periodic serum calcium and kidney function checks are appropriate, particularly in older adults, CKD, kidney stone history, or parathyroid disorders.
- Seek prompt medical evaluation for hypercalcemia warning signs: nausea, vomiting, poor appetite, excessive thirst, frequent urination, constipation, muscle weakness, or confusion.

```json
{
  "id": "vitamin_d3_plus_chlorthalidone",
  "pair_a": "Vitamin D3",
  "pair_b": "Chlorthalidone",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Chlorthalidone",
  "name_en": "Vitamin D3 + Chlorthalidone",
  "subtitle_fr": "Risque additif d’hypercalcémie par baisse de l’excrétion rénale du calcium",
  "subtitle_en": "Additive hypercalcemia risk via reduced renal calcium excretion",
  "verdict_fr": "Association à surveiller (prudence modérée, sévérité 2/4). Aucune contre-indication absolue n’est établie aux apports physiologiques, mais le cumul d’une absorption intestinale accrue du calcium (vitamine D3) et d’une rétention rénale (chlorthalidone) peut élever la calcémie. Le risque clinique devient majeur en cas de fortes doses, de co-prise de calcium ou de calcitriol, d’insuffisance rénale, d’âge avancé ou d’hyperparathyroïdie primaire méconnue. Tout projet de supplémentation relève d’une discussion avec le médecin prescripteur ou le pharmacien.",
  "verdict_en": "Use with caution (moderate risk, severity 2/4). There is no absolute contraindication at physiological intakes, yet increased intestinal calcium absorption (vitamin D3) paired with reduced renal calcium excretion (chlorthalidone) can elevate serum calcium. Clinical risk becomes serious with high doses, concurrent calcium or calcitriol, chronic kidney disease, older age, or unrecognized primary hyperparathyroidism. Any supplementation decision warrants discussion with the prescribing physician or pharmacist.",
  "mechanism_fr": "Interaction principalement pharmacodynamique, sans interaction pharmacocinétique majeure démontrée via CYP450, P-gp ou UGT. La vitamine D3 (cholécalciférol), après hydroxylations hépatique puis rénale, stimule l’absorption intestinale du calcium. La chlorthalidone, diurétique apparenté aux thiazidiques, inhibe le cotransporteur Na+/Cl- (NCC) du tube contourné distal et diminue l’excrétion urinaire de calcium (effet hypocalciuriant). Ces deux actions déplacent l’équilibre calcique vers une hausse de la calcémie. Sa demi-vie nettement prolongée par rapport à l’hydrochlorothiazide (liaison à l’anhydrase carbonique érythrocytaire) prolonge l’exposition pharmacologique. En hypoparathyroïdie postopératoire, cet effet est parfois exploité volontairement par des spécialistes pour réduire l’hypercalciurie.",
  "mechanism_en": "Primarily a pharmacodynamic interaction, with no major established CYP450, P-gp, or UGT pharmacokinetic interaction. Vitamin D3 (cholecalciferol), after hepatic and renal hydroxylation, increases intestinal calcium absorption. Chlorthalidone, a thiazide-like diuretic, inhibits the distal convoluted tubule Na+/Cl- cotransporter (NCC) and decreases urinary calcium excretion (hypocalciuric effect). Together, these actions shift calcium balance toward higher serum calcium. Compared with hydrochlorothiazide, chlorthalidone’s prolonged elimination half-life (linked to erythrocyte carbonic anhydrase binding) sustains exposure over a longer window. In postoperative hypoparathyroidism, specialists occasionally harness this hypocalciuric effect intentionally to blunt hypercalciuria.",
  "clinical_evidence_fr": "Les données directes sur le couple vitamine D3 + chlorthalidone reposent sur des rapports de cas et une série ancienne : un syndrome calcium-alcali-thiazide sévère (calcémie 23 mg/dL, alcalose métabolique, insuffisance rénale aiguë, PTH nulle) a été décrit après parathyroïdectomie sous chlorthalidone 25 mg/j, cholécalciférol 10 000 UI/j, calcitriol et carbonate de calcium (PMID 33178509). À l’inverse, dans l’hypoparathyroïdie chirurgicale (n=130), la chlorthalidone a normalisé l’hypercalciurie induite par de fortes doses de vitamine D3 (PMID 1669167). Les preuves de classe incluent une analyse post-hoc d’essai randomisé sous hydrochlorothiazide et vitamine D3 jusqu’à 4 000 UI/j (n=84 exposés : +0,2 mg/dL, 1 cas d’hypercalcémie ; PMID 24657333), une cohorte populationnelle (12 cas/100 000 personnes-années, 24 % d’hyperparathyroïdie primaire ; PMID 26751196) et une revue systématique (109 études ; PMID 23307906).",
  "clinical_evidence_en": "Direct evidence for vitamin D3 plus chlorthalidone comes mainly from case-level and specialized series: severe calcium-alkali-thiazide syndrome (calcium 23 mg/dL, metabolic alkalosis, acute kidney injury, suppressed PTH) occurred post-parathyroidectomy with chlorthalidone 25 mg/day, cholecalciferol 10,000 IU/day, calcitriol, and calcium carbonate (PMID 33178509). Conversely, in surgical hypoparathyroidism (n=130), chlorthalidone normalized high-dose vitamin D3-related hypercalciuria (PMID 1669167). Class evidence comprises a post-hoc RCT analysis of hydrochlorothiazide plus vitamin D3 up to 4,000 IU/day (n=84 exposed: +0.2 mg/dL mean calcium, 1 hypercalcemia case; PMID 24657333), a population cohort (12/100,000 person-years, 24% primary hyperparathyroidism; PMID 26751196), and a systematic review of 109 reports (PMID 23307906).",
  "guidance_fr": "Ne pas initier ni modifier de supplémentation en vitamine D3 (en particulier à forte dose ou associée à du calcium, du calcitriol ou des antiacides alcalins) sans avis du médecin prescripteur ou du pharmacien en cas de traitement par chlorthalidone. Aucune posologie individuelle ne peut être recommandée ici. Aborder avec le clinicien la pertinence d’un contrôle biologique périodique de la calcémie et de la fonction rénale, surtout chez les sujets âgés, insuffisants rénaux ou ayant des antécédents parathyroïdiens ou lithiasiques. Consulter rapidement devant des signes évocateurs d’hypercalcémie : nausées, vomissements, soif intense, polyurie, constipation, faiblesse musculaire ou confusion.",
  "guidance_en": "Do not start or adjust vitamin D3 supplements—especially high doses or combinations with calcium, calcitriol, or alkali antacids—without consulting your prescribing physician or pharmacist while taking chlorthalidone. No individual dosing advice is provided here. Ask your clinician whether periodic monitoring of serum calcium and kidney function is appropriate, particularly for older adults, people with impaired renal function, or those with parathyroid or kidney stone history. Seek prompt medical evaluation for possible hypercalcemia symptoms such as nausea, vomiting, excessive thirst, frequent urination, constipation, muscle weakness, or confusion.",
  "pmids": [
    "33178509",
    "24657333",
    "26751196",
    "23307906",
    "1669167",
    "22314115"
  ],
  "refs": [
    {
      "label": "Rehan et al. 2020 — Calcium Alkali Thiazide Syndrome (Cureus, PMID 33178509)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33178509/"
    },
    {
      "label": "Chandler et al. 2014 — HCTZ & Vitamin D3 RCT post-hoc (Am J Med, PMID 24657333)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24657333/"
    },
    {
      "label": "Griebeler et al. 2016 — Thiazide-Associated Hypercalcemia (JCEM, PMID 26751196)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26751196/"
    },
    {
      "label": "Robien et al. 2013 — Drug–Vitamin D Interactions Review (Nutr Clin Pract, PMID 23307906)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Sawicki et al. 1991 — Postop Hypoparathyroidism Therapy (Pol Tyg Lek, PMID 1669167)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/1669167/"
    },
    {
      "label": "Kountz et al. 2012 — Chlorthalidone Pharmacology Review (Postgrad Med, PMID 22314115)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22314115/"
    }
  ]
}
```