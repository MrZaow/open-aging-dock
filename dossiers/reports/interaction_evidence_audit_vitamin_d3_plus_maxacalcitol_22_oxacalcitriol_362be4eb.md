<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_maxacalcitol_22_oxacalcitriol | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Maxacalcitol (22-oxacalcitriol)

**Classification:** `CAUTION` | **Severity:** `3 / 4` | **Pair Type:** OTC × Rx (Class-based pharmacodynamic overlap)

### 1. Direct vs. Indirect Human Evidence
PubMed searches found **no direct human clinical trials** evaluating OTC cholecalciferol (vitamin D3) combined with prescription maxacalcitol (22-oxacalcitriol, OCT). The three exact-term PubMed hits were a mouse periodontitis model (PMID 40898769), an in vitro human oral epithelial study (PMID 27356607), and a switch study replacing oral vitamin D3 analog therapy with IV maxacalcitol (PMID 12216479). This audit therefore integrates direct maxacalcitol safety data, VDRA class meta-analysis evidence, and indirect controlled trials combining cholecalciferol with another active VDR agonist.

### 2. Pharmacological Mechanism
- **Pharmacodynamic convergence (primary risk):** Cholecalciferol is converted hepatically to 25(OH)D and via 1α-hydroxylase to calcitriol (1,25[OH]2D3). Maxacalcitol is a synthetic active vitamin D3 analog acting directly on the **vitamin D receptor (VDR)**—administered IV for secondary hyperparathyroidism (SHPT) in hemodialysis and topically for psoriasis or palmoplantar pustulosis. Concurrent VDR activation drives additive intestinal calcium/phosphate absorption and PTH suppression, narrowing the margin against hypercalcemia, hyperphosphatemia, and vascular/soft-tissue calcification.
- **Pharmacokinetic profile:** No human CYP3A4 or P-gp interaction study exists for this pair. Preclinically, maxacalcitol shows **extremely low affinity for plasma vitamin D-binding protein (DBP)**, circulates bound nonspecifically to lipoproteins (chylomicrons, LDL), and undergoes rapid hepatic/biliary glucuronidation (PMID 8056745), making direct DBP displacement unlikely. Population PK-PD modeling in hemodialysis describes its action via a PTH/Ca feedback loop (PMID 34488237). Topically, maxacalcitol shows **higher skin permeation and lower hepatic metabolic clearance than calcipotriol** in rat and human skin/hepatocytes (PMID 27321871), explaining its greater systemic exposure risk.

### 3. Key Clinical Evidence
- **IV maxacalcitol calcemic risk:** In 92 hemodialysis patients switched from oral vitamin D3 analogs to IV maxacalcitol (Kasai et al., 2002; PMID 12216479), serum calcium-phosphorus concentrations rose significantly and **17/92 (18.5%) interrupted therapy for hypercalcemia**. In a 12-week double-blind Phase 3 RCT (n=255 Japanese hemodialysis patients; Akizawa et al., 2015; PMID 25363733), only **30.5%** on IV maxacalcitol (vs. 27.7% paricalcitol) achieved target iPTH without hypercalcemia.
- **VDRA class meta-analysis:** Across 31 RCTs (n=2,621) of VDRAs including maxacalcitol (Zhang et al., 2016; PMID 26812502), VDRAs increased **hypercalcemia risk >3-fold (RR 3.29, 95% CI 2.02–5.38)** and mildly elevated serum creatinine (WMD 7.03 μmol/L; non-SCr GFR subgroup showed no significant drop).
- **Topical systemic toxicity:** Although a palmoplantar pustulosis Phase III RCT (n=188; PMID 26282062) found adverse reaction rates comparable to placebo (11.6% vs. 9.7%), Ohigashi et al. (2003; PMID 14714959) documented **severe hypercalcemia with exacerbation of chronic renal failure** during topical 22-oxacalcitriol therapy in a psoriatic patient with diabetic nephropathy.
- **Monitored vitamin D3 repletion (not OTC stacking):** In the 13-week VitaDial RCT (n=55 hemodialysis patients; Massart et al., 2014; PMID 24856872), protocolized cholecalciferol (25,000 IU/week) raised 25(OH)D (61.5% vs. 7.4% ≥30 ng/mL, P<0.001) and 1,25(OH)2D (22.5 vs. 11 pg/mL, P<0.001) with similar hypercalcemia incidence vs. placebo. In a 16-week RCT of 60 hemodialysis patients on paricalcitol (Zheng et al., 2016; PMID 27827962), added cholecalciferol (5,000 IU/week) additively lowered iPTH and doubled hCAP-18 in 40% of patients (comparative hypercalcemia counts were not reported in the abstract).

### 4. Clinical Guidance (Physician/Pharmacist Discussion Only)
**Never add unsupervised OTC vitamin D3 (including multivitamins) during IV or topical maxacalcitol therapy.** Discuss any native vitamin D intake with the prescribing physician (nephrologist/dermatologist) or pharmacist, weighing renal function, treated skin area, lesion severity, and monitoring of serum calcium, phosphate, creatinine/eGFR, 25(OH)D, and intact PTH. Promptly evaluate hypercalcemia symptoms (polyuria, polydipsia, nausea, constipation, marked fatigue, confusion, muscle weakness).

```json
{
  "id": "vitamin_d3_plus_maxacalcitol_22_oxacalcitriol",
  "pair_a": "Vitamin D3",
  "pair_b": "Maxacalcitol (22-oxacalcitriol)",
  "interaction_type": "CAUTION",
  "severity": 3,
  "name_fr": "Vitamine D3 + Maxacalcitol (22-oxacalcitriol)",
  "name_en": "Vitamin D3 + Maxacalcitol (22-oxacalcitriol)",
  "subtitle_fr": "Activation additive du récepteur VDR : risque d'hypercalcémie, d'hyperphosphatémie et d'atteinte rénale sans suivi médical.",
  "subtitle_en": "Additive VDR activation: risk of hypercalcemia, hyperphosphatemia, and renal worsening without medical supervision.",
  "verdict_fr": "Prudence (sévérité 3/4) : aucun essai clinique humain direct n'a évalué l'association libre cholécalciférol (vitamine D3 OTC) + maxacalcitol (Rx). Les deux molécules activant le récepteur de la vitamine D (VDR), un cumul non encadré expose à un risque additif d'hypercalcémie, d'hyperphosphatémie et d'aggravation rénale, en particulier par voie intraveineuse (hémodialyse) ou topique étendue avec insuffisance rénale. Une réplétion ciblée en vitamine D3 chez des patients sous analogue actif du VDR ne relève que d'une prescription et d'un suivi biologique médicaux.",
  "verdict_en": "Caution (severity 3/4): no direct human clinical trial has evaluated unsupervised OTC cholecalciferol (vitamin D3) combined with prescription maxacalcitol (22-oxacalcitriol). Because both converge on the vitamin D receptor (VDR), unmonitored co-use creates an additive risk of hypercalcemia, hyperphosphatemia, and worsening renal function—especially with IV maxacalcitol (hemodialysis) or extensive topical use in renal impairment. Any vitamin D3 repletion alongside an active VDR analog belongs strictly under physician-directed lab monitoring.",
  "mechanism_fr": "Interaction pharmacodynamique de classe : le cholécalciférol est converti en 25(OH)D puis en calcitriol (1,25[OH]2D3), tandis que le maxacalcitol est un agoniste synthétique actif du VDR (injection IV dans l'hyperparathyroïdie secondaire ; topique cutané dans le psoriasis). Leur activation convergente du VDR augmente l'absorption intestinale du calcium et du phosphore et freine la PTH. Sur le plan pharmacocinétique, aucune étude clinique humaine CYP/P-gp n'est établie pour cette paire ; le maxacalcitol présente une affinité très faible pour la protéine DBP (transport lipoprotéique) et une glucuronoconjugaison biliaire rapide, limitant le risque de compétition directe sur la DBP. Toutefois, sa perméation cutanée supérieure et sa clairance hépatique plus lente que celles du calcipotriol favorisent une exposition systémique non négligeable en usage topique.",
  "mechanism_en": "Class-based pharmacodynamic interaction: cholecalciferol is converted to 25(OH)D and then active calcitriol (1,25[OH]2D3), whereas maxacalcitol is a synthetic active VDR agonist (IV for secondary hyperparathyroidism; topical for psoriasis). Convergent VDR activation enhances intestinal calcium and phosphate absorption and suppresses PTH. Pharmacokinetically, no human CYP/P-gp interaction study exists for this exact pair; unlike calcitriol, maxacalcitol binds plasma vitamin D-binding protein (DBP) very weakly, circulates via lipoproteins, and undergoes rapid biliary glucuronidation (making direct DBP displacement unlikely). However, higher skin permeation and slower hepatic clearance than calcipotriol allow clinically meaningful systemic exposure after topical application.",
  "clinical_evidence_fr": "Aucun essai direct ne teste cholécalciférol + maxacalcitol. Les données directes montrent un risque hypercalcémiant réel du maxacalcitol : chez 92 hémodialysés passés en IV, 18,5 % (17/92) ont arrêté pour hypercalcémie (PMID 12216479) ; en phase 3 (n=255), seuls 30,5 % sous maxacalcitol IV ont atteint la cible d'iPTH sans hypercalcémie (PMID 25363733). Une méta-analyse de 31 ECR (n=2 621) sur les activateurs du VDR (dont le maxacalcitol) retrouve un RR d'hypercalcémie de 3,29 (IC95 % 2,02–5,38) (PMID 26812502). En topique, une hypercalcémie sévère avec aggravation rénale est décrite chez un patient psoriasique néphropathe (PMID 14714959). Indirectement, en hémodialyse suivie, la réplétion en cholécalciférol (VitaDial, n=55) n'a pas accru l'hypercalcémie vs placebo (PMID 24856872), et son ajout au paricalcitol (n=60) a réduit l'iPTH de façon additive (PMID 27827962).",
  "clinical_evidence_en": "No direct trial tests cholecalciferol plus maxacalcitol. Direct data confirm calcemic risk with maxacalcitol: among 92 hemodialysis patients switched to IV maxacalcitol, 18.5% (17/92) stopped due to hypercalcemia (PMID 12216479); in a Phase 3 RCT (n=255), only 30.5% met target iPTH without hypercalcemia (PMID 25363733). A meta-analysis of 31 RCTs (n=2,621) of VDRAs (including maxacalcitol) reported hypercalcemia RR 3.29 (95% CI 2.02–5.38) and mild creatinine elevation (PMID 26812502). Topically, severe hypercalcemia with worsening renal failure occurred in a psoriatic patient with diabetic nephropathy (PMID 14714959). Indirectly, in monitored dialysis RCTs, cholecalciferol repletion (VitaDial, n=55) showed similar hypercalcemia vs placebo (PMID 24856872), and adding it to paricalcitol (n=60) additively lowered iPTH and increased cathelicidin (PMID 27827962).",
  "guidance_fr": "Ne jamais ajouter ni augmenter de la vitamine D3 en vente libre sous traitement par maxacalcitol (IV ou topique) sans avis médical préalable. En parler impérativement avec le médecin prescripteur (néphrologue ou dermatologue) ou le pharmacien avant toute supplémentation, y compris dans les multivitamines. La décision d'une éventuelle réplétion en vitamine D native repose sur le bilan clinique individuel (fonction rénale, surface cutanée traitée, lésions inflammatoires, comorbidités) et la surveillance biologique (calcémie, phosphorémie, créatinine/DFGe, 25[OH]D, PTH intacte). Consulter rapidement en cas de signes d'hypercalcémie : soif intense, polyurie, nausées, constipation, fatigue marquée, confusion ou faiblesse musculaire.",
  "guidance_en": "Do not initiate or increase over-the-counter vitamin D3 supplements while using prescription maxacalcitol (IV or topical) without prior medical approval. Discuss any vitamin D3 intake—including multivitamins—with the prescribing physician (nephrologist or dermatologist) or pharmacist first. Whether targeted native vitamin D repletion is appropriate depends strictly on individualized clinical assessment (renal function, treated body surface area, lesion severity, comorbidities) and laboratory monitoring (serum calcium, phosphate, creatinine/eGFR, 25[OH]D, intact PTH). Seek prompt medical evaluation for hypercalcemia warning signs such as excessive thirst, frequent urination, nausea, constipation, marked fatigue, confusion, or muscle weakness.",
  "pmids": [
    "25363733",
    "12216479",
    "26812502",
    "14714959",
    "27321871",
    "8056745",
    "27827962",
    "24856872"
  ],
  "refs": [
    {
      "label": "Akizawa et al. (2015) — IV paricalcitol vs maxacalcitol Phase 3 RCT (SHPT, HD)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25363733/"
    },
    {
      "label": "Kasai et al. (2002) — IV maxacalcitol switch & hypercalcemia (n=92 HD)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12216479/"
    },
    {
      "label": "Zhang et al. (2016) — VDRAs meta-analysis (31 RCTs, hypercalcemia RR 3.29)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26812502/"
    },
    {
      "label": "Ohigashi et al. (2003) — Topical 22-oxacalcitriol severe hypercalcemia & CKD case",
      "url": "https://pubmed.ncbi.nlm.nih.gov/14714959/"
    },
    {
      "label": "Hosomi et al. (2016) — Topical VD3 analogues permeation & hepatic clearance",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27321871/"
    },
    {
      "label": "Zheng et al. (2016) — Cholecalciferol + paricalcitol RCT in HD patients",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27827962/"
    }
  ]
}
```