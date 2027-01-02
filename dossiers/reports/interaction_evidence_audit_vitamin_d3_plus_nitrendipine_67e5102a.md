<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_nitrendipine | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Executive Pharmacology Assessment: Vitamin D3 + Nitrendipine

**Classification:** `NEUTRAL` — **Severity:** `1 / 4` (mild/benign at standard nutritional intakes)  
**Pair Type:** OTC × Rx (cholecalciferol × dihydropyridine calcium channel blocker)  
**Direct Human Trial Evidence:** None identified on PubMed for the exact `Vitamin D3 + Nitrendipine` combination.

### 1. Pharmacokinetic Evaluation (CYP3A4 Interplay)
- **Nitrendipine metabolism:** Nitrendipine is a dihydropyridine L-type calcium channel blocker cleared primarily via extensive presystemic/hepatic CYP3A4 metabolism. Clinical crossover data illustrate pronounced sensitivity to presystemic metabolic inhibition: in healthy men (`n = 9`), oral racemic nitrendipine (20 mg) AUC rose by **+106%** (95% CI: 64–158%) with grapefruit juice and **+154%** (95% CI: 77–265%) with cimetidine (Soons et al., 1991, PMID 1914375).
- **Vitamin D–CYP3A4 axis:** CYP3A4 participates in the metabolism of vitamin D metabolites, while vitamin D regulates CYP3A4 expression (Wang et al., 2013, PMID 22985909). A systematic review of drug–vitamin D interactions explicitly emphasized the lack of robust human clinical trials clarifying risk for CYP3A4-metabolized drugs (Robien et al., 2013, PMID 23307906).
- **Class signal from another CYP3A4 substrate:** In a small human study (`n = 16`), supplemental vitamin D (800 IU/day for 6 weeks) lowered atorvastatin and active metabolite concentrations (`P < 0.001`) while still lowering LDL-C (97 ± 28 vs 83 ± 30 mg/dL) and total cholesterol (169 ± 35 vs 157 ± 37 mg/dL, `P < 0.005`) (Schwartz, 2009, PMID 18754003). Whether cholecalciferol reduces nitrendipine exposure in humans remains **untested**.

### 2. Pharmacodynamic Evaluation (Blood Pressure & Calcium Homeostasis)
- **Adjunctive BP evidence (indirect, dihydropyridine class):** No RCT evaluates vitamin D3 added to nitrendipine. In a single-center double-blind placebo-controlled trial (`n = 126`, grades I–II essential hypertension on nifedipine 30 mg/day), add-on vitamin D 2,000 IU/day for 6 months raised mean 25(OH)D from 19.4 ± 11.6 to 34.1 ± 12.2 ng/mL (`P < 0.001`) and reduced 24-h ambulatory BP versus placebo by **−6.2 mmHg SBP** (95% CI: −11.2 to −1.1) and **−4.2 mmHg DBP** (95% CI: −8.8 to −0.3; `P < 0.001`), with a larger drop (−7.1/−5.7 mmHg) when baseline 25(OH)D was < 30 ng/mL (`n = 113`) and comparable tolerability (Chen et al., 2014, PMID 24942709).
- **Broader pooled evidence (why this is NOT graded SYNERGY):** The individual-patient-data meta-analysis by Beveridge et al. (2015, PMID 25775274; 46 RCTs, `n = 4,541`; IPD 27 RCTs, `n = 3,092`) found **no blood-pressure reduction** (trial-level SBP 0.0 mmHg, `P = .97`; DBP −0.1 mmHg, `P = .84`; IPD SBP −0.5 mmHg, `P = .27`; DBP 0.2 mmHg, `P = .38`). An umbrella review of 21 meta-analyses reported clinically minimal WMD reductions (SBP −0.69, DBP −0.66 mmHg) and null SMDs (Meng et al., 2023, PMID 37612170). A meta-analysis restricted to hypertensive adults with hypovitaminosis D (14 RCTs reviewed, 11 pooled) found significant SBP reduction without DBP effect, with substantial subgroup heterogeneity (Serra et al., 2024, PMID 38164948).
- **Electrolyte / calcium / organ risk:** Oral dihydropyridine CCBs do not cause hypercalcemia (unlike thiazide diuretics). Hypercalciuria/hypercalcemia risk is driven by excessive vitamin D intake above the adult tolerable upper intake level of **100 µg/day (4,000 IU/day)** from all sources (EFSA NDA Panel 2023, e8145; NIH ODS), active vitamin D analogs (e.g., calcitriol), renal impairment, or concurrent calcium/thiazide therapy. No bleeding, serotonergic, hepatotoxic, or nephrotoxic interaction is established at standard intakes.

### 3. Clinical & Safety Framing (Physician/Pharmacist Discussion Only)
- Standard OTC vitamin D3 intakes within nutritional limits appear compatible with prescription nitrendipine; **no empirical dose adjustment is supported**.
- Patients considering high-dose supplementation, correcting confirmed deficiency, taking concomitant thiazide diuretics/calcium, or using active vitamin D analogs should **discuss monitoring (serum 25(OH)D, calcium, renal function, and home/office blood pressure) with their physician or pharmacist**.
- Any dizziness, unexpected hypotension, or signs of excess calcium should be promptly reported; nitrendipine should never be altered or discontinued without prescriber oversight.

```json
{
  "id": "vitamin_d3_plus_nitrendipine",
  "pair_a": "Vitamin D3",
  "pair_b": "Nitrendipine",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Nitrendipine",
  "name_en": "Vitamin D3 + Nitrendipine",
  "subtitle_fr": "Aucun essai clinique direct ni contre-indication établie ; vigilance théorique CYP3A4 et suivi tensionnel si fortes doses ou carence",
  "subtitle_en": "No direct clinical trial or established contraindication; theoretical CYP3A4 interplay and BP monitoring with high doses or deficiency",
  "verdict_fr": "Association jugée NEUTRE (sévérité 1/4) aux apports nutritionnels usuels : aucune contre-indication ni interaction clinique démontrée entre le cholécalciférol (vitamine D3) et la nitrendipine. Aucun essai humain direct n'évalue ce duo précis ; les preuves sur la tension proviennent d'études de classe (nifédipine) ou de méta-analyses globales contrastées. Toute supplémentation élevée ou tout suivi sous nitrendipine (médicament sur ordonnance) se discute avec le médecin ou le pharmacien.",
  "verdict_en": "Rated NEUTRAL (severity 1/4) at standard nutritional intakes: no contraindication or established clinical interaction exists between cholecalciferol (vitamin D3) and nitrendipine. No direct human trial tests this exact pair; blood-pressure data come from class studies (nifedipine) or mixed/null pooled meta-analyses. Any high-dose supplementation or monitoring alongside prescription nitrendipine should be discussed with a physician or pharmacist.",
  "mechanism_fr": "Sur le plan pharmacocinétique, la nitrendipine subit un fort effet de premier passage dépendant du CYP3A4, avec une sensibilité marquée à l'inhibition métabolique présystémique (jus de pamplemousse et cimétidine, Soons 1991). La vitamine D entretient une interaction bidirectionnelle avec le CYP3A4 (métabolisme des dérivés et régulation de l'expression du CYP3A4, Wang 2013), sans preuve clinique d'altération des taux de nitrendipine. Une baisse d'exposition à l'atorvastatine a toutefois été observée sous vitamine D (n=16, Schwartz 2009). Sur le plan pharmacodynamique, la correction d'une carence en vitamine D pourrait soutenir modestement la régulation tensionnelle ; seuls des excès prolongés (hypercalciurie/hypercalcémie) exposent à un risque cardiovasculaire ou rénal.",
  "mechanism_en": "Pharmacokinetically, nitrendipine undergoes extensive CYP3A4-mediated first-pass metabolism, and clinical crossover data show marked sensitivity to presystemic metabolic inhibition (grapefruit juice and cimetidine, Soons 1991). Vitamin D shows bidirectional interplay with CYP3A4 (metabolite metabolism and regulation of CYP3A4 expression, Wang 2013), though altered nitrendipine exposure has not been demonstrated in humans. Lower atorvastatin concentrations were observed with supplemental vitamin D (n=16, Schwartz 2009). Pharmacodynamically, correcting vitamin D deficiency may modestly support blood pressure control; only sustained excess (hypercalciuria/hypercalcemia) poses cardiovascular or renal risk.",
  "clinical_evidence_fr": "Aucune étude clinique directe n'a évalué vitamine D3 + nitrendipine. Par extrapolation à une autre dihydropyridine, un essai randomisé en double aveugle (Chen 2014, n=126) a observé qu'ajouter 2 000 UI/j de vitamine D à la nifédipine (30 mg/j) durant 6 mois réduisait la PA ambulatoire sur 24 h de −6,2/−4,2 mmHg (p<0,001), surtout en cas de 25(OH)D <30 ng/mL (−7,1/−5,7 mmHg), avec tolérance similaire. À l'inverse, la méta-analyse sur données individuelles de Beveridge 2015 (46 essais, n=4 541) est nulle (PAS 0,0 ; PAD −0,1 mmHg), et la méta-analyse parapluie de Meng 2023 (21 méta-analyses) montre un effet très faible en WMD (−0,69/−0,66 mmHg) et nul en SMD. Serra 2024 rapporte une baisse de PAS chez des hypertendus carencés (11 essais). Robien 2013 souligne le manque d'essais robustes sur les substrats CYP3A4.",
  "clinical_evidence_en": "No direct human clinical trial has tested vitamin D3 plus nitrendipine. Extrapolating to another dihydropyridine, one double-blind RCT (Chen 2014, n=126) found adding vitamin D 2,000 IU/day to nifedipine 30 mg/day for 6 months lowered 24-h ambulatory BP by −6.2/−4.2 mmHg (p<0.001), chiefly when baseline 25(OH)D was <30 ng/mL (−7.1/−5.7 mmHg), with similar tolerability. Conversely, the IPD meta-analysis by Beveridge 2015 (46 trials, n=4,541) found no BP effect (SBP 0.0, DBP −0.1 mmHg), and Meng 2023 (21 meta-analyses) showed minimal WMD changes (−0.69/−0.66 mmHg) and null SMDs. Serra 2024 noted SBP lowering in hypertensive adults with hypovitaminosis D (11 RCTs). Robien 2013 highlights the evidence gap for CYP3A4 substrates.",
  "guidance_fr": "Avant de débuter ou d'augmenter la vitamine D3 sous nitrendipine (traitement sur ordonnance), parlez-en à votre médecin ou pharmacien afin d'évaluer votre statut 25(OH)D, votre fonction rénale et vos éventuels autres traitements (ex. diurétiques thiazidiques ou calcium, qui accroissent le risque d'hypercalcémie). Éviter de dépasser en automédication la limite supérieure de sécurité adulte fixée à 100 µg/j (4 000 UI/j, toutes sources confondues ; EFSA 2023, NIH ODS) sans suivi médical. Signaler tout vertige, hypotension inhabituelle ou symptôme d'excès calcique et ne jamais modifier la nitrendipine sans avis médical. Les formes actives (calcitriol) relèvent d'un suivi biologique strict.",
  "guidance_en": "Before starting or increasing vitamin D3 alongside prescription nitrendipine, discuss it with your physician or pharmacist to review 25(OH)D status, renal function, and co-medications (e.g., thiazide diuretics or calcium supplements, which raise hypercalcemia risk). Avoid exceeding the adult tolerable upper intake level of 100 mcg/day (4,000 IU/day from all sources; EFSA 2023, NIH ODS) without medical supervision. Report dizziness, unusual hypotension, or signs of excess calcium, and never adjust nitrendipine without prescriber guidance. Active vitamin D analogs (e.g., calcitriol) require strict laboratory monitoring.",
  "pmids": [
    "24942709",
    "25775274",
    "37612170",
    "38164948",
    "23307906",
    "22985909",
    "18754003",
    "1914375"
  ],
  "refs": [
    {
      "label": "Chen et al. (2014) — Vitamin D + nifedipine RCT in essential hypertension (Atherosclerosis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24942709/"
    },
    {
      "label": "Beveridge et al. (2015) — Vitamin D & blood pressure IPD meta-analysis (JAMA Intern Med)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "Robien et al. (2013) — Drug-vitamin D interactions systematic review (Nutr Clin Pract)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Wang et al. (2013) — Interplay between vitamin D and CYP3A4 (J Steroid Biochem Mol Biol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22985909/"
    },
    {
      "label": "NIH ODS — Vitamin D Health Professional Fact Sheet (UL 100 mcg / 4,000 IU; interactions)",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    },
    {
      "label": "EFSA NDA Panel (2023) — Tolerable upper intake level for vitamin D (EFSA Journal 21:e8145)",
      "url": "https://doi.org/10.2903/j.efsa.2023.8145"
    }
  ]
}
```