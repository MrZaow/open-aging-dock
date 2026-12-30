<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_repaglinide | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Repaglinide

**Classification:** `NEUTRAL` (Severity: `1/4` — benign / low theoretical risk)  
**Interaction Class:** OTC micronutrient × Rx meglitinide insulin secretagogue  
**Direct Human Interaction Trials:** None identified in PubMed (`0` direct PK/PD studies pairing cholecalciferol/vitamin D3 with repaglinide).

### 1. Pharmacokinetic Assessment (CYP / Transporters / Absorption)
- **Repaglinide disposition:** Repaglinide undergoes active hepatic uptake primarily via **OATP1B1 (`SLCO1B1`)**, followed by oxidative metabolism via **CYP2C8** and **CYP3A4** plus glucuronidation/biliary excretion (Backman et al., 2016, PMID 26721703; Türk et al., 2019, PMID 31129789). Major clinical interactions occur with dual/potent CYP2C8 and OATP1B1 inhibitors such as gemfibrozil (contraindicated) and clopidogrel acyl-β-glucuronide.
- **Limited sensitivity to isolated CYP3A4 modulation:** In healthy-subject crossover trials (Hatorp et al., 2003, PMID 12817528), even potent CYP3A4 perpetrators produced modest overall shifts: ketoconazole increased repaglinide mean AUC0-∞ by **15%** (Cmax +7%), whereas rifampicin decreased AUC0-∞ by **31%** (Cmax −26%), with blood glucose profiles altered by **<8%** in both arms.
- **Vitamin D3 and VDR–CYP3A4 regulation:** Active 1,25(OH)2D3 signals through the vitamin D receptor (VDR) to upregulate intestinal and hepatic **CYP3A4** transcription, linked to seasonal variability in oral drug clearance (Lindh et al., 2012, PMID 22903070; Wang et al., 2013, PMID 22985909). Two small human studies illustrate modest CYP3A4 substrate effects:
  - **Schwartz (2009, PMID 18754003, n=16):** Vitamin D 800 IU/day for 6 weeks raised 25(OH)D (P < 0.0001) without elevating 1,25(OH)2D and lowered atorvastatin and active metabolite concentrations (P < 0.001), yet LDL-C (97 ± 28 vs. 83 ± 30 mg/dL) and total cholesterol (169 ± 35 vs. 157 ± 37 mg/dL; P < 0.005) still fell.
  - **Tuey et al. (2022, PMID 35678297, n=14 CKD, n=5 controls):** Up to 16 weeks of cholecalciferol repletion in vitamin D–insufficient adults (<30 ng/mL) increased oral midazolam (2 mg) clearance in all 5 controls (median +10.5 L/h, IQR 0.62–16.7 L/h), with no pharmacokinetic change in CKD patients.
- **Other pathways:** No human clinical evidence shows vitamin D3 inhibits or strongly induces CYP2C8 or OATP1B1, nor is there chelation or absorption interference between fat-soluble cholecalciferol and pre-prandial repaglinide.
- **PK conclusion:** Theoretical VDR-mediated CYP3A4 upregulation is unlikely to produce a clinically significant loss of repaglinide exposure at standard OTC vitamin D3 intakes, particularly given dual CYP2C8/CYP3A4 clearance.

### 2. Pharmacodynamic Assessment (Glycemia & Safety)
- **Mechanism:** Repaglinide closes pancreatic β-cell ATP-sensitive K+ channels to trigger prandial insulin release (inherent hypoglycemia risk if meals are skipped or clearance is impaired). Vitamin D3 acts via VDR in β-cells and insulin-sensitive tissues.
- **Clinical glycemic context:** In an updated meta-analysis of **39 RCTs** (n=2,982 adults with type 2 diabetes; Chen et al., 2024, PMID 39355942), vitamin D supplementation modestly reduced **HbA1c (−0.30%, 95% CI −0.43 to −0.18)**, **FBG (−0.49 mmol/L, 95% CI −0.69 to −0.28)**, **HOMA-IR (−0.39, 95% CI −0.64 to −0.14)**, and **fasting insulin (−1.31 μIU/mL, 95% CI −2.06 to −0.56)**. Effects were most notable with short-term higher-dose regimens in vitamin D–deficient, overweight, or HbA1c ≥ 8% subgroups.
- **Net risk-benefit:** This nutritional correction does **not** establish a direct synergistic drug–supplement interaction with repaglinide specifically, nor does it demonstrate excess clinical hypoglycemia. However, because correcting deficiency can slightly shift glycemic trends downward—opposite in direction to any mild theoretical CYP3A4 induction—routine blood glucose monitoring is sensible when initiating or modifying high-dose vitamin D repletion.

### 3. Clinical Guidance & Evidence Gaps
- **Evidence limits:** No human RCT or crossover PK study directly tests vitamin D3 + repaglinide; extrapolation relies on midazolam/atorvastatin CYP3A4 studies, repaglinide CYP2C8/CYP3A4/OATP1B1 literature, and general T2D glycemic meta-analyses.
- **Practical framing:** Standard-dose vitamin D3 is generally considered compatible with repaglinide. Patients should **discuss any vitamin D supplementation (especially high-dose repletion) and any repaglinide adjustments exclusively with their prescribing physician or pharmacist**, maintain usual blood glucose monitoring, and review renal status and concomitant CYP2C8/OATP1B1 inhibitors (e.g., gemfibrozil, clopidogrel) with their care team.

```json
{
  "id": "vitamin_d3_plus_repaglinide",
  "pair_a": "Vitamin D3",
  "pair_b": "Repaglinide",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Répaglinide",
  "name_en": "Vitamin D3 + Repaglinide",
  "subtitle_fr": "Aucune interaction clinique directe démontrée ; modulation théorique mineure du CYP3A4 et léger effet glycémique en cas de carence",
  "subtitle_en": "No direct clinical interaction established; minor theoretical CYP3A4 modulation and modest glycemic effect in deficiency",
  "verdict_fr": "Aucune étude clinique directe n'a évalué l'association vitamine D3 (cholécalciférol) + répaglinide. Les données pharmacologiques disponibles n'indiquent pas d'interaction cliniquement significative aux apports usuels sans ordonnance : le répaglinide dépend de plusieurs voies d'élimination (OATP1B1, CYP2C8, CYP3A4), ce qui limite l'impact d'une éventuelle induction modeste du CYP3A4 médiée par le récepteur de la vitamine D (VDR). En parallèle, la correction d'une carence en vitamine D peut améliorer modestement l'équilibre glycémique dans le diabète de type 2. L'association apparaît globalement compatible, avec un suivi glycémique habituel à discuter avec le médecin ou le pharmacien en cas de supplémentation à forte dose.",
  "verdict_en": "No direct human clinical study has evaluated the combination of vitamin D3 (cholecalciferol) and repaglinide. Available pharmacological evidence does not indicate a clinically significant interaction at standard over-the-counter intakes: repaglinide relies on multiple clearance pathways (OATP1B1, CYP2C8, and CYP3A4), buffering against modest theoretical CYP3A4 induction mediated by the vitamin D receptor (VDR). Conversely, correcting vitamin D deficiency may modestly improve glycemic control in type 2 diabetes. Overall, the pairing appears compatible, with routine blood glucose monitoring to be discussed with the prescribing physician or pharmacist when initiating higher-dose repletion.",
  "mechanism_fr": "Le répaglinide est capté par le foie via OATP1B1 (SLCO1B1), puis métabolisé par CYP2C8 et CYP3A4 (et par glucuronoconjugaison). La vitamine D3 active (1,25(OH)2D3) se lie au récepteur nucléaire VDR, capable d'induire la transcription intestinale et hépatique du CYP3A4. Cependant, le répaglinide n'est que partiellement dépendant du CYP3A4 : aucune donnée humaine ne montre d'inhibition ou d'induction notable de CYP2C8 ou d'OATP1B1 par la vitamine D3, ni d'interférence d'absorption ou de chélation. Sur le plan pharmacodynamique, la vitamine D3 peut soutenir la sensibilité à l'insuline et la fonction bêta-pancréatique chez les sujets carencés, tandis que le répaglinide stimule la sécrétion prandiale d'insuline (risque d'hypoglycémie inhérent au médicament).",
  "mechanism_en": "Repaglinide undergoes hepatic uptake via OATP1B1 (SLCO1B1) followed by oxidation via CYP2C8 and CYP3A4 (plus glucuronidation). Active vitamin D3 (1,25(OH)2D3) binds the nuclear VDR, which can upregulate intestinal and hepatic CYP3A4 transcription. However, repaglinide depends only partially on CYP3A4: no human data indicate meaningful CYP2C8 or OATP1B1 inhibition/induction by vitamin D3, nor any absorption interference or chelation. Pharmacodynamically, vitamin D3 may support insulin sensitivity and pancreatic beta-cell function in deficient individuals, whereas repaglinide drives prandial insulin secretion (with inherent drug-related hypoglycemia risk).",
  "clinical_evidence_fr": "Aucun essai PK/PD direct vitamine D3 + répaglinide n'est recensé sur PubMed. Chez le sujet sain, même des modulateurs puissants du CYP3A4 modifient peu la pharmacodynamie du répaglinide : kétoconazole (+15 % AUC, +7 % Cmax) et rifampicine (−31 % AUC, −26 % Cmax), avec moins de 8 % de variation glycémique (Hatorp 2003, PMID 12817528). Pour la vitamine D3, de petites études humaines suggèrent une modulation du CYP3A4 : baisse des taux d'atorvastatine sous 800 UI/j × 6 sem (n=16, Schwartz 2009, PMID 18754003) et hausse de la clairance du midazolam oral (+10,5 L/h médians) chez 5 témoins sains mais pas chez 14 patients MRC (Tuey 2022, PMID 35678297). Une méta-analyse de 39 ECR (n=2 982 DT2, Chen 2024, PMID 39355942) rapporte une baisse modeste de l'HbA1c (−0,30 %), de la glycémie à jeun (−0,49 mmol/L) et de l'HOMA-IR (−0,39), surtout en cas de carence initiale.",
  "clinical_evidence_en": "No direct PK/PD trial pairing vitamin D3 with repaglinide exists in PubMed. In healthy volunteers, even potent CYP3A4 perpetrators caused modest pharmacodynamic shifts with repaglinide: ketoconazole (+15% AUC, +7% Cmax) and rifampicin (−31% AUC, −26% Cmax), altering blood glucose profiles by under 8% (Hatorp 2003, PMID 12817528). For vitamin D3, small human studies indicate CYP3A4 modulation: lower atorvastatin levels with 800 IU/day for 6 weeks (n=16, Schwartz 2009, PMID 18754003) and higher oral midazolam clearance (+10.5 L/h median) in 5 healthy controls but not 14 CKD patients (Tuey 2022, PMID 35678297). A meta-analysis of 39 RCTs (n=2,982 T2D, Chen 2024, PMID 39355942) found modest reductions in HbA1c (−0.30%), fasting glucose (−0.49 mmol/L), and HOMA-IR (−0.39), strongest with baseline deficiency.",
  "guidance_fr": "Avant de débuter, d'arrêter ou de modifier une supplémentation en vitamine D3 (notamment une recharge à forte dose) sous répaglinide, demandez l'avis de votre médecin prescripteur ou de votre pharmacien ; n'ajustez jamais seul la posologie d'un antidiabétique. Maintenez la surveillance glycémique habituelle lors d'un changement de statut vitaminique D afin de détecter toute variation glycémique (hypo- ou hyperglycémie), en particulier si un repas est sauté ou en cas d'insuffisance rénale chronique. Parlez également à votre équipe soignante des médicaments fortement impliqués dans les voies CYP2C8/OATP1B1 (ex. gemfibrozil, clopidogrel).",
  "guidance_en": "Before starting, stopping, or changing vitamin D3 supplementation (especially high-dose repletion) while taking repaglinide, consult your prescribing physician or pharmacist; never adjust prescription diabetes dosing on your own. Continue routine blood glucose monitoring during any major change in vitamin D status to detect unexpected glucose shifts (hypoglycemia or hyperglycemia), particularly if meals are skipped or chronic kidney disease is present. Also review concomitant medications that strongly affect CYP2C8 or OATP1B1 pathways (e.g., gemfibrozil, clopidogrel) with your clinician or pharmacist.",
  "pmids": [
    "39355942",
    "18754003",
    "35678297",
    "12817528",
    "22985909",
    "22903070",
    "26721703",
    "31129789"
  ],
  "refs": [
    {
      "label": "Chen et al. (2024) Vitamin D & glycemic control in T2D meta-analysis (39 RCTs) — PubMed 39355942",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39355942/"
    },
    {
      "label": "Schwartz (2009) Vitamin D supplementation & atorvastatin (CYP3A4) — PubMed 18754003",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Tuey et al. (2022) Cholecalciferol repletion & oral midazolam PK — PubMed 35678297",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35678297/"
    },
    {
      "label": "Hatorp et al. (2003) CYP3A4 perpetrators & repaglinide PK/PD — PubMed 12817528",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12817528/"
    },
    {
      "label": "Backman et al. (2016) CYP2C8 drug metabolism & interactions review — PubMed 26721703",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26721703/"
    },
    {
      "label": "DailyMed — Repaglinide Tablet Prescribing Information (FDA SPL)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7f3118ce-fcbb-4f8b-b1ba-d8cd95e5b665"
    }
  ]
}
```