<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_eprosartan | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 (Cholecalciferol) + Eprosartan

**Classification:** `NEUTRAL` | **Severity:** `1 / 4` (no established interaction with standalone eprosartan; conditional warning applies to HCTZ combinations)
**Scope:** OTC × Rx | **Direct pair PubMed hits:** 0

### 1. Executive Summary
No human clinical trials, pharmacokinetic interaction studies, or pharmacovigilance alerts evaluate cholecalciferol (vitamin D3) paired directly with **eprosartan**. Eprosartan pharmacology reviews and randomized controlled trials (RCTs) / meta-analyses of vitamin D alongside renin-angiotensin-aldosterone system (RAAS) blockade show **no clinically meaningful pharmacokinetic or blood-pressure interaction** with standalone eprosartan. The key practical caveat is **formulation-specific**: fixed-dose **eprosartan/hydrochlorothiazide (HCTZ)** combinations (e.g., Teveten HCT / Teveten Plus) carry a recognized **hypercalcemia** risk with vitamin D supplementation.

### 2. Pharmacokinetic Profile (CYP450 / Glucuronidation / Excretion)
- **Eprosartan:** Non-biphenyl, non-tetrazole selective AT1 receptor antagonist. Unlike several other ARBs, it is **not metabolized by cytochrome P450 (CYP) enzymes** and has minimal CYP inhibition potential (PMIDs 9585867, 12766389). Clinical studies showed ketoconazole (CYP3A) and fluconazole (CYP2C9) did not alter eprosartan pharmacokinetics, and eprosartan did not affect digoxin or HCTZ pharmacokinetics or warfarin/glyburide pharmacodynamics (PMID 10213526). Elimination is predominantly unchanged via bile and urine, with minor acyl glucuronidation.
- **Vitamin D3:** Undergoes hydroxylation via CYP2R1/CYP27A1 (25(OH)D) and CYP27B1 (1,25(OH)2D), and catabolism via CYP24A1.
- **Net PK risk:** Negligible expected overlap; no documented absorption chelation or metabolic clash.

### 3. Pharmacodynamic Evidence (BP, RAAS & Renal Endpoints)
- **Blood pressure (null):** A systematic review and individual-patient-data (IPD) meta-analysis of 46 RCTs (n = 4,541; IPD: 27 trials, n = 3,092) found no significant BP effect: trial-level SBP 0.0 mmHg (95% CI -0.8 to 0.8; P = 0.97) and DBP -0.1 mmHg (95% CI -0.6 to 0.5; P = 0.84); IPD SBP -0.5 mmHg (95% CI -1.3 to 0.4; P = 0.27) and DBP 0.2 mmHg (95% CI -0.3 to 0.7; P = 0.38). Authors concluded vitamin D should not be used as an antihypertensive agent (PMID 25775274).
- **RAAS & PTH surrogates:** A 2-week 2×2 factorial RCT in 81 postmenopausal women with vitamin D insufficiency and elevated PTH showed **valsartan** (80 mg/d) lowered DBP (P = 0.01) and aldosterone/renin ratio (P < 0.001) without affecting PTH, while vitamin D3 (70 µg/d) reduced PTH (-3.4% vs +7.1%; P = 0.01) with no effect on BP, renin, or aldosterone (PMID 29733445). An 8-week RCT of **ergocalciferol (D2)** in 84 vitamin D-deficient normotensive adults likewise showed no effect on renal/systemic RAS activity or 24-h ambulatory BP (PMID 28033130). Note these used valsartan or D2 rather than eprosartan + D3.
- **Diabetic nephropathy nuance:** A meta-analysis of 20 RCTs (n = 1,497) reported reduced 24-h proteinuria (WMD -0.44, 95% CI -0.54 to -0.34) and urine albumin/creatinine ratio (SMD -0.29, 95% CI -0.48 to -0.10) with vitamin D3 independently of BP or HbA1c, without added adverse events alongside ACEi/ARBs; however, trial quality was limited and this does not establish eprosartan-specific synergy (PMID 25146624).

### 4. Safety Distinction & Guidance
- **Standalone eprosartan:** Routine vitamin D3 within the general adult Tolerable Upper Intake Level (UL: 100 µg / 4,000 IU per day per NIH ODS and EFSA 2023) has no established interaction with standalone eprosartan.
- **Eprosartan/HCTZ combinations:** Thiazides increase renal calcium reabsorption while vitamin D elevates intestinal calcium absorption, renal calcium reabsorption, and bone resorption (PMID 34774245), raising **hypercalcemia** risk—especially with high vitamin D doses or calcium supplements.
- **Clinical framing:** Because eprosartan is prescription-only (and ARBs can affect potassium and renal function in susceptible patients), discuss initiating or adjusting vitamin D3—especially above routine intakes, with calcium, in CKD, or with eprosartan/HCTZ—with a **physician or pharmacist** (no personal dosing advice).

```json
{
  "id": "vitamin_d3_plus_eprosartan",
  "pair_a": "Vitamin D3",
  "pair_b": "Eprosartan",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Éprosartan",
  "name_en": "Vitamin D3 + Eprosartan",
  "subtitle_fr": "Aucune interaction documentée avec l'éprosartan seul ; vigilance hypercalcémie si associé à l'HCTZ.",
  "subtitle_en": "No documented interaction with standalone eprosartan; monitor calcium if co-formulated with HCTZ.",
  "verdict_fr": "Aucune étude clinique directe ni alerte pharmacologique n'établit d'interaction entre la vitamine D3 (cholécalciférol) et l'éprosartan seul (sévérité 1/4, profil neutre). Les essais randomisés ne confirment pas d'effet hypotenseur additif. En revanche, une vigilance s'impose si l'éprosartan est prescrit en association fixe avec l'hydrochlorothiazide (risque d'hypercalcémie). À discuter avec un médecin ou un pharmacien.",
  "verdict_en": "No direct human study or established pharmacological alert indicates an interaction between vitamin D3 (cholecalciferol) and standalone eprosartan (severity 1/4, neutral profile). Randomized trials do not confirm an additive blood-pressure reduction. However, caution applies if eprosartan is prescribed as a fixed-dose combination with hydrochlorothiazide (hypercalcemia risk). Discuss any supplementation with a physician or pharmacist.",
  "mechanism_fr": "Sur le plan pharmacocinétique, l'éprosartan n'est pas métabolisé par les cytochromes P450 (CYP) et s'élimine surtout sous forme inchangée par voies biliaire et rénale, avec une glucuronidation mineure ; aucun chevauchement pertinent n'est attendu avec le métabolisme de la vitamine D3 (hydroxylations CYP2R1/27A1/27B1 et catabolisme CYP24A1). Sur le plan pharmacodynamique, bien que la vitamine D régule la rénine in vitro, les essais cliniques humains ne montrent pas d'inhibition additive du SRAA ni de baisse tensionnelle supplémentaire. Point d'attention indirect : un diurétique thiazidique co-formulé (HCTZ) réduit l'excrétion rénale de calcium tandis que la vitamine D accroît son absorption intestinale.",
  "mechanism_en": "Pharmacokinetically, eprosartan bypasses cytochrome P450 (CYP) metabolism and is eliminated predominantly unchanged via biliary and renal routes with minor acyl glucuronidation, creating negligible overlap with vitamin D3 processing (CYP2R1/CYP27A1/CYP27B1 hydroxylations and CYP24A1 catabolism). Pharmacodynamically, although vitamin D modulates renin signaling preclinically, human randomized trials do not demonstrate additive RAAS suppression or blood-pressure lowering. An indirect mechanism matters only if hydrochlorothiazide (HCTZ) is co-formulated: thiazides increase renal calcium reabsorption while vitamin D boosts intestinal calcium absorption.",
  "clinical_evidence_fr": "Zéro résultat PubMed direct pour cette paire. Les revues confirment le faible risque d'interaction CYP de l'éprosartan (non affecté par le kétoconazole ni le fluconazole ; PMIDs 10213526, 9585867, 12766389). Une méta-analyse IPD (46 ECR, n = 4 541 ; PMID 25775274) ne montre aucun effet significatif de la vitamine D sur la PAS (0,0 mmHg ; IC 95 % −0,8 à 0,8) ni la PAD (−0,1 mmHg). Un ECR factoriel (n = 81, 2 semaines) valsartan ± vitamine D3 (70 µg/j) abaisse la PTH sans effet de la D3 sur la tension, la rénine ou l'aldostérone (PMID 29733445), concordant avec un ECR de 8 semaines à l'ergocalciférol (PMID 28033130). En néphropathie diabétique (20 ECR, n = 1 497 ; PMID 25146624), la vitamine D3 réduit la protéinurie sans surrisque avec IEC/ARA2 (qualité limitée).",
  "clinical_evidence_en": "Zero direct PubMed hits exist for the exact pair. Clinical pharmacology reviews confirm eprosartan's low CYP interaction liability (unaffected by ketoconazole or fluconazole; PMIDs 10213526, 9585867, 12766389). An individual-patient-data meta-analysis (46 RCTs, n = 4,541; PMID 25775274) found no meaningful effect of vitamin D on SBP (0.0 mmHg; 95% CI −0.8 to 0.8) or DBP (−0.1 mmHg). A 2-week factorial RCT (n = 81) testing valsartan and/or vitamin D3 (70 µg/d) showed PTH reduction without vitamin D3 effects on BP, renin, or aldosterone (PMID 29733445), echoed by an 8-week ergocalciferol (D2) trial (PMID 28033130). In diabetic nephropathy (20 RCTs, n = 1,497; PMID 25146624), vitamin D3 lowered proteinuria alongside ACEi/ARBs without added adverse events, though RCT quality was limited.",
  "guidance_fr": "Aucun conseil de posologie personnalisée : l'éprosartan est un médicament sur ordonnance. Avant d'initier, poursuivre ou modifier une supplémentation en vitamine D3, confirmez la spécialité exacte avec votre médecin ou pharmacien pour vérifier la présence éventuelle d'hydrochlorothiazide (formes combinées de type Teveten Plus/HCT), qui justifie une vigilance sur la calcémie (PMID 34774245). Discutez également des doses élevées dépassant la limite supérieure adulte générale (100 µg ou 4 000 UI/j selon le NIH ODS et l'EFSA 2023), de la prise conjointe de calcium, d'une maladie rénale chronique ou d'hyperparathyroïdie, et des contrôles biologiques adaptés (calcémie, kaliémie, créatinine).",
  "guidance_en": "This is not personal dosing advice; eprosartan is a prescription antihypertensive. Before starting, continuing, or changing vitamin D3 supplementation, review the exact prescription product with your physician or pharmacist to confirm whether it contains hydrochlorothiazide (e.g., Teveten HCT/Plus), as thiazide co-formulations warrant calcium monitoring due to hypercalcemia risk (PMID 34774245). Also discuss any high-dose regimen approaching or exceeding the general adult upper intake level (100 µg or 4,000 IU/day per NIH ODS and EFSA 2023), concurrent calcium supplements, chronic kidney disease, hyperparathyroidism, and appropriate lab monitoring (calcium, potassium, renal function).",
  "pmids": [
    "10213526",
    "9585867",
    "12766389",
    "29733445",
    "28033130",
    "25775274",
    "25146624",
    "34774245"
  ],
  "refs": [
    {
      "label": "Blum et al. (1999) - Eprosartan PK/PD drug interactions (PMID 10213526)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10213526/"
    },
    {
      "label": "Beveridge et al. (2015) - Vitamin D and BP IPD meta-analysis (PMID 25775274)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "Bislev et al. (2018) - ARB and/or Vitamin D3 RCT (PMID 29733445)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29733445/"
    },
    {
      "label": "Lecoq et al. (2021) - Drug-related hypercalcemia review (PMID 34774245)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34774245/"
    },
    {
      "label": "FDA DailyMed - Teveten HCT (eprosartan/HCTZ) prescribing info",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=b1dfcac3-ef66-4d3e-9d58-37d3f516eb31"
    },
    {
      "label": "NIH ODS - Vitamin D Health Professional Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```