<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_temocapril | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 (Cholecalciferol) + Temocapril (Rx ACE Inhibitor)

### Classification
- **Verdict / Interaction Type:** `NEUTRAL` (Severity: **1 / 4**)
- **Direct pair evidence:** **0 PubMed records** (`temocapril AND ("vitamin D" OR cholecalciferol OR calcitriol OR alfacalcidol OR paricalcitol OR calcifediol)`).
- **Medical framing:** Temocapril is a prescription-only ACE inhibitor (marketed primarily in Japan; PMID 15492767). All therapy, dosing, and monitoring decisions belong strictly to the prescribing physician or pharmacist.

### 1. Pharmacokinetic (PK) Assessment
- **Temocapril** is a thiazepine-ring ester prodrug converted hepatically (primarily via human carboxylesterase 1, hCES1) to active temocaprilat and excreted via **dual biliary and urinary routes** (PMID 15492767, PMID 8354016). In severe renal impairment (CrCl < 30 mL/min), temocapril diacid AUC rises only **2-fold**, versus **13-fold** for enalapril diacid (PMID 8504625).
- **Vitamin D3 (cholecalciferol)** is absorbed via intestinal lipid micelles, 25-hydroxylated hepatically (CYP2R1/CYP27A1), activated renally (CYP27B1), and catabolized by CYP24A1.
- **PK conclusion:** No shared rate-limiting clearance enzyme, transporter competition, chelation, or absorption interference is identified. ACE inhibitor PK reviews flag food/antacids, renal accumulation, and hyperkalemia co-medications rather than vitamin D (PMID 8354016).

### 2. Pharmacodynamic (PD) Assessment & Class-Level Human Evidence
Rodent models and observational data suggested VDR activation suppresses renin transcription. Human RCTs and meta-analyses **do not confirm** additive blood-pressure lowering or RAS suppression for nutritional vitamin D:

| Study | Design & Population | Intervention | Key Outcome |
| :--- | :--- | :--- | :--- |
| Beveridge et al., *JAMA Intern Med* 2015 (PMID 25775274) | IPD MA (46 RCTs, n = 4,541; IPD 27 RCTs, n = 3,092) | Vitamin D or analogues (≥4 wk) | Trial SBP **0.0 mm Hg** (−0.8 to 0.8, p = 0.97); DBP **−0.1**; IPD SBP **−0.5** (p = 0.27). Null effect. |
| Pilz et al., *Hypertension* 2015 (PMID 25801871) | Double-blind RCT, n = 188 completed, HTN + 25(OH)D < 30 ng/mL | Vitamin D3 2,800 IU/d × 8 wk | 24-h SBP **−0.4 mm Hg** (−2.8 to 1.9, p = 0.712). No change in renin, aldosterone, or albuminuria (TG +17 mg/dL, p = 0.013). |
| McMullan et al., *J Hypertens* 2017 (PMID 28033130) | Double-blind RCT, n = 84 completed, 25(OH)D ≤ 20 ng/mL | Ergocalciferol (D2) × 8 wk | No change in renal plasma flow response to captopril (p = 0.83), PRA, Ang II, or 24-h BP (25(OH)D 14.7→30.3 ng/mL). |
| de Borst et al., *J Am Soc Nephrol* 2013 (PMID 23929770) | MA of 6 RCTs (n = 688 CKD; 84% ACEi/ARB) | **Active** analogs (paricalcitol/calcitriol) | Residual proteinuria **−16%** (−13% to −18%) vs **+6%** (p < 0.001; OR 2.72). Rx-only analogs, not OTC D3. |

**Key distinctions:** Antiproteinuric effects from prescription active VDR analogs (paricalcitol, calcitriol; PMID 23929770) do **not** extrapolate to OTC cholecalciferol. McMullan et al. (PMID 28033130) used ergocalciferol (D2), not cholecalciferol (D3).

### 3. Safety Profile & Clinical Monitoring
- **No direct DDI toxicity:** No evidence of additive hyperkalemia, hypotension, angioedema, or hepatic/renal toxicity specifically triggered by combining vitamin D3 and temocapril.
- **Independent vitamin D risk:** Long-term supplementation (≥24 wk; 48 RCTs, n = 19,833; PMID 27604776) increases **hypercalcemia** (37 RCTs: RR **1.54**, 95% CI 1.09–2.18, p = 0.01) and **hypercalciuria** (14 RCTs: RR **1.64**, 95% CI 1.06–2.53, p = 0.03), without excess kidney stones (9 RCTs: RR 0.66, 0.41–1.09, p = 0.10). In CKD, severe hypercalcemia could indirectly worsen renal hemodynamics alongside an ACE inhibitor.
- **Discussion points for clinician/pharmacist:** Confirm indication for vitamin D3 and avoid unmonitored high doses; review co-medications (thiazides, calcium, potassium supplements, K+-sparing diuretics, NSAIDs); maintain routine ACEi labs (creatinine, eGFR, potassium) and assess calcium if clinically warranted. Never modify temocapril therapy without prescriber supervision.

```json
{
  "id": "vitamin_d3_plus_temocapril",
  "pair_a": "Vitamin D3",
  "pair_b": "Temocapril",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Témocapril",
  "name_en": "Vitamin D3 + Temocapril",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou clinique directe identifiée ; aucun effet hypotenseur additif prouvé avec le cholécalciférol OTC.",
  "subtitle_en": "No direct pharmacokinetic or clinical interaction identified; no proven additive blood-pressure effect with OTC cholecalciferol.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) : aucune étude humaine n'évalue directement la combinaison vitamine D3 (cholécalciférol) + témocapril (0 résultat PubMed direct), et aucune interaction pharmacocinétique significative n'est attendue ou rapportée. Les essais randomisés et méta-analyses chez l'humain ne confirment pas d'effet synergique hypotenseur ou de suppression du système rénine-angiotensine avec la vitamine D nutritionnelle. En revanche, une supplémentation au long cours expose à un risque accru d'hypercalcémie et d'hypercalciurie, justifiant un échange avec le médecin ou le pharmacien dans le contexte du traitement par inhibiteur de l'ECA (IEC).",
  "verdict_en": "Classified NEUTRAL (severity 1/4): no human study directly evaluates vitamin D3 (cholecalciferol) combined with temocapril (0 direct PubMed hits), and no clinically meaningful pharmacokinetic interaction is reported or anticipated. Randomized trials and meta-analyses in humans do not confirm a synergistic blood-pressure-lowering or renin-angiotensin-suppressing effect from nutritional vitamin D supplementation. However, long-term vitamin D supplementation carries an increased risk of hypercalcemia and hypercalciuria, supporting discussion with a physician or pharmacist in patients taking an ACE inhibitor.",
  "mechanism_fr": "Le témocapril est une prodrogue ester à noyau thiazépine hydrolysée au niveau hépatique (notamment par la carboxylestérase 1 humaine) en témocaprilate actif, puis éliminée par double voie biliaire et urinaire, limitant son accumulation en insuffisance rénale (ASC multipliée par 2 contre 13 pour l'énalaprilate si clairance < 30 mL/min). La vitamine D3 (cholécalciférol), liposoluble, est hydroxylée en 25(OH)D3 (CYP2R1/CYP27A1), activée par le CYP27B1 rénal et catabolisée par le CYP24A1. Aucun recouvrement métabolique, de transport ou d'absorption cliniquement pertinent n'est documenté entre ces voies. Sur le plan pharmacodynamique, bien que l'activation du récepteur VDR inhibe la rénine chez le rongeur, cet effet ne se traduit pas chez l'humain par une synergie hypotensive mesurable sous cholécalciférol.",
  "mechanism_en": "Temocapril is a thiazepine-ring ester prodrug hydrolyzed hepatically (via human carboxylesterase 1) to active temocaprilat and eliminated through dual biliary and urinary routes, limiting accumulation in renal impairment (AUC rises 2-fold vs 13-fold for enalaprilat when CrCl < 30 mL/min). Fat-soluble vitamin D3 (cholecalciferol) undergoes hepatic 25-hydroxylation (CYP2R1/CYP27A1), renal activation (CYP27B1), and catabolism (CYP24A1). No clinically relevant overlap in metabolism, transport, or absorption is documented between these pathways. Pharmacodynamically, although VDR activation suppresses renin expression in rodents, this has not translated into measurable additive blood-pressure lowering with nutritional vitamin D in humans.",
  "clinical_evidence_fr": "Aucune étude directe vitamine D3 + témocapril n'existe sur PubMed. À l'échelle de la classe, la méta-analyse sur données individuelles de Beveridge et al. (2015, 46 ECR, n = 4 541 ; PMID 25775274) montre un effet nul sur la pression artérielle (PAS 0,0 mm Hg ; IC 95 % −0,8 à 0,8 ; PAD −0,1 mm Hg). L'essai Styrian en double aveugle (Pilz et al., 2015 ; n = 188 hypertendus ; 2 800 UI/j de vitamine D3, 8 semaines ; PMID 25801871) ne retrouve aucun changement de PAS/24 h, rénine, aldostérone ou albuminurie (hausse modeste des triglycérides : +17 mg/dL). McMullan et al. (2017 ; n = 84, ergocalciférol ; PMID 28033130) ne montrent aucun effet sur la réponse rénale au captopril ni la PA/24 h. Seuls les analogues actifs sur ordonnance (paricalcitol, calcitriol ; 6 ECR, n = 688, 84 % sous IEC/ARA2 ; PMID 23929770) réduisent la protéinurie résiduelle (−16 % vs +6 %).",
  "clinical_evidence_en": "No direct human study evaluates vitamin D3 plus temocapril in PubMed. At the class level, Beveridge et al. (2015, 46 RCTs, n = 4,541; PMID 25775274) found no BP effect (trial-level SBP 0.0 mm Hg, 95% CI −0.8 to 0.8; DBP −0.1 mm Hg; IPD SBP −0.5 mm Hg). The Styrian double-blind RCT (Pilz et al., 2015; n = 188 hypertensive adults; 2,800 IU/day vitamin D3 for 8 weeks; PMID 25801871) showed no change in 24-h SBP (−0.4 mm Hg, p = 0.712), renin, aldosterone, or albuminuria (triglycerides rose +17 mg/dL). McMullan et al. (2017; n = 84, ergocalciferol; PMID 28033130) found no effect on captopril-stimulated renal RAS response, PRA, Ang II, or 24-h BP. By contrast, prescription-only active VDR analogs (paricalcitol, calcitriol; 6 RCTs, n = 688, 84% on ACEi/ARB; PMID 23929770) lowered residual proteinuria (−16% vs +6%).",
  "guidance_fr": "Discussion préalable avec le médecin prescripteur ou le pharmacien recommandée pour toute supplémentation chez un patient traité par témocapril (médicament sur ordonnance commercialisé principalement au Japon). Ne pas remplacer ni ajuster l'IEC sur la base de la vitamine D3. Vérifier l'ensemble des co-traitements (diurétiques thiazidiques, calcium, suppléments de potassium, AINS ou diurétiques épargneurs de potassium). En cas d'usage prolongé ou à dose élevée de vitamine D, la surveillance biologique de la calcémie/calciurie peut s'envisager compte tenu du risque accru documenté (RR 1,54 pour l'hypercalcémie ; PMID 27604776), en complément du suivi habituel sous IEC (créatinine, DFGe, kaliémie), surtout en cas d'insuffisance rénale chronique ou chez le sujet âgé.",
  "guidance_en": "Discuss any vitamin D3 supplementation with the prescribing physician or pharmacist when taking temocapril (prescription-only ACE inhibitor, marketed primarily in Japan). Do not adjust, substitute, or discontinue temocapril based on vitamin D3 status. Review co-medications that alter calcium or potassium balance (thiazide diuretics, calcium supplements, potassium supplements, potassium-sparing diuretics, NSAIDs). For prolonged or high-dose vitamin D regimens, prescriber-guided monitoring of serum/urinary calcium may be considered given documented risks (hypercalcemia RR 1.54; PMID 27604776), alongside routine ACE inhibitor monitoring (creatinine, eGFR, serum potassium), particularly in chronic kidney disease or older adults.",
  "pmids": [
    "25775274",
    "25801871",
    "28033130",
    "23929770",
    "15492767",
    "8504625",
    "8354016",
    "27604776"
  ],
  "refs": [
    {
      "label": "Beveridge et al., JAMA Intern Med 2015 — Vitamin D & BP IPD meta-analysis (PMID 25775274)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "Pilz et al., Hypertension 2015 — Styrian Vitamin D3 HTN Trial (PMID 25801871)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25801871/"
    },
    {
      "label": "McMullan et al., J Hypertens 2017 — Vitamin D & captopril RAS RCT (PMID 28033130)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28033130/"
    },
    {
      "label": "de Borst et al., J Am Soc Nephrol 2013 — Active vitamin D & proteinuria (PMID 23929770)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23929770/"
    },
    {
      "label": "Malihi et al., Am J Clin Nutr 2016 — Long-term vitamin D hypercalcemia MA (PMID 27604776)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27604776/"
    },
    {
      "label": "NCBI PubChem — Temocapril compound summary",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/Temocapril"
    }
  ]
}
```