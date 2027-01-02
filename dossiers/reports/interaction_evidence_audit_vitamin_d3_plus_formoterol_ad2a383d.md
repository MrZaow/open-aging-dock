<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_formoterol | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Formoterol (OTC × Rx)

### Overall Classification: `NEUTRAL` (Severity 1/4)
Available human pharmacology and clinical trial data show **no established clinically significant pharmacokinetic (PK) or pharmacodynamic (PD) drug–drug interaction** between oral cholecalciferol (vitamin D3) and inhaled formoterol (a long-acting β2-adrenergic agonist, LABA). Signals in small trials adding vitamin D3 to **budesonide/formoterol** reflect possible immunomodulation or correction of vitamin D deficiency rather than direct pharmacological synergy with formoterol.

### 1. Pharmacokinetic Evaluation (PK)
- **Formoterol (FDA DailyMed label `0796acea-70d6-479f-af48-18723b1efd2a`, Section 12.3):** At therapeutic inhaled doses (10–20 mcg nebulized solution or 12 mcg dry powder), plasma concentrations are undetectable or sporadically measurable at very low levels (peak 72 pg/mL only after a supratherapeutic 244 mcg dose). Protein binding is 61%–64%. Clearance is primarily via **direct glucuronidation** (`UGT1A1`, `UGT1A8`, `UGT1A9`, `UGT2B7`, `UGT2B15`) and **O-demethylation** (`CYP2D6`, `CYP2C19`, `CYP2C9`, `CYP2A6`) followed by glucuronidation. Formoterol does **not** inhibit CYP450 enzymes at therapeutic exposures.
- **Vitamin D3 overlap:** Cholecalciferol is oral and formoterol is inhaled, avoiding gastrointestinal absorption or chelation interference. Vitamin D3 disposition does not depend on formoterol's main UGT or CYP2D6/2C19/2C9/2A6 pathways. A review of medication effects on vitamin D status (PMID `34421316`) highlights corticosteroids and CYP3A4-related drugs, not LABAs.
- **Label interactions:** Section 7 of the FDA formoterol label lists adrenergic agents, xanthines, steroids, diuretics (including non-potassium-sparing diuretics), MAO inhibitors, tricyclic antidepressants, QTc-prolonging agents, and beta-blockers. **Vitamin D3 is not listed.**

### 2. Pharmacodynamic Evaluation (PD) & Safety
- **Distinct targets:** Formoterol selectively activates β2-adrenoceptors (>200-fold vs. β1 in vitro), elevating cAMP to relax bronchial smooth muscle. Vitamin D3 acts via nuclear vitamin D receptors (VDR) regulating calcium homeostasis and immune signaling, without established β2-receptor potentiation or antagonism.
- **Electrolyte & CV safety:** Excessive β2-agonist exposure can lower serum potassium and raise glucose or heart rate; additive hypokalemia risks stem from steroids, xanthines, and loop/thiazide diuretics. Vitamin D3 enhances calcium absorption rather than depleting potassium. Meta-analyses found **no increase in serious adverse events** in asthma (Cochrane 2023: OR 0.89, 95% CI 0.56–1.41; `36744416`) or COPD (aOR 1.16, 95% CI 0.76–1.75; `30630893`). Rare hypercalciuria, hypervitaminosis D, or kidney stones seen across trial arms relate to excess vitamin D3 rather than formoterol interaction.

### 3. Human Clinical Evidence Summary
**No randomized trial evaluated vitamin D3 with formoterol monotherapy**; direct studies co-administered **budesonide/formoterol** (ICS/LABA):
- **Rajanandh et al., 2015 (`26311997`, DB-RCT, 6 mo, n=140 completers, severe asthma):** Vitamin D3 (1000 IU) + budesonide 800 μg/formoterol 24 μg vs. budesonide/formoterol alone yielded **no significant between-group FEV1 gain**, but better SGRQ symptom, impact, and total scores (P < 0.05).
- **Nageswari et al., 2014 (`25276626`, open-label pilot, 90 d):** Budesonide/formoterol ± vitamin D3 reported % predicted FEV1 changes of 7.07 vs. 4.95, though open-label design and inconsistent sample-size reporting (Methods: n=48; arms: n=31 and n=32) limit confidence.
- **Arshi et al., 2014 (`25091714`, RCT, 24 wk, n=130):** High-dose vitamin D (100,000 IU IM bolus + 50,000 IU oral weekly) + budesonide or budesonide/formoterol improved FEV1 at week 24 (P < 0.001) but not week 8 (P = 0.99).
- **Syntheses:** Jolliffe et al. 2017 (`28986128`, IPD, n=955) reported fewer asthma exacerbations (aIRR 0.74, 95% CI 0.56–0.97), but the **updated 2023 Cochrane Review (`36744416`, 20 DB-RCTs, 1,155 children + 1,070 adults)** found **no reduction** in severe exacerbations (OR 1.04, 95% CI 0.81–1.34; rate ratio 0.86, 95% CI 0.62–1.19; high-quality evidence) or secondary efficacy outcomes. In COPD, vitamin D did not slow FEV1/FVC decline (`31646598`, n=687) or overall exacerbations (`30630893`, aIRR 0.94, 95% CI 0.78–1.13); benefit appeared only with baseline 25(OH)D <25 nmol/L (aIRR 0.55, 95% CI 0.36–0.84; p-interaction = 0.015).

### 4. Clinical Guidance (Physician / Pharmacist Discussion Only)
Discuss any OTC vitamin D3 supplementation and 25(OH)D testing with the prescriber or pharmacist—particularly with concomitant corticosteroids, diuretics, xanthines, or renal/calcium risk factors. Never alter or stop prescribed formoterol without medical advice (LABA monotherapy without ICS carries serious asthma-event warnings).

```json
{
  "id": "vitamin_d3_plus_formoterol",
  "pair_a": "Vitamin D3",
  "pair_b": "Formoterol",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Formotérol",
  "name_en": "Vitamin D3 + Formoterol",
  "subtitle_fr": "Aucune interaction pharmacologique établie ; essais cliniques confondus par le budésonide inhalé",
  "subtitle_en": "No established drug–drug interaction; clinical trials confounded by inhaled budesonide",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique cliniquement pertinente n'est établie entre la vitamine D3 orale (cholécalciférol) et le formotérol inhalé. Les petits essais positifs évaluaient uniquement l'ajout de vitamine D3 à l'association budésonide/formotérol, et la revue Cochrane 2023 ne confirme aucun bénéfice global dans l'asthme. Toute supplémentation doit être discutée avec le médecin ou le pharmacien.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4): no clinically meaningful pharmacokinetic or pharmacodynamic interaction is established between oral vitamin D3 (cholecalciferol) and inhaled formoterol. Small positive trials tested vitamin D3 added only to budesonide/formoterol, and the 2023 Cochrane review found no overall benefit on asthma exacerbations or control. Any supplementation should be discussed with a physician or pharmacist.",
  "mechanism_fr": "Le formotérol inhalé présente une exposition systémique très faible aux doses thérapeutiques et est éliminé surtout par glucuroconjugaison directe (UGT1A1, 1A8, 1A9, 2B7, 2B15) puis O-déméthylation (CYP2D6, CYP2C19, CYP2C9, CYP2A6), sans inhiber les enzymes CYP450. Il ne partage pas la voie d'absorption (inhalée vs orale) ni le métabolisme principal de la vitamine D3. La notice FDA du formotérol ne liste aucune interaction avec le cholécalciférol, et aucune synergie ou toxicité additive directe n'est établie sur les récepteurs bêta-2.",
  "mechanism_en": "Inhaled formoterol has very low systemic exposure at therapeutic doses and clears mainly via direct glucuronidation (UGT1A1, 1A8, 1A9, 2B7, 2B15) and O-demethylation (CYP2D6, CYP2C19, CYP2C9, CYP2A6), without inhibiting CYP450 enzymes. Route of administration (inhaled vs. oral) and dominant metabolic pathways do not meaningfully overlap with cholecalciferol. The FDA formoterol label lists no vitamin D3 interaction, and no direct beta-2-receptor synergy or additive hypokalemic toxicity is established.",
  "clinical_evidence_fr": "Aucun essai n'a testé la vitamine D3 avec le formotérol seul : les études directes (PMID 26311997, 25276626, 25091714) l'ajoutaient au budésonide/formotérol (ou budésonide seul dans 25091714), avec des résultats hétérogènes (SGRQ amélioré mais VEMS non significatif à 6 mois dans 26311997, n=140 ; biais de pilote dans 25276626). La revue Cochrane 2023 (20 ECR, n=2225 ; PMID 36744416) ne montre aucun effet sur les exacerbations sévères d'asthme (OR 1,04 ; IC95% 0,81-1,34) ni sur les EIG (OR 0,89). Dans la BPCO, le bénéfice se limite aux taux <25 nmol/L (aIRR 0,55 ; PMID 30630893).",
  "clinical_evidence_en": "No trial tested vitamin D3 with formoterol monotherapy; direct studies (PMID 26311997, 25276626, 25091714) added it to budesonide/formoterol (or budesonide alone in 25091714) with mixed results (improved SGRQ but non-significant between-group FEV1 at 6 months in 26311997, n=140; pilot limits in 25276626). The 2023 Cochrane review (20 RCTs, n=2,225; PMID 36744416) found no effect on severe asthma exacerbations (OR 1.04, 95% CI 0.81-1.34) or serious adverse events (OR 0.89). In COPD, benefit appeared only with baseline 25(OH)D <25 nmol/L (aIRR 0.55; PMID 30630893).",
  "guidance_fr": "En cas de traitement par formotérol (seul ou avec un corticoïde inhalé), discutez de tout ajout de vitamine D3 et d'un éventuel dosage de la 25(OH)D avec votre médecin ou pharmacien. Évitez les fortes doses sans suivi (risque d'hypercalciurie/hypercalcémie indépendant du formotérol), surtout en cas d'atteinte rénale, de corticoïdes ou de diurétiques. Ne modifiez ni n'interrompez jamais votre inhalateur prescrit (un LABA seul dans l'asthme expose à des événements graves) sans avis médical.",
  "guidance_en": "If prescribed formoterol (alone or combined with an inhaled corticosteroid), discuss any OTC vitamin D3 supplement and potential 25(OH)D testing with your physician or pharmacist. Avoid excessive unmonitored vitamin D3 intake (hypercalciuria/hypercalcemia risk independent of formoterol), especially with renal disease, corticosteroids, or diuretics. Never alter or stop prescribed inhaler therapy—note that LABA monotherapy without ICS carries serious asthma-event warnings—without medical advice.",
  "pmids": [
    "36744416",
    "26311997",
    "25276626",
    "25091714",
    "28986128",
    "30630893",
    "31646598",
    "34421316"
  ],
  "refs": [
    {
      "label": "DailyMed (FDA Label): Formoterol Fumarate Inhalation Solution (PK & Interactions)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=0796acea-70d6-479f-af48-18723b1efd2a"
    },
    {
      "label": "Williamson et al. (2023) - Vitamin D for the management of asthma (Cochrane Review)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36744416/"
    },
    {
      "label": "Rajanandh et al. (2015) - Vitamin D3 with budesonide/formoterol in severe asthma (DB-RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26311997/"
    },
    {
      "label": "Jolliffe et al. (2019) - Vitamin D to prevent COPD exacerbations (IPD meta-analysis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30630893/"
    },
    {
      "label": "Jolliffe et al. (2017) - Vitamin D to prevent asthma exacerbations (IPD meta-analysis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28986128/"
    },
    {
      "label": "Arshi et al. (2014) - Vitamin D with ICS or ICS/formoterol on airway function (RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25091714/"
    }
  ]
}
```