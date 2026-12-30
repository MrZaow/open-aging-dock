<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_amiloride | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Evidence Synthesis: Vitamin D3 + Amiloride (OTC x Rx)

**Classification:** `CAUTION` | **Severity:** `2 / 4` (mild-to-moderate, context-dependent)

### 1. Pharmacokinetic Assessment
No hepatic cytochrome P450 (CYP), UGT, P-gp, or gastrointestinal absorption/chelation interaction is established between cholecalciferol (vitamin D3) and amiloride. In healthy volunteers, 49% of an oral amiloride dose is recovered unchanged in urine, with renal clearance roughly three times creatinine clearance (reflecting predominant tubular secretion) and approximately 40% plasma protein binding (Spahn et al., 1987; PMID 3428342). Renal impairment decreases amiloride clearance, prolonging its half-life and increasing plasma accumulation—which drives amiloride's primary prescribing concern of **hyperkalemia** rather than any vitamin D3 metabolic clash.

### 2. Pharmacodynamic & Renal Calcium Handling
Vitamin D3 promotes intestinal calcium (and phosphate) absorption. Amiloride is a potassium-sparing epithelial sodium channel (ENaC) blocker in the collecting duct. Although classic drug-interaction warnings focus on thiazide diuretics, human physiology shows amiloride can also conserve calcium:
- **Acute human hypocalciuria:** In a post hoc analysis of 48 healthy males on a high-sodium/low-potassium diet, oral amiloride 20 mg lowered urinary calcium excretion by **80%** at 3 hours (remaining suppressed at 6 hours), accompanied by a one-third drop in fractional lithium excretion consistent with increased proximal tubular reabsorption, while not excluding a distal tubular effect (Harmacek et al., 2022; PMID 33914065).
- **Chronic / patient-level nuance:** In 7 patients with calcium nephrolithiasis treated for 1 month per phase, amiloride 2.5 mg twice daily alone lowered urinary calcium in only 2 of 7 patients; however, adding amiloride to hydrochlorothiazide (HCTZ) slightly amplified HCTZ-induced hypocalciuria in 5 of 7 patients while moderating serum potassium reductions (Leppla et al., 1983; PMID 6619267).
- **Null RCT signal on serum calcium/PTH:** In a randomized, double-blind, placebo-controlled trial in primary hyperparathyroidism, 4 weeks of maximally tolerated amiloride monotherapy significantly lowered blood pressure and increased renin/aldosterone without significantly altering serum calcium or PTH versus placebo (Parksook et al., 2023; PMID 36316798).

### 3. Direct vs. Class Evidence on Hypercalcemia Risk
- **Direct case signal (rare):** A 73-year-old woman with hypertension, a parathyroid adenoma, recurrent colonic pseudo-obstruction (Ogilvie's syndrome), and chronic hypokalemia developed severe hypercalcemia (**14.4 mg/dL**), elevated PTH, and altered mental status after starting amiloride; symptoms improved upon discontinuation and subsequent cinacalcet therapy (Golbus et al., 2023; PMID 37870265).
- **Thiazide co-formulation trap (high practical relevance):** Amiloride is frequently prescribed in fixed-dose combinations with hydrochlorothiazide. Thiazide-plus-vitamin D class evidence shows modest calcium elevation with generally low overt risk at moderate vitamin D3 doses: in a post hoc analysis of 328 Black adults randomized to placebo or 1,000, 2,000, or 4,000 IU/day cholecalciferol for 3 months, HCTZ users (n=84) had higher serum calcium by **+0.2 mg/dL** (P < 0.001) versus non-users (n=44), with 1 hypercalcemia case in the HCTZ group and 0 in non-users (Chandler et al., 2014; PMID 24657333). In pediatric/adult renal hypophosphatemic rickets receiving oral calcitriol and phosphate plus HCTZ/amiloride (119 therapy-months), urinary calcium dropped sharply and one transient episode of hypercalcemia/hypercalciuria occurred (Alon et al., 1985; PMID 3885156). In the Japanese Adverse Drug Event Report database (2004-2024), positive hypercalcemia reporting signals were detected for topical vitamin D3 analogs plus oral thiazides, with age >= 70 years, thiazide/loop diuretics, and chronic kidney disease (CKD) linked to higher reporting (Inoue et al., 2025; PMID 41100446).

### 4. Clinical Limitations & Physician/Pharmacist Guidance
No randomized trial directly evaluates cholecalciferol supplementation on top of chronic amiloride monotherapy. Note that the pre-fetched PubMed hits (tocotrienols, multiple sclerosis co-expression networks) were irrelevant and excluded in favor of live-verified PubMed records listed above. All management decisions—verifying plain amiloride vs. amiloride/HCTZ formulations, assessing whether high-dose vitamin D3 or calcium supplements are warranted, and deciding whether to monitor serum calcium, creatinine/eGFR, and potassium—belong strictly in discussion with the patient's prescribing physician or pharmacist. Hyperkalemia monitoring remains central to amiloride therapy whenever renal function is reduced, regardless of vitamin D3 intake. Patients should promptly report nausea, thirst, polyuria, muscle weakness, or confusion.

```json
{
  "id": "vitamin_d3_plus_amiloride",
  "pair_a": "Vitamin D3",
  "pair_b": "Amiloride",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Amiloride",
  "name_en": "Vitamin D3 + Amiloride",
  "subtitle_fr": "Risque théorique et contextuel de rétention calcique (surtout si fortes doses de D3, IRC ou association HCTZ)",
  "subtitle_en": "Theoretical, context-dependent calcium-retention caution (especially with high-dose D3, CKD, or HCTZ combos)",
  "verdict_fr": "Prudence modérée (niveau 2/4), sans contre-indication directe ni interaction CYP établie avec une supplémentation standard en vitamine D3. L'amiloride est un diurétique épargneur de potassium capable de réduire fortement la calciurie en aigu, mais un essai randomisé dans l'hyperparathyroïdie primaire n'a montré aucune hausse significative de la calcémie sous monothérapie. En pratique, la vigilance porte surtout sur les fortes doses de vitamine D3, le calcium associé, l'insuffisance rénale, l'hyperparathyroïdie sous-jacente et les spécialités combinant amiloride et hydrochlorothiazide.",
  "verdict_en": "Mild-to-moderate caution (severity 2/4), with no direct contraindication or established CYP interaction for standard vitamin D3 supplementation. Amiloride is a potassium-sparing diuretic that can acutely reduce urinary calcium excretion, yet a randomized trial in primary hyperparathyroidism showed no significant serum calcium or PTH rise versus placebo. Clinical vigilance mainly applies to high-dose vitamin D3, concurrent calcium supplements, renal impairment, occult hyperparathyroidism, and fixed-dose amiloride plus hydrochlorothiazide products.",
  "mechanism_fr": "Pharmacocinétique : aucune interaction majeure via les cytochromes P450 n'est établie ; chez le volontaire sain, 49 % de la dose orale d'amiloride sont éliminés sous forme inchangée dans les urines par sécrétion tubulaire, avec accumulation en cas d'insuffisance rénale (PMID 3428342). Pharmacodynamique : la vitamine D3 stimule l'absorption intestinale du calcium, tandis que l'amiloride (bloqueur ENaC) a réduit la calciurie de 80 % à 3 h chez des volontaires sains sous régime hypersodé, probablement via une réabsorption tubulaire proximale accrue (fraction excrétée de lithium en baisse d'un tiers), sans exclure un effet distal (PMID 33914065). L'association fixe avec l'hydrochlorothiazide renforce ce risque de bilan calcique positif.",
  "mechanism_en": "Pharmacokinetics: no major cytochrome P450 interaction is established; in healthy volunteers, 49% of an oral amiloride dose is recovered unchanged in urine via tubular secretion, and renal impairment prolongs its half-life and causes accumulation (PMID 3428342). Pharmacodynamics: vitamin D3 increases intestinal calcium absorption, whereas amiloride (an ENaC blocker) reduced urinary calcium excretion by 80% at 3 h in healthy volunteers on a high-sodium diet—likely driven by increased proximal tubular reabsorption (fractional lithium excretion fell by one-third), without excluding a distal effect (PMID 33914065). Fixed-dose combinations with hydrochlorothiazide further promote calcium retention.",
  "clinical_evidence_fr": "Aucun essai dédié ne teste directement cholécalciférol + amiloride seul. Chez 7 patients lithiasiques, l'amiloride seul a baissé la calciurie chez 2/7 cas et renforcé l'effet hypocalciuriant de l'HCTZ chez 5/7 en limitant l'hypokaliémie (PMID 6619267). Dans un essai randomisé contrôlé (4 sem., hyperparathyroïdie primaire), l'amiloride n'a pas modifié significativement calcémie ni PTH vs placebo (PMID 36316798). Un cas décrit toutefois une hypercalcémie à 14,4 mg/dL démasquant un adénome parathyroïdien (PMID 37870265). En données de classe avec l'HCTZ (souvent co-formulé), le cholécalciférol jusqu'à 4 000 UI/j a élevé la calcémie de +0,2 mg/dL (hypercalcémie : 1/84 ; PMID 24657333), avec signal de pharmacovigilance sous analogues topiques de D3 + thiazidiques (PMID 41100446) et un épisode transitoire sous calcitriol + HCTZ/amiloride (PMID 3885156).",
  "clinical_evidence_en": "No dedicated trial tests cholecalciferol plus amiloride alone. In 7 stone-forming patients, amiloride alone cut urinary calcium in 2/7 and slightly enhanced HCTZ hypocalciuria in 5/7 while limiting potassium loss (PMID 6619267). In a 4-week randomized trial in primary hyperparathyroidism, amiloride did not significantly alter serum calcium or PTH vs placebo (PMID 36316798). Still, one case reports hypercalcemia (14.4 mg/dL) unmasking a parathyroid adenoma (PMID 37870265). For commonly co-formulated HCTZ, cholecalciferol up to 4,000 IU/d raised serum calcium by +0.2 mg/dL (hypercalcemia: 1/84; PMID 24657333). Japanese pharmacovigilance flagged topical vitamin D3 analogs plus thiazides (PMID 41100446), and one transient hypercalcemia occurred on calcitriol plus HCTZ/amiloride (PMID 3885156).",
  "guidance_fr": "Avant de débuter ou d'ajuster une supplémentation en vitamine D3 sous amiloride, discutez-en avec votre médecin ou votre pharmacien. Vérifiez si le traitement contient uniquement de l'amiloride ou une association fixe avec un thiazidique (hydrochlorothiazide), où la prudence calcique est mieux établie. Le suivi biologique (calcémie, créatinine, kaliémie — le risque d'hyperkaliémie étant lié à l'amiloride et à la fonction rénale, non à la vitamine D3) relève d'une décision médicale, en particulier en cas de fortes doses de vitamine D3, d'apport calcique associé, d'âge avancé, d'insuffisance rénale chronique ou d'hyperparathyroïdie. Signalez rapidement au médecin nausées, soif intense, polyurie, faiblesse musculaire ou confusion.",
  "guidance_en": "Discuss any initiation or change in vitamin D3 supplementation while taking amiloride with your physician or pharmacist—never adjust prescription diuretics or dosing independently. Confirm whether the prescription is plain amiloride or a fixed-dose combination with hydrochlorothiazide, where calcium-retention caution is better established. Whether to monitor serum calcium, renal function, and serum potassium (note that hyperkalemia risk stems from amiloride and kidney function rather than vitamin D3 itself) should be determined by your clinician, particularly with high-dose vitamin D3, added calcium supplements, older age, chronic kidney disease, or suspected hyperparathyroidism. Promptly report nausea, excessive thirst, frequent urination, muscle weakness, or confusion.",
  "pmids": [
    "33914065",
    "36316798",
    "37870265",
    "3428342",
    "6619267",
    "24657333",
    "41100446",
    "3885156"
  ],
  "refs": [
    {
      "label": "Harmacek et al., 2022 - Acute amiloride hypocalciuria (PMID 33914065)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33914065/"
    },
    {
      "label": "Parksook et al., 2023 - Amiloride RCT in PHPT (PMID 36316798)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36316798/"
    },
    {
      "label": "Golbus et al., 2023 - Amiloride unmasking hypercalcemia (PMID 37870265)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37870265/"
    },
    {
      "label": "Spahn et al., 1987 - Amiloride renal pharmacokinetics (PMID 3428342)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/3428342/"
    },
    {
      "label": "Chandler et al., 2014 - HCTZ + vitamin D3 trial analysis (PMID 24657333)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24657333/"
    },
    {
      "label": "Inoue et al., 2025 - Topical vitamin D3 analogs + thiazides (PMID 41100446)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41100446/"
    }
  ]
}
```