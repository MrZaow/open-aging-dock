<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_amlodipine | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Executive Verdict — `NEUTRAL` (Severity `1/4`)

Standard **vitamin D3 (cholecalciferol)** has **no established direct clinical interaction** with **amlodipine** (dihydropyridine calcium channel blocker, Rx). Regulatory and reference sources (FDA Norvasc label confirming unaffected serum calcium, NIH ODS, Drugs.com) do not flag this pair. Randomized trials also rule out an **antihypertensive synergy**. Only indirect caveats—high-dose vitamin D3, co-supplemented calcium, and theoretical CYP3A4 modulation—merit physician or pharmacist awareness.

## 1. Pharmacokinetic Axis (CYP3A4 / VDR)

- **Amlodipine clearance:** Human liver microsome assays show CYP3A4 mediates primary dehydrogenation of amlodipine to metabolite M9, fully blocked by ketoconazole and CYP3cide (**Zhu 2014**, PMID `24301608`).
- **Vitamin D3 / VDR–CYP3A4:** Active `1,25(OH)2D` can upregulate CYP3A4 via VDR. In 16 atorvastatin-treated adults, **800 IU/day D3 for 6 weeks** lowered atorvastatin and active metabolite concentrations (`P < 0.001`) while reducing LDL-C (`97±28` vs `83±30 mg/dL`, `P < 0.005`) (**Schwartz 2009**, PMID `18754003`).
- **Evidence gap:** A systematic review of 109 drug–vitamin D reports (**Robien 2013**, PMID `23307906`) flagged CYP3A4 substrates as understudied. **No direct human PK trial has tested vitamin D3 + amlodipine**, and no dose adjustment is recognized.

## 2. Pharmacodynamic Axis (Blood Pressure & Calcium)

- **No BP synergy:** An IPD meta-analysis of **46 RCTs (`n = 4,541`; IPD: 27 RCTs, `n = 3,092`)** found no BP reduction from vitamin D: trial-level SBP `0.0 mm Hg` (95% CI `-0.8` to `0.8`, `P = 0.97`) and DBP `-0.1 mm Hg` (`-0.6` to `0.5`, `P = 0.84`) (**Beveridge 2015**, PMID `25775274`). In **resistant HTN** (`n = 68` on ≥ 3 agents), **100,000 IU D3 q2mo for 6 months** did not reduce 24-h ABPM (SBP `+3 mm Hg`, `P = 0.33`; DBP `-2 mm Hg`, `P = 0.29`) (**Witham 2014**, PMID `24420547`).
- **Calcium + D3 signal:** In a triple-blind RCT (`n = 98` postmenopausal hypertensive women, 8 weeks, 24-h ABPM; `NCT04618952`), **calcium + vitamin D** modestly raised SBP (`P = 0.047`) and DBP (`P = 0.015`). The **CCB subgroup** showed notable rises vs baseline (SBP `P = 0.019`; DBP `P = 0.001`) (**Sharifi 2022**, PMID `35562420`). Because calcium was co-administered and amlodipine was not isolated, this signals caution for **Ca + D3**, not proven antagonism by isolated D3.
- **Acute calcium & bidirectional notes:** In 20 hypertensive patients on **verapamil**, IV calcium gluconate (`1,375 mg`) raised ionized Ca (`1.24±0.01` to `1.40±0.2 mmol/L`, `P < 0.001`) without reversing mean BP reduction, though individual responses varied (**Midtbø 1987**, PMID `3615342`). A 12-week study noted higher vitamin D levels on amlodipine vs valsartan (**Ay 2013**, PMID `23560469`).

## 3. Contrast with Thiazides & Safety Limits

- Unlike **thiazide diuretics** (which reduce urinary calcium excretion and carry a hypercalcemia warning with Ca + D3; Robien 2013), **amlodipine does not alter renal calcium excretion or serum calcium**.
- **Adult upper limit:** **EFSA (2023)** maintains a vitamin D Tolerable Upper Intake Level (UL) of **100 µg/day (4,000 IU/day)** based on persistent hypercalciuria. Chronic excess increases hypercalcemia risk independently of amlodipine.

## 4. Key Evidence Table

| Study (PMID) | Design / Population | Finding |
| :--- | :--- | :--- |
| Beveridge 2015 (`25775274`) | SR + IPD MA (46 RCTs, `n = 4,541`) | Null effect on SBP/DBP |
| Witham 2014 (`24420547`) | RCT, resistant HTN (`n = 68`) | 100k IU D3 q2mo: no 24-h BP fall |
| Sharifi 2022 (`35562420`) | RCT, postmenopausal HTN (`n = 98`) | Ca+D3 raised BP; CCB subgroup significant |
| Schwartz 2009 (`18754003`) | Human PK, atorvastatin (`n = 16`) | 800 IU/d D3 lowered CYP3A4 substrate |
| Zhu 2014 (`24301608`) | HLM in vitro metabolism | CYP3A4 drives amlodipine M9 clearance |
| Robien 2013 (`23307906`) | SR (109 drug–D reports) | CYP3A4 gap; thiazide risk, not CCBs |

## 5. Physician / Pharmacist Discussion Framing

Because amlodipine is a prescription drug, vitamin D3 supplementation should be **discussed with the prescribing physician or pharmacist** without altering antihypertensive dosing independently. Key checks: keep total vitamin D below the adult 4,000 IU/day UL unless medically supervised, review any **co-supplemented calcium** (reasonable to track BP in CCB users), and consider renal function and serum calcium/25(OH)D if high-dose repletion is planned.

```json
{
  "id": "vitamin_d3_plus_amlodipine",
  "pair_a": "Vitamin D3",
  "pair_b": "Amlodipine",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Amlodipine",
  "name_en": "Vitamin D3 + Amlodipine",
  "subtitle_fr": "Aucune interaction directe avérée aux doses nutritionnelles ; prudence théorique avec calcium associé ou très fortes doses",
  "subtitle_en": "No established direct interaction at standard doses; theoretical caution with added calcium or excess vitamin D",
  "verdict_fr": "Association globalement neutre aux apports standards : les référentiels (FDA/Norvasc, NIH ODS, Drugs.com) ne signalent aucune interaction clinique directe entre la vitamine D3 (cholécalciférol) et l'amlodipine. L'association n'apporte toutefois pas de synergie démontrée sur la tension artérielle. Une nuance demeure en cas de fortes doses de vitamine D3 (> 4 000 UI/j) ou de co-supplémentation en calcium, à aborder avec le médecin ou le pharmacien.",
  "verdict_en": "Overall neutral combination at standard nutritional intakes: regulatory and reference sources (FDA/Norvasc label, NIH ODS, Drugs.com) list no established direct clinical interaction between vitamin D3 (cholecalciferol) and amlodipine. However, there is no proven blood-pressure synergy either. Minor caveats apply with high-dose vitamin D3 (> 4,000 IU/day) or co-supplemented calcium, which warrant physician or pharmacist review.",
  "mechanism_fr": "Sur le plan pharmacocinétique, l'amlodipine est principalement métabolisée par le CYP3A4 en dérivé pyridine M9 (Zhu 2014). Or, la forme active de la vitamine D (1,25(OH)2D) peut activer le récepteur VDR et induire faiblement le CYP3A4, un mécanisme évoqué pour expliquer la baisse des taux d'atorvastatine sous 800 UI/j de D3 (Schwartz 2009), sans preuve directe pour l'amlodipine. Sur le plan pharmacodynamique, l'amlodipine bloque les canaux calciques de type L sans modifier la calcémie ; un excès de vitamine D (ou un apport calcique élevé) accroît toutefois l'absorption intestinale du calcium et pourrait théoriquement contrecarrer la vasodilatation chez certains profils sensibles.",
  "mechanism_en": "Pharmacokinetically, amlodipine is cleared primarily via CYP3A4-mediated dehydrogenation to its M9 pyridine metabolite (Zhu 2014). Active vitamin D (1,25(OH)2D) can modestly induce CYP3A4 through VDR signaling—proposed to explain reduced atorvastatin concentrations with 800 IU/day vitamin D3 (Schwartz 2009)—though no human pharmacokinetic study has tested amlodipine directly. Pharmacodynamically, amlodipine blocks L-type calcium channels without altering serum calcium concentrations; excess vitamin D or co-supplemented calcium increases intestinal calcium absorption and could theoretically blunt vasodilation in susceptible individuals.",
  "clinical_evidence_fr": "Aucun essai pharmacocinétique humain n'a testé directement vitamine D3 et amlodipine. Une méta-analyse sur données individuelles (46 ECR, n=4 541 ; Beveridge 2015) conclut à l'absence d'effet de la vitamine D sur la pression systolique (0,0 mm Hg ; IC 95 % −0,8 à 0,8) et diastolique (−0,1 mm Hg ; −0,6 à 0,5). Dans l'hypertension résistante (n=68 sous ≥ 3 traitements ; Witham 2014), 100 000 UI de D3 tous les 2 mois n'ont pas réduit la MAPA. En revanche, un ECR en triple aveugle chez 98 femmes ménopausées hypertendues (Sharifi 2022) rapporte une hausse modeste de la tension sous calcium + vitamine D, marquée dans le sous-groupe sous inhibiteurs calciques (PAS P=0,019 ; PAD P=0,001). Une petite étude (Ay 2013) suggère aussi des taux de vitamine D plus élevés sous amlodipine que sous valsartan.",
  "clinical_evidence_en": "No dedicated human pharmacokinetic trial has directly evaluated vitamin D3 plus amlodipine. An individual-patient-data meta-analysis (46 RCTs, n=4,541; Beveridge 2015) found vitamin D ineffective for blood pressure lowering (SBP 0.0 mm Hg, 95% CI −0.8 to 0.8; DBP −0.1 mm Hg, −0.6 to 0.5). In resistant hypertension (n=68 on ≥ 3 agents; Witham 2014), 100,000 IU D3 every 2 months did not lower 24-h ambulatory BP. Conversely, a triple-blind RCT in 98 postmenopausal hypertensive women (Sharifi 2022) found modest BP increases with calcium plus vitamin D co-supplementation, notable in the calcium channel blocker subgroup (SBP P=0.019; DBP P=0.001). A small comparative study (Ay 2013) also noted higher vitamin D levels with amlodipine versus valsartan.",
  "guidance_fr": "Pour un patient traité par amlodipine (médicament sur ordonnance), toute supplémentation en vitamine D3 doit être discutée avec le médecin ou le pharmacien dans le cadre du traitement global, sans jamais modifier la posologie prescrite. En pratique, la vitamine D3 à dose nutritionnelle habituelle n'impose pas de précaution particulière, mais un avis médical s'impose en cas de fortes doses approchant ou dépassant la limite supérieure adulte EFSA (100 µg/j, soit 4 000 UI/j), de co-prescription de calcium, d'insuffisance rénale ou d'hypercalcémie. Contrairement aux diurétiques thiazidiques, l'amlodipine ne réduit pas l'excrétion urinaire du calcium. Un suivi tensionnel habituel reste pertinent lors de l'ajout de calcium + vitamine D.",
  "guidance_en": "Because amlodipine is a prescription medication, any vitamin D3 supplementation should be discussed with the prescribing physician or pharmacist; never adjust antihypertensive dosing independently. Standard nutritional vitamin D3 intakes generally raise no specific interaction concern with amlodipine, unlike thiazide diuretics which reduce urinary calcium excretion. However, medical review is advisable when taking high doses nearing or exceeding the adult EFSA upper intake level (100 µg/day or 4,000 IU/day), adding calcium supplements, or having renal impairment or hypercalcemia risk. Routine blood-pressure monitoring is reasonable when calcium plus vitamin D co-supplementation is started alongside a calcium channel blocker.",
  "pmids": [
    "35562420",
    "25775274",
    "24420547",
    "23307906",
    "18754003",
    "24301608",
    "23560469",
    "3615342"
  ],
  "refs": [
    {
      "label": "Sharifi et al. (2022) Hypertens Res — Ca+VitD RCT in HTN & CCB subgroup (PMID 35562420)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35562420/"
    },
    {
      "label": "Beveridge et al. (2015) JAMA Intern Med — VitD & BP IPD Meta-Analysis (PMID 25775274)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "Witham et al. (2014) Hypertension — High-Dose D3 in Resistant HTN RCT (PMID 24420547)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24420547/"
    },
    {
      "label": "Robien et al. (2013) Nutr Clin Pract — Drug-Vitamin D Systematic Review (PMID 23307906)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Schwartz (2009) Clin Pharmacol Ther — D3 & Atorvastatin/CYP3A4 Study (PMID 18754003)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "EFSA Journal (2023) — Tolerable Upper Intake Level for Vitamin D (100 µg/day)",
      "url": "https://www.efsa.europa.eu/en/efsajournal/pub/8145"
    }
  ]
}
```