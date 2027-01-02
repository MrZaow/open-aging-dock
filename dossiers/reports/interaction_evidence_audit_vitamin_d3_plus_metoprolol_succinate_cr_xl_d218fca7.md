<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_metoprolol_succinate_cr_xl | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Metoprolol succinate (CR/XL)

### Verdict: NEUTRAL (Severity 1/4)
No direct clinical trial, case series, or regulatory interaction listing demonstrates a clinically meaningful pharmacokinetic (PK) or adverse pharmacodynamic (PD) interaction between over-the-counter cholecalciferol (vitamin D3) and prescription extended-release metoprolol succinate (CR/XL) at standard nutritional intakes.

### 1. Pharmacokinetic Evaluation
- **Metabolic pathways (CYP2D6 vs. CYP3A4):** Metoprolol is cleared predominantly by hepatic CYP2D6. In a meta-analysis of single-dose immediate-release metoprolol studies (Blake et al., 2013; n=264; PMID 23665868), AUC differed 4.9-fold between extensive and poor metabolizers and 13-fold between ultrarapid and poor metabolizers (all P<0.001). Cholecalciferol is hydroxylated via CYP2R1/CYP27A1 and CYP27B1 and is not a known CYP2D6 substrate, inhibitor, or inducer.
- **Minor CYP3A4 consideration:** Vitamin D supplementation (800 IU/day for 6 weeks) reduced concentrations of atorvastatin (a CYP3A4 substrate) and its active metabolites in 16 patients while still lowering LDL-C and total cholesterol (Schwartz, 2009; PMID 18754003). Even if modest vitamin D-mediated CYP3A4 modulation occurs in humans, metoprolol's minor reliance on CYP3A4 makes clinically significant exposure loss unlikely.
- **Absorption, transporters, and CR/XL formulation:** Fat-soluble cholecalciferol does not chelate metoprolol succinate or disrupt controlled-release succinate matrix/pellet delivery. No clinically relevant P-gp or UGT interaction is established for this pair.

### 2. Pharmacodynamic & Clinical Evidence
- **No proven antihypertensive synergy:** In the landmark individual-patient-data (IPD) meta-analysis by Beveridge et al. (2015; 46 RCTs, n=4,541; 27 IPD trials, n=3,092; PMID 25775274), vitamin D supplementation had no effect on office SBP (0.0 mm Hg; 95% CI -0.8 to 0.8) or DBP (-0.1 mm Hg; 95% CI -0.6 to 0.5). An umbrella review of 21 meta-analyses (Meng et al., 2023; PMID 37612170) reported statistically significant but clinically trivial WMD reductions (SBP -0.69 mm Hg, DBP -0.66 mm Hg; SMD analyses non-significant), whereas Serra et al. (2024; 14 RCTs, 11 pooled; PMID 38164948) observed modest SBP lowering specifically in hypertensive adults with hypovitaminosis D across heterogeneous subgroups (age >60, >400,000 IU cumulative, >8 weeks, weekly dosing, Asian cohorts).
- **Hard cardiovascular outcomes:** The VITAL trial (Manson et al., 2019; n=25,871; cholecalciferol 2,000 IU/day, median 5.3 years; PMID 30415629) found no reduction in major cardiovascular events (HR 0.97; 95% CI 0.85–1.12; P=0.69) and no excess hypercalcemia.
- **Heart failure context (not drug-specific synergy):** In deficient chronic HF/LVSD patients receiving contemporary optimal medical therapy, VINDICATE (Witte et al., 2016; n=229; 4,000 IU/day for 1 year; PMID 27058906) showed no improvement in 6-minute walk distance (primary endpoint) but improved secondary LVEF (+6.07%; 95% CI 3.20–8.95; P<0.0001) and reverse LV remodeling. A smaller trial (Mghaieth et al., 2025; n=80 HFrEF; two 200,000 IU doses; PMID 40390992) reported lower plasma renin at 1 month without clinical or echocardiographic changes. Neither trial establishes a direct synergy specific to metoprolol succinate.

### 3. Safety & Clinical Guidance Framing
- Standard framing applies strictly for **physician or pharmacist discussion** regarding any Rx regimen.
- Adult tolerable upper intake level (NIH FNB / EFSA): **100 mcg (4,000 IU)/day** from all sources unless medically monitored; supratherapeutic chronic dosing carries hypercalciuria/hypercalcemia risk.
- Co-medication check matters more than this pair itself (e.g., thiazide diuretics with vitamin D elevate hypercalcemia risk; potent CYP2D6 inhibitors strongly elevate metoprolol exposure; CYP3A4 statins may show altered exposure with vitamin D).
- Never adjust or discontinue metoprolol succinate without prescriber supervision.

```json
{
  "id": "vitamin_d3_plus_metoprolol_succinate_cr_xl",
  "pair_a": "Vitamin D3",
  "pair_b": "Metoprolol succinate (CR/XL)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Métoprolol succinate (LP/CR/XL)",
  "name_en": "Vitamin D3 + Metoprolol succinate (CR/XL)",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou clinique significative établie aux apports usuels",
  "subtitle_en": "No established pharmacokinetic or clinically significant interaction at standard intakes",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4). Aucun essai clinique ni monographie officielle n'identifie d'interaction pharmacocinétique ou pharmacodynamique cliniquement pertinente entre le cholécalciférol (vitamine D3) et le métoprolol succinate à libération prolongée aux apports nutritionnels standards. La vitamine D3 ne constitue pas une synergie antihypertensive démontrée et ne remplace pas un bêtabloquant prescrit. Toute supplémentation doit être discutée avec un médecin ou un pharmacien.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4). No clinical trial or official labeling identifies a clinically meaningful pharmacokinetic or pharmacodynamic interaction between cholecalciferol (vitamin D3) and extended-release metoprolol succinate at standard nutritional intakes. Vitamin D3 does not have established antihypertensive synergy and does not substitute for a prescribed beta-blocker. Any supplementation should be discussed with a physician or pharmacist.",
  "mechanism_fr": "Le métoprolol est principalement éliminé par voie hépatique via le CYP2D6 (méta-analyse Blake 2013 : ASC 4,9 fois plus élevée chez les métaboliseurs lents vs extensifs). La vitamine D3 est hydroxylée par CYP2R1/CYP27A1 puis CYP27B1 et n'est ni substrat ni inhibiteur ou inducteur connu du CYP2D6. Une interaction modérée liée à la vitamine D sur l'atorvastatine (substrat du CYP3A4) a été observée (Schwartz 2009), suggérant une possible modulation mineure du CYP3A4, mais le métoprolol dépend très majoritairement du CYP2D6, rendant un impact clinique peu plausible. Aucune chélation digestive ni altération de la matrice LP/CR/XL n'est attendue. Sur le plan pharmacodynamique, seul un surdosage chronique provoquant une hypercalcémie sévère pourrait perturber la conduction ou la tonicité vasculaire.",
  "mechanism_en": "Metoprolol is primarily cleared hepatically by CYP2D6 (Blake 2013 meta-analysis: 4.9-fold higher AUC in poor vs extensive metabolizers). Vitamin D3 is hydroxylated by CYP2R1/CYP27A1 and CYP27B1 and is not a known CYP2D6 substrate, inhibitor, or inducer. Modest reductions in atorvastatin (a CYP3A4 substrate) concentrations were reported with vitamin D (Schwartz 2009), consistent with possible minor CYP3A4 modulation; however, metoprolol relies overwhelmingly on CYP2D6, making clinically relevant exposure shifts unlikely. No GI chelation or CR/XL matrix disruption is expected. Pharmacodynamically, only chronic overdose causing severe hypercalcemia could affect cardiac conduction or vascular tone, independently of beta-blockade.",
  "clinical_evidence_fr": "Aucune étude clinique directe ne documente d'interaction entre vitamine D3 et métoprolol LP. Sur la pression artérielle, la méta-analyse IPD de Beveridge 2015 (46 ECR, n=4 541 ; 27 IPD, n=3 092) est neutre (PAS 0,0 ; PAD -0,1 mm Hg). La revue parapluie Meng 2023 (21 méta-analyses) note des baisses minimes en DMP (-0,69/-0,66 mm Hg ; DMS non significatives) et Serra 2024 (11 ECR) un effet modeste sur la PAS en cas d'hypovitaminose D. L'essai VITAL (n=25 871 ; 2 000 UI/j, 5,3 ans) est neutre sur les événements CV majeurs (HR 0,97 ; p=0,69) sans excès d'hypercalcémie. Dans l'insuffisance cardiaque carencée sous traitement optimal, VINDICATE (n=229 ; 4 000 UI/j) est neutre sur la marche 6 min mais améliore la FEVG secondaire (+6,07 %), et Mghaieth 2025 (n=80) réduit la rénine à 1 mois sans changement échographique.",
  "clinical_evidence_en": "No direct human clinical trial reports an interaction between vitamin D3 and extended-release metoprolol. On blood pressure, the Beveridge 2015 IPD meta-analysis (46 RCTs, n=4,541; 27 IPD, n=3,092) found no effect (SBP 0.0 mm Hg; DBP -0.1 mm Hg). An umbrella review (Meng 2023, 21 meta-analyses) noted clinically trivial WMD reductions (-0.69/-0.66 mm Hg; SMD non-significant), while Serra 2024 (11 RCTs) observed modest SBP lowering in hypertensive adults with hypovitaminosis D. VITAL (n=25,871; 2,000 IU/day, 5.3 yrs) showed no reduction in major CV events (HR 0.97; P=0.69) and no excess hypercalcemia. In deficient CHF on optimal medical therapy, VINDICATE (n=229; 4,000 IU/day) missed its primary 6-min walk endpoint while improving secondary LVEF (+6.07%), and Mghaieth 2025 (n=80) lowered plasma renin at 1 month without clinical or echo changes.",
  "guidance_fr": "Discussion préalable avec le médecin ou le pharmacien recommandée pour tout patient sous métoprolol succinate (Rx), notamment pour évaluer l'indication d'un dosage de 25(OH)D et la dose adaptée. Respecter la limite supérieure de sécurité adulte établie par l'EFSA et le NIH FNB (100 µg/j, soit 4 000 UI/j toutes sources confondues), sauf suivi médical spécifique, afin d'éviter hypercalciurie ou hypercalcémie. Vérifier les comédications : contrairement aux bêtabloquants, les diurétiques thiazidiques augmentent le risque d'hypercalcémie avec la vitamine D, et les statines substrats du CYP3A4 (ex. atorvastatine) peuvent voir leur exposition légèrement abaissée. Ne jamais modifier ou interrompre le métoprolol succinate sans avis médical, et signaler tout symptôme inhabituel (fatigue intense, nausées, palpitations, bradycardie ou malaise).",
  "guidance_en": "Discuss with a physician or pharmacist before starting vitamin D3 while prescribed metoprolol succinate (Rx), particularly to assess whether baseline 25(OH)D testing and supplementation are clinically indicated. Stay within the adult tolerable upper intake level established by the NIH FNB and EFSA (100 mcg/day, 4,000 IU/day from all sources) unless medically supervised, to minimize hypercalciuria or hypercalcemia risk. Review concurrent medications: unlike beta-blockers, thiazide diuretics raise hypercalcemia risk with vitamin D, and CYP3A4-metabolized statins (e.g., atorvastatin) may show slightly lowered exposure. Never alter or stop metoprolol succinate without prescriber guidance, and report any unusual symptoms (fatigue, nausea, palpitations, bradycardia, or dizziness).",
  "pmids": [
    "23665868",
    "25775274",
    "30415629",
    "27058906",
    "18754003",
    "37612170",
    "38164948",
    "40390992"
  ],
  "refs": [
    {
      "label": "Blake et al. (2013) Clin Pharmacol Ther — CYP2D6 & metoprolol PK meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23665868/"
    },
    {
      "label": "Beveridge et al. (2015) JAMA Intern Med — Vitamin D & blood pressure IPD meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "Manson et al. (2019) N Engl J Med — VITAL trial (vitamin D3 2,000 IU/d & CV events)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30415629/"
    },
    {
      "label": "Witte et al. (2016) J Am Coll Cardiol — VINDICATE trial (vitamin D3 in chronic HF)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27058906/"
    },
    {
      "label": "Schwartz (2009) Clin Pharmacol Ther — Vitamin D & atorvastatin (CYP3A4 substrate)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Meng et al. (2023) Clin Ther — Umbrella meta-analysis of vitamin D & blood pressure",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37612170/"
    }
  ]
}
```