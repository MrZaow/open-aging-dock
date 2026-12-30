<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_guanfacine | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Verdict & Clinical Classification
- **Classification**: `NEUTRAL` — **Severity `1` / 4** (no established clinical interaction in humans or regulatory labels).
- **Direct human evidence**: Zero randomized controlled trials, pharmacokinetic (PK) interaction studies, or validated case reports demonstrate a clinically meaningful interaction between cholecalciferol (vitamin D3) and guanfacine. Regulatory product information (EMA Intuniv EPAR / US FDA label) and standard interaction references do not list vitamin D3 as an interacting agent.
- **Clinical context**: Guanfacine is a **sensitive CYP3A4/5 substrate** commonly prescribed in ADHD (and hypertension), where vitamin D supplementation is frequently co-used. Both pharmacokinetic (VDR–CYP3A4 crosstalk) and pharmacodynamic (hemodynamic and hypercalcemia/renal safety) pathways were therefore audited.

### 1. Pharmacokinetic Assessment (CYP3A4 / Transporters / Renal)
- **Guanfacine disposition**: Guanfacine undergoes dual elimination—oxidation primarily via hepatic and intestinal **CYP3A4/5** to 3-hydroxy-guanfacine (followed by sulfation/glucuronidation), and **renal excretion** via glomerular filtration and active **OCT2** tubular secretion (~30% of urinary radioactivity excreted as unchanged parent drug). In a validated PBPK model (`PMID 29098603`), moderate CYP3A4 inhibitors increased guanfacine AUC by 1.98–2.31-fold (fluconazole/erythromycin), whereas moderate induction (efavirenz 400–600 mg/day) lowered AUC to 58–33% of baseline—supporting US labeling adjustments only for strong or moderate CYP3A4 modulators.
- **Vitamin D3 / calcitriol effect on CYP3A4**: The active hormone 1α,25(OH)₂D₃ activates the nuclear **vitamin D receptor (VDR)**, inducing *CYP3A4* mRNA and midazolam 1'-hydroxylation in 2D/3D human hepatocytes while leaving most other phase I/II enzymes and transporters largely unchanged (`PMID 35184385`).
- **Translational human probe data**:
  - A systematic review of 109 human drug–vitamin D reports (`PMID 23307906`) found mostly low-grade evidence and flagged CYP3A4 substrates for further study.
  - In patients on atorvastatin (`PMID 18754003`, n=16), vitamin D 800 IU/day for 6 weeks lowered atorvastatin and active metabolite levels (P < 0.001) while still enhancing LDL-C and total-cholesterol lowering.
  - In a 2-phase oral midazolam probe study (`PMID 35678297`), correcting suboptimal 25(OH)D (<30 ng/mL) with up to 16 weeks of daily cholecalciferol increased midazolam clearance in all 5 non-CKD controls (median +10.5 L/h, IQR 0.62–16.7 L/h), with no PK shift in patients with chronic kidney disease (n=14). This pattern suggests modest restoration of CYP3A4 activity from a deficient state rather than strong clinical induction.
- **Predicted clinical significance**: Dynamic PBPK modeling using human cryopreserved hepatocytes and HepaRG cells (`PMID 33572963`) concluded that CYP3A4 induction by calcitriol is **unlikely to be clinically significant under typical clinical conditions**. No absorption chelation or direct OCT2 competition between cholecalciferol and guanfacine is established.

### 2. Pharmacodynamic & Toxicity Assessment
- **Blood pressure & orthostasis**: Guanfacine reduces sympathetic outflow via central α₂A-adrenergic agonism (causing hypotension, bradycardia, orthostatic dizziness, and somnolence). An umbrella meta-analysis of 21 meta-analyses (`PMID 37612170`) found only marginal weighted mean blood pressure reductions with vitamin D supplementation (SBP −0.69 mm Hg, DBP −0.66 mm Hg), with non-significant standardized mean differences (P = 0.615 and P = 0.328)—clinically negligible relative to guanfacine's hemodynamic action.
- **No direct CNS overlap**: Standard vitamin D3 does not cause central sedation, bradycardia, or additive α₂-adrenergic effects.
- **High-dose toxicity edge case**: Unsupervised supraphysiologic vitamin D3 supplementation—particularly in replete individuals or those with reduced CYP24A1 activity—can cause **hypercalcemia** (`PMID 39337491`), impairing cardiac conduction and renal function (potentially affecting renal guanfacine clearance).

### 3. Physician / Pharmacist Discussion Framing
- No routine guanfacine dose change or administration separation is indicated when vitamin D3 stays within upper intake levels (EFSA 2023: 100 µg/day [4,000 IU] adults and ages 11–17, 50 µg/day [2,000 IU] ages 1–10; NIH ODS: 100 µg/day [4,000 IU] ages 9+).
- Because guanfacine is a prescription CYP3A4-sensitive drug, inform the prescriber or pharmacist of all supplements—especially when correcting severe deficiency, managing kidney disease, co-taking CYP3A4 modulators, or noticing altered symptom control, blood pressure, dizziness, or somnolence.

```json
{
  "id": "vitamin_d3_plus_guanfacine",
  "pair_a": "Vitamin D3",
  "pair_b": "Guanfacine",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Guanfacine",
  "name_en": "Vitamin D3 + Guanfacine",
  "subtitle_fr": "Aucune interaction clinique établie ; signal théorique CYP3A4 mineur via le récepteur VDR.",
  "subtitle_en": "No established clinical interaction; minor theoretical VDR-mediated CYP3A4 modulation signal.",
  "verdict_fr": "Neutre aux doses usuelles : aucune interaction clinique directe n'est documentée entre la vitamine D3 (cholécalciférol) et la guanfacine, ni dans les essais humains ni dans les résumés officiels (EMA/FDA). Un signal pharmacocinétique théorique mineur existe via l'activation du CYP3A4 par le récepteur VDR, mais la modélisation PBPK le juge peu pertinent en conditions cliniques courantes.",
  "verdict_en": "Neutral at standard intakes: no direct clinical interaction is documented between vitamin D3 (cholecalciferol) and guanfacine in human studies or official prescribing labels (EMA/FDA). A minor theoretical pharmacokinetic signal exists via VDR-mediated CYP3A4 induction, though PBPK modeling predicts low clinical relevance under typical conditions.",
  "mechanism_fr": "La guanfacine est un substrat sensible du CYP3A4/5 hépatique et intestinal (oxydation en 3-hydroxy-guanfacine puis sulfoconjugaison/glucuronidation), complétée par une élimination rénale (filtration glomérulaire et sécrétion tubulaire via OCT2). Le métabolite actif de la vitamine D3 (calcitriol, 1,25(OH)2D3) active le récepteur nucléaire VDR, ce qui augmente l'expression du CYP3A4 dans les hépatocytes humains 2D/3D et les modèles intestinaux, avec peu d'effet sur les autres enzymes ADME. Contrairement aux inducteurs puissants du CYP3A4, l'impact net aux apports usuels reste faible. Sur le plan pharmacodynamique, aucun mécanisme additif de sédation ou de bradycardie n'est établi ; seule une hypercalcémie par surdosage en vitamine D3 pourrait affecter le rythme cardiaque ou la fonction rénale.",
  "mechanism_en": "Guanfacine is a sensitive hepatic and intestinal CYP3A4/5 substrate (oxidized to 3-hydroxy-guanfacine then conjugated), alongside renal elimination via glomerular filtration and OCT2 tubular secretion. Active vitamin D3 (calcitriol, 1,25(OH)2D3) activates the nuclear vitamin D receptor (VDR), inducing CYP3A4 expression in 2D/3D human hepatocytes and intestinal models with minimal impact on other major ADME enzymes. Unlike strong CYP3A4 inducers, net clinical induction at standard vitamin D3 intakes appears low. Pharmacodynamically, no direct additive sedation or bradycardia pathway is established; only supraphysiologic vitamin D toxicity causing hypercalcemia could indirectly affect cardiac conduction or renal clearance.",
  "clinical_evidence_fr": "Aucun essai humain ni étude pharmacocinétique n'évalue directement vitamine D3 + guanfacine. La sensibilité de la guanfacine au CYP3A4 est bien établie (PBPK validé avec kétoconazole/rifampicine, PMID 29098603). Pour d'autres substrats CYP3A4, une revue systématique (109 rapports, PMID 23307906) note des preuves limitées. Deux petites études relèvent une baisse de l'atorvastatine sous 800 UI/j (n=16, PMID 18754003) et une hausse de la clairance du midazolam oral après correction d'une 25(OH)D suboptimale chez 5 témoins sans IRC (médiane +10,5 L/h ; inchangé en IRC, n=14, PMID 35678297). Toutefois, la modélisation PBPK dynamique conclut à une faible pertinence clinique de l'induction CYP3A4 par le calcitriol (PMID 33572963). L'effet tensionnel est négligeable (-0,69/-0,66 mmHg en WMD, SMD non significatif, PMID 37612170).",
  "clinical_evidence_en": "No human clinical trial or pharmacokinetic study directly evaluates vitamin D3 combined with guanfacine. Guanfacine's CYP3A4 sensitivity is well documented (PBPK model validated with ketoconazole/rifampicin, PMID 29098603). For other CYP3A4 substrates, a systematic review of 109 human reports (PMID 23307906) notes predominantly low-grade evidence. Two small studies observed lower atorvastatin exposure on 800 IU/day vitamin D (n=16, PMID 18754003) and higher oral midazolam clearance after correcting suboptimal 25(OH)D in 5 non-CKD controls (median +10.5 L/h; unchanged in CKD n=14, PMID 35678297). However, dynamic PBPK modeling predicts low clinical significance of CYP3A4 induction by calcitriol under usual conditions (PMID 33572963). Blood pressure effects are clinically negligible (WMD -0.69/-0.66 mmHg; non-significant SMD, PMID 37612170).",
  "guidance_fr": "Discutez systématiquement de toute supplémentation en vitamine D3 avec le médecin prescripteur ou le pharmacien lors d'un traitement par guanfacine. Aucun espacement ni ajustement posologique systématique n'est recommandé pour les apports d'entretien conformes aux limites de sécurité (EFSA 2023 : 100 µg/j adultes et 11–17 ans, 50 µg/j chez les 1–10 ans ; NIH ODS : 100 µg/j dès 9 ans). Évitez les fortes doses non encadrées exposant à l'hypercalcémie (PMID 39337491). En cas de correction d'une carence marquée, d'insuffisance rénale ou de symptômes inhabituels (perte d'efficacité, vertiges, somnolence, hypotension), revoyez avec le praticien le suivi clinique, tensionnel, calcique et rénal.",
  "guidance_en": "Always discuss vitamin D3 supplementation with the prescribing physician or pharmacist when taking guanfacine. Current evidence and official labels do not warrant routine dose adjustments or timing separation for maintenance intakes within upper limits (EFSA 2023: 100 mcg/day adults and ages 11–17, 50 mcg/day ages 1–10; NIH ODS: 100 mcg/day ages 9+). Avoid unsupervised high-dose regimens that risk hypercalcemia (PMID 39337491). When correcting severe deficiency, in chronic kidney disease, or if unexpected changes occur (reduced symptom control, dizziness, somnolence, or hypotension), clinical follow-up of treatment response, blood pressure, serum calcium, and renal function should be reviewed with the clinician.",
  "pmids": [
    "29098603",
    "35678297",
    "35184385",
    "33572963",
    "18754003",
    "23307906",
    "37612170",
    "39337491"
  ],
  "refs": [
    {
      "label": "EMA — Intuniv (guanfacine) EPAR & Product Information",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/intuniv"
    },
    {
      "label": "NIH ODS — Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    },
    {
      "label": "PubMed — Li et al. 2018 (Guanfacine PBPK & CYP3A4 DDIs)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29098603/"
    },
    {
      "label": "PubMed — Tuey et al. 2022 (Cholecalciferol & Oral Midazolam PK)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35678297/"
    },
    {
      "label": "PubMed — Chae et al. 2021 (Calcitriol CYP3A4 Induction PBPK)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33572963/"
    },
    {
      "label": "PubMed — Schwartz 2009 (Vitamin D & Atorvastatin PK Study)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    }
  ]
}
```