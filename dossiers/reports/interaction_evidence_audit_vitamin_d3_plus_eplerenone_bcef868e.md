<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_eplerenone | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Evidence Audit: Vitamin D3 + Eplerenone

**Overall Classification:** `CAUTION` (Severity **2 / 4** — Mild-to-moderate conditional caution; monitoring and physician/pharmacist review recommended).

### 1. Direct Evidence & Regulatory Baseline
- No dedicated human pharmacokinetic drug–drug interaction (DDI) trial or adverse-event study has directly tested cholecalciferol (vitamin D3) coadministered with eplerenone.
- Standard drug interaction monographs and FDA prescribing context for eplerenone list **no direct contraindication** with cholecalciferol; strong CYP3A4 inhibitors (e.g., ketoconazole) and potassium-elevating agents represent the principal labeled hazards.
- In the **EPATH** randomized placebo-controlled trial (PMID **27065001**, primary hyperparathyroidism with baseline 25(OH)D ≥ 20 ng/mL and eGFR > 50 mL/min/1.73 m², n=97 completers), 8 weeks of eplerenone 25–50 mg/day had no effect on intact PTH (treatment effect 1.0, 95% CI 0.9–1.1, P=0.777), lowered 24-hour ambulatory SBP/DBP (−6.3/−3.7 mmHg, P<0.001), and was well tolerated.

### 2. Pharmacokinetic Assessment (CYP3A4 Pathway)
- **Eplerenone clearance:** Eplerenone undergoes 6β- and 21-hydroxylation catalyzed primarily by human **CYP3A4**, with minimal CYP3A5 contribution; CYP3A-selective inhibitors block 83–95% of metabolism in human liver microsomes (PMID **12433801**). In vivo human eplerenone AUC increases markedly with strong/moderate CYP3A4 inhibitors—ketoconazole **5.39-fold**, erythromycin **2.87-fold**, fluconazole **2.24-fold**, saquinavir **2.07-fold**, and verapamil **1.98-fold**—while eplerenone itself did not significantly alter metabolism of 10 comparator drugs (PMID **15204695**).
- **Vitamin D3 modulation of CYP3A4:** Cholecalciferol is not a clinically relevant CYP3A4 inhibitor, so it is **not** expected to cause a ketoconazole-like eplerenone surge or acute PK-driven hyperkalemia. Conversely, VDR activation by 1,25(OH)2D3 can modestly **induce intestinal CYP3A4**. In atorvastatin-treated patients (n=16), 800 IU/day vitamin D for 6 weeks lowered atorvastatin and active metabolite concentrations (P<0.001) while still reducing LDL-C (97±28 vs 83±30 mg/dL) and total cholesterol (169±35 vs 157±37 mg/dL, P<0.005) (PMID **18754003**). In a 2-phase oral midazolam PK study (PMID **35678297**), cholecalciferol repletion increased midazolam clearance in all non-CKD controls (n=5, median +10.5 L/h, IQR 0.62–16.7), whereas no PK shift occurred in CKD patients (n=14).
- **Net PK verdict:** A minor, clinically unquantified lowering of oral eplerenone exposure via CYP3A4 induction is theoretically plausible in non-CKD adults, but remains unverified directly.

### 3. Pharmacodynamic & Outcome Evidence (Electrolytes, Renal Function, RAAS)
- **Electrolyte/renal overlap:** Eplerenone's principal safety risk is **hyperkalemia**, especially in impaired renal function, diabetes, or concurrent RAAS blockade. Vitamin D3 does not directly retain potassium; however, excessive supplementation increases intestinal calcium absorption and can induce **hypercalcemia** or calcium-mediated renal dysfunction, indirectly impairing renal potassium excretion.
- **EVITA RCT (Advanced Heart Failure, n=400, 3 years):** Daily 4,000 IU vitamin D3 did **not** lower all-cause mortality versus placebo (19.6% vs 17.9%, HR 1.09, 95% CI 0.69–1.71, P=0.726). Hypercalcemia occurred in **6.2% vs 3.1%** (P=0.192), and **mechanical circulatory support (MCS) implants were significantly higher** with vitamin D (15.4% vs 9.0%, HR 1.96, 95% CI 1.04–3.66, P=0.031) (PMID **28498942**). The authors cautioned against long-term moderately high daily vitamin D doses in advanced HF.
- **No proven RAAS synergy:** In EVITA's prespecified RAAS substudy (n=165; almost all on beta-blockers, RAAS inhibitors, and diuretics), 4,000 IU/day raised 1,25(OH)2D (+18.3 pmol/L, P<0.001) without altering renin (+312 mIU/L, P=0.298) or aldosterone (−0.19 ng/L, P=0.938) (PMID **30057603**). In the Styrian Vitamin D Hypertension Trial (n=188 completers, 2,800 IU/day × 8 weeks), 24-hour SBP was unchanged (−0.4 mmHg, P=0.712) and triglycerides increased (+17 mg/dL, P=0.013) (PMID **25801871**).

### 4. Clinical Safety Framing (Physician/Pharmacist Discussion Only)
- Because eplerenone is a prescription agent for heart failure, post-MI LV dysfunction, or hypertension, any vitamin D3 supplementation—particularly chronic higher-dose regimens—should be discussed with the prescribing physician or pharmacist rather than self-adjusted.
- Discuss targeted supplementation for confirmed deficiency vs. prolonged empiric high doses (especially in advanced HF), whether periodic **K+, calcium, creatinine/eGFR, and 25(OH)D** monitoring is warranted, and avoid OTC combination supplements containing potassium or potassium-based salt substitutes.
- Prompt medical evaluation is warranted for symptoms compatible with hyperkalemia or hypercalcemia (muscle weakness, palpitations, nausea, polyuria, or excessive thirst).

### 5. Verified PubMed Citations
- PMIDs verified live via NCBI PubMed `esummary.fcgi` and `efetch.fcgi`: `28498942`, `30057603`, `25801871`, `27065001`, `12433801`, `15204695`, `18754003`, `35678297`.

```json
{
  "id": "vitamin_d3_plus_eplerenone",
  "pair_a": "Vitamin D3",
  "pair_b": "Eplerenone",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Éplérénone",
  "name_en": "Vitamin D3 + Eplerenone",
  "subtitle_fr": "Aucune contre-indication directe établie, mais surveillance électrolytique, rénale et CYP3A4 prudente (en particulier à forte dose ou en insuffisance cardiaque).",
  "subtitle_en": "No established direct contraindication, but prudent electrolyte, renal, and CYP3A4 monitoring is warranted (especially at high doses or in heart failure).",
  "verdict_fr": "Prudence modérée (niveau 2/4) : aucune interaction pharmacocinétique directe ni contre-indication n'est documentée entre le cholécalciférol et l'éplérénone chez l'humain. Toutefois, l'éplérénone est métabolisée quasi exclusivement par le CYP3A4, enzyme potentiellement induite par l'activation du récepteur VDR par la vitamine D, sans étude directe confirmant l'absence d'effet. Surtout, dans l'essai EVITA mené dans l'insuffisance cardiaque avancée, 4 000 UI/j de vitamine D pendant 3 ans n'ont apporté aucun bénéfice sur la mortalité tout en augmentant les implantations d'assistance circulatoire mécanique. Tout ajout de vitamine D3 sous éplérénone relève d'une discussion préalable avec le médecin ou le pharmacien.",
  "verdict_en": "Moderate caution (severity 2/4): no direct pharmacokinetic interaction or contraindication is documented between cholecalciferol and eplerenone in humans. However, eplerenone relies almost exclusively on CYP3A4 for clearance, and vitamin D receptor activation can modestly induce CYP3A4 in humans without direct eplerenone testing. More importantly, in the EVITA trial of advanced heart failure, 4,000 IU/day vitamin D for 3 years gave no mortality benefit while significantly increasing mechanical circulatory support implants. Adding vitamin D3 alongside eplerenone should always be reviewed with the prescribing physician or pharmacist.",
  "mechanism_fr": "Deux axes mécanistiques justifient une vigilance mesurée. Sur le plan pharmacocinétique, l'éplérénone subit une 6β- et 21-hydroxylation dominée par le CYP3A4 (inhibée à 83-95 % par des inhibiteurs sélectifs in vitro ; AUC multipliée par 5,39 avec le kétoconazole). Or, le calcitriol active le récepteur VDR, ce qui peut induire légèrement le CYP3A4 intestinal : chez des sujets traités par atorvastatine ou chez des témoins sains recevant du midazolam, la vitamine D a réduit les concentrations ou accru la clairance, un effet théorique mais non testé avec l'éplérénone. Sur le plan pharmacodynamique, l'éplérénone favorise l'hyperkaliémie ; la vitamine D3 n'élève pas directement le potassium, mais un excès expose à l'hypercalcémie et à une atteinte rénale susceptible d'entraver indirectement l'excrétion du potassium.",
  "mechanism_en": "Two mechanisms justify measured caution. Pharmacokinetically, eplerenone undergoes 6β- and 21-hydroxylation driven primarily by CYP3A4 (83-95% blocked by selective inhibitors in human microsomes; AUC increased 5.39-fold by ketoconazole). Because calcitriol activates VDR and can mildly induce intestinal CYP3A4, vitamin D supplementation lowered atorvastatin concentrations and raised oral midazolam clearance in non-CKD controls—a plausible but untested lowering effect on eplerenone exposure. Pharmacodynamically, eplerenone causes potassium retention and hyperkalemia risk; vitamin D3 does not directly retain potassium, but excess intake can drive hypercalcemia and renal stress that secondarily impair potassium excretion.",
  "clinical_evidence_fr": "Aucun essai humain n'a testé directement une interaction pharmacocinétique vitamine D3 × éplérénone. Dans l'essai EPATH (hyperparathyroïdie primaire, 25(OH)D ≥ 20 ng/mL, n=97 analysés), l'éplérénone 25-50 mg/j pendant 8 semaines n'a pas modifié la PTH (p=0,777) et a été bien tolérée tout en abaissant la pression artérielle ambulatoire. Dans l'essai EVITA (insuffisance cardiaque avancée, n=400, 3 ans, 4 000 UI/j), la mortalité n'a pas différé (HR 1,09 ; p=0,726), l'hypercalcémie a atteint 6,2 % vs 3,1 % (p=0,192) et les assistances circulatoires mécaniques ont presque doublé (15,4 % vs 9,0 % ; HR 1,96 ; p=0,031), sans baisse globale (rénine p=0,298 ; aldostérone p=0,938 ; n=165). L'essai Styrian (2 800 UI/j, 8 semaines, n=188) n'a pas abaissé la pression artérielle des 24 h (−0,4 mmHg ; p=0,712).",
  "clinical_evidence_en": "No human trial has directly evaluated a pharmacokinetic vitamin D3–eplerenone interaction. In EPATH (primary hyperparathyroidism, baseline 25(OH)D ≥ 20 ng/mL, n=97 completers), 8 weeks of eplerenone 25-50 mg/day did not alter iPTH (P=0.777) and was well tolerated while lowering ambulatory blood pressure. In EVITA (advanced heart failure, n=400, 3 years, 4,000 IU/day), all-cause mortality was unchanged (HR 1.09, P=0.726), hypercalcemia occurred in 6.2% vs 3.1% (P=0.192), and mechanical circulatory support implants nearly doubled (15.4% vs 9.0%; HR 1.96, P=0.031); a prespecified substudy (n=165) showed no overall change in renin (P=0.298) or aldosterone (P=0.938). In the Styrian trial (2,800 IU/day, 8 weeks, n=188), 24-hour systolic blood pressure did not fall (−0.4 mmHg, P=0.712).",
  "guidance_fr": "Ne pas initier, augmenter ou arrêter la vitamine D3 ni l'éplérénone sans avis du médecin prescripteur ou du pharmacien. Discuter de l'indication réelle d'une supplémentation (correction d'une carence biologique confirmée plutôt qu'une prise prolongée à forte dose, non soutenue en insuffisance cardiaque avancée). Lors de la co-prescription, demander au clinicien si un suivi biologique périodique est pertinent : kaliémie (K+), calcémie, créatininémie/DFGe et statut en 25(OH)D, avec une vigilance accrue en cas de maladie rénale chronique, de diabète ou de co-traitements bloquant le SRAA. Éviter les compléments combinés contenant du potassium ou des substituts de sel riches en potassium sous éplérénone, et consulter rapidement en cas de signes compatibles avec une hyperkaliémie ou une hypercalcémie (faiblesse, palpitations, nausées, soif excessive).",
  "guidance_en": "Do not start, escalate, or stop vitamin D3 or eplerenone without consulting the prescribing physician or pharmacist. Discuss whether supplementation addresses confirmed deficiency rather than unmonitored long-term high doses, which showed no benefit and safety concerns in advanced heart failure. Ask the clinician whether periodic lab monitoring—serum potassium (K+), calcium, creatinine/eGFR, and 25(OH)D—is appropriate, particularly with chronic kidney disease, diabetes, or concurrent RAAS blockers. Avoid OTC combination products containing potassium or potassium-based salt substitutes while taking eplerenone, and seek prompt medical assessment for symptoms suggestive of hyperkalemia or hypercalcemia (muscle weakness, palpitations, nausea, or excessive thirst).",
  "pmids": [
    "28498942",
    "30057603",
    "25801871",
    "27065001",
    "12433801",
    "15204695",
    "18754003",
    "35678297"
  ],
  "refs": [
    {
      "label": "EVITA RCT: Vitamin D 4000 IU/d in heart failure (Eur Heart J 2017)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28498942/"
    },
    {
      "label": "EVITA RAAS substudy: renin & aldosterone (Int J Endocrinol 2018)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30057603/"
    },
    {
      "label": "Styrian Vitamin D Hypertension RCT (Hypertension 2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25801871/"
    },
    {
      "label": "EPATH RCT: eplerenone & PTH (J Hypertens 2016)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27065001/"
    },
    {
      "label": "Eplerenone in vivo CYP3A4 DDI predictions (Xenobiotica 2004)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15204695/"
    },
    {
      "label": "Vitamin D + oral midazolam CYP3A4 PK in CKD (J Clin Pharmacol 2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35678297/"
    }
  ]
}
```