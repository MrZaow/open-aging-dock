<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_nebivolol | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Assessment — Vitamin D3 (Cholecalciferol) + Nebivolol (OTC×Rx)

**Classification:** `NEUTRAL` | **Severity:** `1 / 4` (no established direct drug–supplement interaction)

No human randomized controlled trial (RCT), case report, or regulatory drug label establishes a pharmacokinetic (PK) or pharmacodynamic (PD) conflict between nutritional **vitamin D3 (cholecalciferol)** and **nebivolol**. The sole PubMed record co-mentioning both agents (PMID 29618986) is a narrative review of antioxidant pathways in hypertension that discusses vitamin D deficiency and vasodilatory/antioxidant beta-blockers separately rather than testing co-administration. Because nebivolol is a prescription antihypertensive, all therapy and supplement decisions should be reviewed with a physician or pharmacist.

---

### 1. Pharmacokinetic Evaluation (Absorption, CYP, UGT, Transporters)

- **Nebivolol clearance:** Administered as a racemate of d- and l-nebivolol, nebivolol is cleared primarily by **direct glucuronidation** (glucuronide/unchanged AUC ratios of ~62.1 for d-nebivolol and ~6.5 for l-nebivolol in elderly CYP2D6 extensive metabolizers; PMID 28209351) alongside **CYP2D6-dependent oxidation** (PMID 37849071). Systemic exposure is highly sensitive to CYP2D6 activity: across 20 PK studies, CYP2D6 poor metabolizers (PMs) exhibited ~15-fold higher AUC0–∞ than extensive metabolizers, and co-administration with CYP2D6 inhibitors (fluoxetine, paroxetine, bupropion, duloxetine, fluvoxamine, lansoprazole) increased nebivolol Cmax, AUC0–∞, and half-life (PMID 37849071). Chronic kidney disease (CKD) increases nebivolol AUC0–∞ approximately 3-fold (PMID 37849071).
- **Vitamin D3 disposition:** Cholecalciferol undergoes hepatic 25-hydroxylation (e.g., CYP2R1), renal activation (CYP27B1), and CYP24A1-mediated catabolism, with minor CYP3A4 involvement and intestinal VDR-mediated CYP3A4 signaling relevant mainly to CYP3A4 substrates such as atorvastatin (PMID 23307906). Vitamin D3 is **not** a clinically relevant substrate, inhibitor, or inducer of CYP2D6 or nebivolol glucuronidation, and no oral absorption/chelation interference or clinically meaningful P-gp conflict is documented.

### 2. Pharmacodynamic Evaluation (Synergy vs. Risk)

- **Endothelial & blood-pressure pathways:** Nebivolol uniquely combines selective β1-adrenergic blockade (d-isomer) with β3-receptor-mediated endothelial nitric oxide (NO) release (l-isomer), improving endothelial function in hypertension (PMID 19443516). While vitamin D deficiency correlates observationally with elevated blood pressure, human RCTs **do not** demonstrate additive or synergistic antihypertensive efficacy:
  - **Beveridge et al. (2015, JAMA Intern Med, PMID 25775274):** Meta-analysis of 46 RCTs (n = 4,541; 27 individual-patient-data trials, n = 3,092) showed null blood-pressure effects — trial-level SBP 0.0 mm Hg (95% CI −0.8 to 0.8; P = 0.97) and DBP −0.1 mm Hg (−0.6 to 0.5; P = 0.84); IPD SBP −0.5 mm Hg (−1.3 to 0.4; P = 0.27) and DBP 0.2 mm Hg (−0.3 to 0.7; P = 0.38).
  - **Pilz et al. (2015, Hypertension, Styrian RCT, NCT02136771, PMID 25801871):** Among 200 hypertensive adults with 25(OH)D < 30 ng/mL (188 completed), 2,800 IU/day vitamin D3 for 8 weeks did not lower 24-hour ambulatory SBP (−0.4 mm Hg, 95% CI −2.8 to 1.9; P = 0.712) and was associated with an increase in triglycerides (+17 mg/dL, 95% CI 1 to 33; P = 0.013).
  - **Pincombe et al. (2019, Nutr Metab Cardiovasc Dis, PMID 31653512):** Across 26 RCTs (n = 2,808; 42% deficient/insufficient), vitamin D supplementation did not significantly improve flow-mediated dilation (MD 1.17%, 95% CI −0.20 to 2.54; p = 0.095), pulse wave velocity (SMD −0.09 m/s, p = 0.275), or augmentation index (SMD 0.05%, p = 0.52).
- **Safety profile:** No additive bradycardia, acute hypotension, bleeding, serotonin syndrome, or hepatotoxic signal is attributed specifically to vitamin D3 + nebivolol.

### 3. Clinical Context for Physician / Pharmacist Discussion

- Standard nutritional vitamin D3 requires no dose separation from nebivolol and must **not** replace prescribed antihypertensive therapy.
- Respect the adult tolerable upper intake level (**100 µg / 4,000 IU per day**, EFSA and NIH ODS) unless medically supervised.
- Review **background comorbidities and co-medications**: chronic kidney disease (higher nebivolol exposure), concomitant CYP2D6 inhibitors, and especially **co-prescribed thiazide diuretics with calcium + vitamin D** (potential hypercalcemia in older adults, renal impairment, or hyperparathyroidism; PMID 23307906).

### 4. Evidence Confidence & Gaps

Direct pair-specific human trials are absent; classification as `NEUTRAL` (severity `1`) relies on high-confidence PK pathway non-overlap and robust null class-level RCT meta-analyses for blood pressure and endothelial function.

```json
{
  "id": "vitamin_d3_plus_nebivolol",
  "pair_a": "Vitamin D3",
  "pair_b": "Nebivolol",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Nébivolol",
  "name_en": "Vitamin D3 + Nebivolol",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique établie ; synergie tensionnelle non démontrée chez l'humain",
  "subtitle_en": "No established pharmacokinetic or pharmacodynamic interaction; blood-pressure synergy unproven in human trials",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4). Aucune interaction pharmacocinétique ni pharmacodynamique cliniquement pertinente n'est documentée entre le cholécalciférol (vitamine D3) et le nébivolol. La vitamine D3 ne modifie pas les voies de clairance du nébivolol (glucuronoconjugaison et CYP2D6). Par ailleurs, bien que des revues narratives explorent le stress oxydatif et la dysfonction endothéliale dans l'hypertension, les méta-analyses d'essais randomisés ne montrent pas d'effet antihypertenseur synergique de la supplémentation en vitamine D3. Le suivi du traitement reste à discuter avec le médecin ou le pharmacien.",
  "verdict_en": "Rated NEUTRAL (severity 1/4). No clinically relevant pharmacokinetic or pharmacodynamic interaction is documented between cholecalciferol (vitamin D3) and nebivolol. Vitamin D3 does not meaningfully affect nebivolol clearance pathways (direct glucuronidation and CYP2D6). Although narrative reviews discuss oxidative stress and endothelial dysfunction in hypertension, randomized controlled trial meta-analyses show no reproducible blood-pressure-lowering synergy from vitamin D3 supplementation. Always discuss prescription therapy and supplements with a physician or pharmacist.",
  "mechanism_fr": "Le nébivolol (racémate d/l) combine un blocage sélectif β1 (isomère d) et une libération endothéliale de monoxyde d'azote via les récepteurs β3 (isomère l). Il est éliminé surtout par glucuronoconjugaison directe (ratio métabolite glucuronidé/inchangé élevé) et par oxydation dépendant du CYP2D6, dont les métaboliseurs lents voient l'AUC multipliée par ~15. La vitamine D3 est hydroxylée par CYP2R1/CYP27B1 et catabolisée par CYP24A1 (avec une implication mineure de CYP3A4 et une régulation intestinale de CYP3A4 via VDR). Elle n'inhibe ni n'induit le CYP2D6 ni la glucuronoconjugaison du nébivolol. Aucun risque de bradycardie additive, d'hypotension aiguë ou d'effet sérotoninergique n'est décrit.",
  "mechanism_en": "Racemic nebivolol pairs selective β1-blockade (d-isomer) with β3-mediated endothelial nitric oxide release (l-isomer). It is cleared mainly by direct glucuronidation and CYP2D6-dependent oxidation; CYP2D6 poor metabolizers show roughly 15-fold higher AUC, and CYP2D6 inhibitors increase exposure. Vitamin D3 undergoes hepatic 25-hydroxylation (e.g., CYP2R1) and renal CYP27B1/CYP24A1 processing, with minor CYP3A4 involvement and intestinal VDR-mediated CYP3A4 signaling. Vitamin D3 is not a clinically relevant inhibitor or inducer of CYP2D6 or nebivolol glucuronidation, and no additive bradycardia, acute hypotension, or serotonergic mechanism is identified.",
  "clinical_evidence_fr": "Aucun essai clinique humain ne teste directement la co-administration vitamine D3 + nébivolol ; la seule référence PubMed citant les deux termes (PMID 29618986) est une revue narrative sur les antioxydants dans l'hypertension. Les données de classe infirment une synergie tensionnelle fiable : une méta-analyse sur données individuelles (46 ECR, n=4 541 ; 27 essais IPD, n=3 092 ; PMID 25775274) rapporte un effet nul sur la PAS (-0,5 mm Hg, IC 95 % -1,3 à 0,4 ; P=0,27) et la PAD (+0,2 mm Hg, -0,3 à 0,7). L'essai randomisé Styrian chez des hypertendus carencés (2 800 UI/j × 8 sem., n=200 ; PMID 25801871) et une méta-analyse sur la fonction endothéliale (26 ECR, n=2 808 ; FMD +1,17 %, p=0,095 ; PMID 31653512) sont également non significatifs.",
  "clinical_evidence_en": "No human clinical trial directly tests vitamin D3 plus nebivolol co-administration; the sole PubMed hit mentioning both terms (PMID 29618986) is a narrative review on antioxidants in hypertension. Class-level RCTs refute consistent blood-pressure synergy: an individual-patient-data meta-analysis (46 RCTs, n=4,541; 27 IPD trials, n=3,092; PMID 25775274) found null effects on SBP (-0.5 mm Hg, 95% CI -1.3 to 0.4; P=0.27) and DBP (+0.2 mm Hg, -0.3 to 0.7). The Styrian RCT in hypertensive adults with low 25(OH)D (2,800 IU/day × 8 weeks, n=200; PMID 25801871) and an endothelial-function meta-analysis (26 RCTs, n=2,808; FMD% MD 1.17%, p=0.095; PMID 31653512) were likewise null.",
  "guidance_fr": "Pour un médicament sur ordonnance comme le nébivolol, toute modification ou ajout de complément doit être discuté avec votre médecin ou votre pharmacien. À des doses nutritionnelles usuelles, la vitamine D3 ne nécessite pas d'espacement spécifique vis-à-vis du nébivolol et ne remplace pas un traitement antihypertenseur. Signalez toutefois : une insuffisance rénale chronique (exposition au nébivolol multipliée par ~3), la prise concomitante d'inhibiteurs du CYP2D6 (fluoxétine, paroxétine, bupropion, duloxétine), ou l'association à un diurétique thiazidique et du calcium (risque d'hypercalcémie chez le sujet âgé, insuffisant rénal ou hyperparathyroïdien). Évitez de dépasser la limite supérieure tolérable adulte (100 µg / 4 000 UI/j, EFSA/NIH) sans avis médical.",
  "guidance_en": "Because nebivolol is a prescription medication, review any supplement initiation or dose change with your physician or pharmacist. At standard nutritional intakes, vitamin D3 requires no timing separation from nebivolol and does not substitute for antihypertensive therapy. Flag relevant context during clinical review: chronic kidney disease (~3-fold higher nebivolol AUC), concomitant CYP2D6 inhibitors (e.g., fluoxetine, paroxetine, bupropion, duloxetine), or co-prescribed thiazide diuretics with calcium (hypercalcemia risk in older adults, renal impairment, or hyperparathyroidism). Avoid exceeding the adult tolerable upper intake level (100 µg / 4,000 IU/day, EFSA/NIH) without medical supervision.",
  "pmids": [
    "29618986",
    "37849071",
    "28209351",
    "19443516",
    "25775274",
    "25801871",
    "31653512",
    "23307906"
  ],
  "refs": [
    {
      "label": "Hanif et al. (2023) — Clinical pharmacokinetics of nebivolol (Drug Metab Rev)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37849071/"
    },
    {
      "label": "Beveridge et al. (2015) — Vitamin D & BP IPD meta-analysis (JAMA Intern Med)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "Pilz et al. (2015) — Styrian Vitamin D Hypertension Trial (Hypertension)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25801871/"
    },
    {
      "label": "Pincombe et al. (2019) — Vitamin D & endothelial function meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31653512/"
    },
    {
      "label": "Robien et al. (2013) — Drug-vitamin D interactions review (Nutr Clin Pract)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Sorriento et al. (2018) — Antioxidant therapy in hypertension (Front Physiol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29618986/"
    }
  ]
}
```