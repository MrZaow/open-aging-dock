<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_pioglitazone | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 (Cholecalciferol) + Pioglitazone

**Classification:** `NEUTRAL` | **Severity:** `1 / 4` (Low; no established conflict)
**Pair type:** OTC micronutrient × Rx thiazolidinedione (PPAR-gamma agonist)

### 1. Pharmacokinetics (CYP / Transporters / Absorption)
- **Pioglitazone metabolism:** Hepatically metabolized primarily via **CYP2C8** and secondarily **CYP3A4** (FDA ACTOS label). Strong CYP2C8 inhibitors (e.g., gemfibrozil) raise exposure ~3-fold and CYP2C8 inducers (e.g., rifampin) lower levels; urinary-ratio data show pioglitazone is not a strong CYP3A4 inducer.
- **Vitamin D3 interaction profile:** No clinically significant CYP2C8, CYP3A4, P-gp, or absorption/chelation interaction with cholecalciferol is identified in FDA labeling or human PK data.
- **Reciprocal 25(OH)D status:** Pioglitazone did **not** significantly alter serum 25(OH)D in a 16-week PCOS RCT (PMID 18285411, n=30) or a 6-RCT meta-analysis (PMID 31538886, n=749).

### 2. Pharmacodynamics & Human Clinical Evidence
- **Glycemic context (deficiency repletion, not pair-specific synergy):** In a 6-month Italian RCT in vitamin D-deficient T2DM adults (PMID 32795167; n=122 vitamin D3 vs n=117 placebo), vitamin D3 lowered HbA1c from 7.6% (60 mmol/mol) to 7.1% (54 mmol/mol) vs baseline and placebo (p < 0.05). End-of-study use of metformin (p=0.037), acarbose (p=0.048), and **pioglitazone (p=0.042)** fell vs baseline in the vitamin D3 arm, alongside lower insulin doses vs placebo. Concurrent reductions across classes reflect general metabolic effects of correcting deficiency rather than pioglitazone-specific synergy.
- **Skeletal safety & bone-health rationale:**
  - *Fractures:* In the IRIS trial (PMID 27935736; n=3,876 nondiabetic insulin-resistant adults post stroke/TIA, median 4.8 y), pioglitazone increased 5-year fracture risk (13.6% vs 8.8%; +4.9% absolute; HR 1.53, 95% CI 1.24–1.89) and serious low-energy nonpathological fractures (4.7% vs 3.1%; HR 1.47, 95% CI 1.03–2.09). A smaller 6-study T2DM meta-analysis (PMID 29683100; n=3,172) showed no significant rise (OR 1.18, 95% CI 0.82–1.71, p=0.38), highlighting cohort/duration heterogeneity.
  - *BMD & marrow adiposity:* PPAR-gamma activation shifts marrow progenitors toward adipocytes over osteoblasts. RCTs report lumbar spine BMD −3.5% at 18 mo in NASH (PMID 30073778, n=92, P=0.002; stable months 18–36), femoral neck marrow fat +4.1% vs −3.1% (p=0.007) with total hip BMD −1.4% vs +0.8% (p=0.03; rho=−0.56) at 12 mo (PMID 28735463, n=37 completers), and spine/femoral neck declines of −1.1%/−1.4% at 16 wk in PCOS (PMID 18285411). A 6-RCT meta-analysis confirmed lower whole-body, spine, and total hip BMD and PTH even at 30 mg/d (PMID 31538886).
  - *Direct combination bone study (critical appraisal):* A Chinese study in 251 type 2 diabetic nephropathy patients (PMID 28153916) reported higher BMD with vitamin D3 + pioglitazone vs monotherapy, but combined **250 IU/d cholecalciferol with 1,200 mg/d elemental calcium** (Caltrate D) and unexpectedly showed BMD gains on pioglitazone alone—confounding attribution and conflicting with RCT/meta-analytic consensus.
- **Renal calcium excretion:** A 4-way crossover RCT (PMID 21752899; n=16) found pioglitazone (45 mg/d, 6 wk) raised urinary calcium excretion by ~45% (GFR- and sodium-independent) while lowering PTH and ALP, with unchanged serum calcium/phosphate. Unsupervised vitamin D3 above the NIH FNB adult Tolerable Upper Intake Level (100 mcg / 4,000 IU/d) risks hypercalcemia/hypercalciuria.
- **Preclinical note:** A rat diabetes study (PMID 34468908) noted hepatic anti-inflammatory benefits of combined vitamin D + pioglitazone; this is preclinical only.

### 3. Clinical Guidance (Physician / Pharmacist Discussion Only)
No routine avoidance or dose separation is required at standard intakes. Discuss any vitamin D3 supplementation with the prescribing physician or pharmacist to: (1) review 25(OH)D status, calcium intake, and fracture risk (vitamin D alone does not replace comprehensive bone-health care per FDA labeling); (2) avoid unsupervised high-dose vitamin D3 exceeding population safety limits, especially given pioglitazone's calciuric effect; and (3) monitor blood glucose if deficiency is corrected. Standard pioglitazone label warnings (NYHA Class III–IV heart failure, edema, bladder cancer history/hematuria) remain independent.

```json
{
  "id": "vitamin_d3_plus_pioglitazone",
  "pair_a": "Vitamin D3",
  "pair_b": "Pioglitazone",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Pioglitazone",
  "name_en": "Vitamin D3 + Pioglitazone",
  "subtitle_fr": "Aucune interaction pharmacocinétique établie ; statut en vitamine D pertinent pour la santé osseuse sous pioglitazone, sans synergie factorielle démontrée chez l'humain.",
  "subtitle_en": "No established pharmacokinetic interaction; vitamin D sufficiency supports bone health during pioglitazone therapy, without proven pair-specific human synergy.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4). Aucune interaction pharmacocinétique significative ni contre-indication n'est établie entre la vitamine D3 (cholécalciférol) et la pioglitazone. Les données humaines ne démontrent pas de synergie spécifique entre les deux molécules, mais maintenir un statut suffisant en vitamine D est raisonnable compte tenu du risque osseux propre à la pioglitazone. En cas de carence, la correction vitaminique peut accompagner un meilleur équilibre glycémique sous divers antidiabétiques. Toute supplémentation, évaluation osseuse ou adaptation de la pioglitazone relève exclusivement d'une discussion avec le médecin ou le pharmacien.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4). No clinically significant pharmacokinetic interaction or contraindication is established between vitamin D3 (cholecalciferol) and pioglitazone. Human trials do not confirm a pair-specific factorial synergy, yet maintaining adequate vitamin D status is clinically sensible given pioglitazone's known bone-loss and fracture profile. Correcting vitamin D deficiency may modestly improve glycemic control across background antidiabetic regimens. Any supplementation, bone-health screening, or prescription medication adjustment should be discussed exclusively with a physician or pharmacist.",
  "mechanism_fr": "La pioglitazone (agoniste PPAR-gamma) est métabolisée principalement par le CYP2C8 et secondairement par le CYP3A4. Le cholécalciférol n'inhibe ni n'induit cliniquement ces voies et n'altère pas l'absorption de la pioglitazone. Inversement, les essais randomisés et méta-analyses montrent que la pioglitazone ne modifie pas significativement la 25(OH)D sérique. Sur le plan pharmacodynamique, la pioglitazone réduit la densité minérale osseuse (bascule ostéoblastes/adipocytes médullaires) et augmente la calciurie d'environ 45 % indépendamment du débit de filtration glomérulaire. La vitamine D3 soutient l'absorption intestinale du calcium et la minéralisation osseuse, sans compenser à elle seule la perte osseuse liée au PPAR-gamma. Les effets hépatiques anti-inflammatoires additifs observés chez le rat restent précliniques.",
  "mechanism_en": "Pioglitazone (a PPAR-gamma agonist) is metabolized primarily via CYP2C8 and secondarily by CYP3A4. Cholecalciferol does not clinically inhibit or induce these pathways or impair pioglitazone absorption. Conversely, human RCTs and meta-analyses indicate pioglitazone does not significantly alter serum 25(OH)D levels. Pharmacodynamically, pioglitazone lowers bone mineral density (shifting marrow progenitors toward adipogenesis over osteoblast formation) and raises urinary calcium excretion by ~45% independently of GFR. Vitamin D3 supports intestinal calcium absorption and bone mineralization but does not directly reverse PPAR-gamma-mediated skeletal loss. Additive hepatic anti-inflammatory effects seen in diabetic rats remain preclinical.",
  "clinical_evidence_fr": "Dans un essai randomisé italien de 6 mois chez des diabétiques de type 2 carencés (n=239 ; PMID 32795167), la vitamine D3 a abaissé l'HbA1c (7,6 % à 7,1 %, p < 0,05) avec une moindre utilisation de metformine (p=0,037), d'acarbose (p=0,048) et de pioglitazone (p=0,042), sans spécificité pour cette dernière. Sur l'os, l'essai IRIS (n=3 876 ; PMID 27935736) montre une hausse des fractures à 5 ans sous pioglitazone (13,6 % vs 8,8 % ; HR 1,53), et plusieurs ECR/méta-analyses confirment une baisse de DMO (PMID 30073778, 28735463, 18285411, 31538886) ainsi qu'une calciurie accrue (+45 %, PMID 21752899). L'étude combinée sur la néphropathie diabétique (n=251 ; PMID 28153916) rapportait un gain de DMO, mais confond la vitamine D3 (250 UI/j) avec 1 200 mg/j de calcium et contredit le consensus sur la pioglitazone seule.",
  "clinical_evidence_en": "In a 6-month Italian RCT in vitamin D-deficient T2DM patients (n=239; PMID 32795167), vitamin D3 lowered HbA1c (7.6% to 7.1%, p < 0.05) alongside reduced use of metformin (p=0.037), acarbose (p=0.048), and pioglitazone (p=0.042)—not specific to pioglitazone alone. For bone outcomes, the IRIS trial (n=3,876; PMID 27935736) showed higher 5-year fracture risk with pioglitazone (13.6% vs 8.8%; HR 1.53), while RCTs and meta-analyses confirm BMD loss (PMID 30073778, 28735463, 18285411, 31538886) and ~45% higher urinary calcium excretion (PMID 21752899). A diabetic nephropathy study (n=251; PMID 28153916) reported BMD gains with vitamin D plus pioglitazone but confounded low-dose D3 (250 IU/d) with 1,200 mg/d calcium and conflicted with broader pioglitazone BMD data.",
  "guidance_fr": "Aucun espacement de prise ni évitement systématique n'est requis aux apports nutritionnels standards. Avant d'ajouter ou d'augmenter la vitamine D3 sous pioglitazone, il convient d'en discuter avec le médecin prescripteur ou le pharmacien pour : 1) évaluer le statut en 25(OH)D, les apports calciques et le risque fracturaire (la vitamine D ne remplace pas la prévention globale des fractures recommandée par le RCP/notice) ; 2) éviter des doses élevées non surveillées dépassant la limite supérieure adulte de référence du NIH FNB (100 mcg / 4 000 UI/j), vu l'effet calciuriant de la pioglitazone et le risque d'hypercalcémie ; 3) surveiller la glycémie si une carence est corrigée. Les précautions propres à la pioglitazone (insuffisance cardiaque NYHA III-IV, œdèmes, cancer de vessie) restent inchangées.",
  "guidance_en": "No dose separation or routine avoidance is needed at standard nutritional intakes. Patients taking pioglitazone should discuss adding or escalating vitamin D3 with their prescribing physician or pharmacist to: (1) assess serum 25(OH)D, calcium intake, and fracture risk, since vitamin D alone does not replace comprehensive anti-fracture care noted in FDA labeling; (2) avoid unsupervised high doses exceeding the NIH FNB adult Tolerable Upper Intake Level (100 mcg / 4,000 IU/day), given hypercalcemia risks and pioglitazone's calciuric effect; and (3) monitor glycemic control if deficiency is corrected, so clinicians can adjust therapy if appropriate. Standard pioglitazone precautions (NYHA Class III–IV heart failure, edema, bladder cancer history) apply independently.",
  "pmids": [
    "32795167",
    "28153916",
    "30073778",
    "31538886",
    "27935736",
    "21752899",
    "18285411",
    "28735463"
  ],
  "refs": [
    {
      "label": "PubMed 32795167 — Vitamin D3 T2DM RCT (2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32795167/"
    },
    {
      "label": "PubMed 28153916 — Vitamin D + Pioglitazone T2DN Study (2017)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28153916/"
    },
    {
      "label": "PubMed 31538886 — Pioglitazone BMD & 25(OH)D Meta-Analysis (2019)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31538886/"
    },
    {
      "label": "PubMed 27935736 — IRIS Trial Fracture Safety Analysis (2017)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27935736/"
    },
    {
      "label": "FDA DailyMed — ACTOS (pioglitazone) Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=d2ddc491-88a9-4063-9150-443b4fa4330c"
    },
    {
      "label": "NIH ODS — Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```