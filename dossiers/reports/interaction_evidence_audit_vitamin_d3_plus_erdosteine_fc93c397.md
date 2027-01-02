<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_erdosteine | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Erdosteine (OTC×Rx)

### 1. Verdict & Classification
- **Classification:** `NEUTRAL` — **Severity:** `1 / 4` (no known clinical incompatibility or adverse interaction).
- **Direct Evidence Status:** Live PubMed (`esearch.fcgi` / `esummary.fcgi`) and Europe PMC screening retrieved only **one** article mentioning both terms (`PMID 22963552`, Biswas & Hwang, *Curr Med Chem* 2013), a broad narrative review listing thiol mucolytics and vitamin D separately among oxidative-stress-modulating strategies in COPD. **Zero** human randomized controlled trials, observational studies, or pharmacokinetic interaction trials have directly tested co-administration of cholecalciferol (vitamin D3) and erdosteine.

### 2. Pharmacokinetic Profile & Interaction Potential
- **Vitamin D3 (cholecalciferol, PubChem CID 5280795, `C27H44O`, MW 384.6 g/mol):** Fat-soluble secosteroid undergoing hepatic hydroxylation predominantly via CYP2R1 to 25-hydroxyvitamin D [25(OH)D], tissue-specific 1α-hydroxylation to active 1,25(OH)2D, and downstream genomic/non-genomic VDR signaling (`PMID 32911795`).
- **Erdosteine (PubChem CID 65632, `C8H11NO4S2`, MW 249.3 g/mol):** Oral thiol-based prodrug bearing two blocked sulfhydryl groups released via first-pass metabolism into three active metabolites, notably the ring-opened active metabolite M1 / MET 1 (`PMID 8957158`, `PMID 33025535`).
- **PK Assessment:** No chelation, micellar malabsorption, protein-binding displacement, P-glycoprotein clash, or CYP2R1/CYP27B1/CYP24A1 modulation linking erdosteine to vitamin D3 is documented in the audited literature. (Note that confirmed clinical co-administration PK benefit of erdosteine has been shown with amoxicillin — higher sputum antibiotic concentration in chronic bronchitis, `PMID 8957158` — not with vitamin D3.)

### 3. Pharmacodynamic Profile & Independent Clinical Evidence
Although both agents are studied in respiratory diseases such as chronic obstructive pulmonary disease (COPD), their mechanisms are distinct and **synergy remains unproven**:
- **Erdosteine (Rx mucolytic/antioxidant):** Exhibits mucolytic, free-radical-scavenging, anti-inflammatory, and antibacterial properties (`PMID 8957158`, `PMID 33025535`). In the 12-month RESTORE RCT (`n = 445` ITT, GOLD II/III COPD, `PMID 29025888`), oral erdosteine 300 mg twice daily added to usual COPD care reduced overall exacerbation rate by 19.4% (0.91 vs 1.13 exacerbations/patient/year, `p = 0.01`) — driven by mild events (−57.1%, `p = 0.002`; moderate/severe difference NS, `p = 0.054`) — and shortened exacerbation duration by 24.6% (9.55 vs 12.63 days, `p = 0.023`), with overall adverse event incidence similar to placebo. A 2018 meta-analysis (`10 studies`, `n = 1,278`, `PMID 29233650`) similarly reported improved symptom scores and reduced COPD exacerbation and hospitalization risk.
- **Vitamin D3 (OTC micronutrient/prohormone):** Regulates calcium-bone homeostasis and innate/adaptive immune signaling via VDR (`PMID 32911795`). In an IPD meta-analysis of COPD RCTs (`469/472` patients across 3 RCTs, `PMID 30630893`), vitamin D did **not** significantly reduce overall moderate/severe exacerbations (aIRR 0.94, 95% CI 0.78–1.13), but substantially lowered events in patients with baseline 25(OH)D < 25 nmol/L (aIRR 0.55, 95% CI 0.36–0.84; `p` for interaction = 0.015), without excess serious adverse events (aOR 1.16, 95% CI 0.76–1.75). Furthermore, the updated 2025 stratified aggregate-data meta-analysis of acute respiratory infections (`40 RCTs`, `n = 61,589`, `PMID 39993397`) found no statistically significant overall protection (OR 0.94, 95% CI 0.88–1.00, `p = 0.057`, `I² = 26.4%`; Egger's `p = 0.0020`), with no significant effect modification by baseline status or dosing regimen and neutral serious adverse event risk (OR 0.96, 95% CI 0.90–1.04).
- **Safety Profile:** No overlapping bleeding, serotonergic, electrolyte, renal, or hepatic toxicity is identified between standard physiological vitamin D3 status maintenance and erdosteine (whose reported adverse effects are primarily mild gastrointestinal complaints, `PMID 8957158`).

### 4. Clinical Guidance (Physician / Pharmacist Discussion)
Because erdosteine is a prescription medication in many jurisdictions and vitamin D3 needs depend on individual 25(OH)D status, patients should **review any co-administration with their prescribing physician or pharmacist**. Do not substitute either agent for standard guideline-directed respiratory therapy, avoid unsupervised high-dose vitamin D3 (risk of hypercalcemia), and report persistent gastrointestinal discomfort or worsening respiratory symptoms promptly.

```json
{
  "id": "vitamin_d3_plus_erdosteine",
  "pair_a": "Vitamin D3",
  "pair_b": "Erdosteine",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Erdostéine",
  "name_en": "Vitamin D3 + Erdosteine",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou clinique documentée ; compatibilité théorique, synergie combinée non démontrée chez l'humain.",
  "subtitle_en": "No documented pharmacokinetic or clinical interaction; theoretically compatible, combined human synergy unproven.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) : aucune interaction pharmacocinétique ni pharmacodynamique défavorable n'est rapportée entre la vitamine D3 (cholécalciférol) et l'erdostéine dans la littérature PubMed vérifiée. Bien que ces deux molécules soient étudiées séparément dans les pathologies respiratoires chroniques (notamment la BPCO), aucun essai clinique humain n'a évalué leur administration conjointe ni démontré une synergie réelle. Comme l'erdostéine relève de la prescription médicale dans de nombreux pays, toute association doit être validée avec le médecin ou le pharmacien.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4): no pharmacokinetic or adverse pharmacodynamic interaction between vitamin D3 (cholecalciferol) and erdosteine is reported in the verified PubMed literature. Although both agents are studied separately in chronic respiratory conditions (notably COPD), no human clinical trial has directly evaluated their co-administration or demonstrated true synergistic efficacy. Because erdosteine is a prescription agent in many jurisdictions, combining them should be discussed with a physician or pharmacist.",
  "mechanism_fr": "Leurs voies de métabolisation et d'action sont distinctes. La vitamine D3 (cholécalciférol, liposoluble) subit une hydroxylation hépatique principalement via CYP2R1 en 25(OH)D, puis une activation tissulaire par la 1α-hydroxylase menant aux effets génomiques et non génomiques du récepteur VDR (PMID 32911795). L'erdostéine (prodrogue thiolique hydrophile) libère deux groupements sulfhydryles bloqués par métabolisme de premier passage en trois métabolites actifs, dont M1 (MET 1), exerçant un effet mucolytique, antioxydant et anti-inflammatoire (PMID 8957158, 33025535). Aucune interférence d'absorption, chélation, ni interaction CYP/transporteur entre ces deux composés n'est documentée.",
  "mechanism_en": "Their metabolic and pharmacological pathways are distinct. Vitamin D3 (cholecalciferol, fat-soluble) undergoes hepatic hydroxylation predominantly via CYP2R1 to 25(OH)D and tissue-specific 1α-hydroxylation driving genomic and non-genomic VDR signaling (PMID 32911795). Erdosteine (a hydrophilic thiol prodrug) releases two blocked sulfhydryl groups via first-pass metabolism into three active metabolites, notably ring-opened M1 (MET 1), providing mucolytic, antioxidant, and anti-inflammatory activity (PMID 8957158, 33025535). No absorption interference, chelation, or CYP/transporter interaction linking the two compounds is documented.",
  "clinical_evidence_fr": "Une seule référence PubMed mentionne les deux termes (PMID 22963552) : une revue narrative sur le stress oxydant dans la BPCO citant séparément les mucolytiques thioliques et la vitamine D, sans essai de co-administration. Séparément, dans l'essai RESTORE (n = 445, BPCO GOLD II/III, PMID 29025888), l'erdostéine a réduit le taux d'exacerbations de 19,4 % (0,91 vs 1,13/an, p = 0,01 ; surtout légères, −57,1 %) et leur durée de 24,6 % (p = 0,023), résultat conforté par une méta-analyse (10 études, n = 1 278, PMID 29233650). Pour la vitamine D, la méta-analyse IPD dans la BPCO (PMID 30630893) montre un bénéfice uniquement en carence sévère < 25 nmol/L (aIRR 0,55, IC95 % 0,36–0,84 ; global NS aIRR 0,94). En prévention des infections respiratoires aiguës, la méta-analyse 2025 (40 ECR, n = 61 589, PMID 39993397) est non significative (OR 0,94, IC95 % 0,88–1,00, p = 0,057).",
  "clinical_evidence_en": "Only one PubMed record mentions both terms (PMID 22963552): a narrative review of COPD oxidative stress discussing thiol mucolytics and vitamin D separately, with no co-administration trial. Independently, in the RESTORE RCT (n = 445, GOLD II/III COPD, PMID 29025888), erdosteine reduced overall exacerbation rate by 19.4% (0.91 vs 1.13/year, p = 0.01; driven by mild events, −57.1%) and duration by 24.6% (p = 0.023), supported by a 2018 meta-analysis (10 studies, n = 1,278, PMID 29233650). For vitamin D, the COPD IPD meta-analysis (PMID 30630893) showed benefit only at baseline 25(OH)D < 25 nmol/L (aIRR 0.55, 95% CI 0.36–0.84; overall NS aIRR 0.94). For acute respiratory infections, the 2025 meta-analysis (40 RCTs, n = 61,589, PMID 39993397) found no statistically significant protection (OR 0.94, 95% CI 0.88–1.00, p = 0.057).",
  "guidance_fr": "Discussion recommandée avec le médecin prescripteur ou le pharmacien avant toute association, l'erdostéine étant un médicament sur prescription dans plusieurs pays. Ne pas utiliser ces deux agents comme substitut à un traitement respiratoire de fond prescrit. Pour la vitamine D3, privilégier une évaluation du statut sérique en 25(OH)D afin d'éviter toute supplémentation excessive non suivie (risque d'hypercalcémie). L'erdostéine présente généralement une bonne tolérance, avec surtout des troubles digestifs légers (PMID 8957158) ; consulter en cas de symptômes digestifs persistants ou d'aggravation respiratoire. Aucune posologie individuelle n'est recommandée ici.",
  "guidance_en": "Discuss any co-administration with the prescribing physician or pharmacist, as erdosteine is a prescription medicine in many countries. Neither agent replaces guideline-directed respiratory maintenance therapy. For vitamin D3, consider evaluating baseline serum 25(OH)D status with a clinician to avoid unsupervised excessive intake and hypercalcemia risk. Erdosteine is generally well tolerated, with mostly mild gastrointestinal adverse events (PMID 8957158); seek medical advice for persistent gastrointestinal symptoms or worsening respiratory status. No personal dosing advice is provided here.",
  "pmids": [
    "22963552",
    "8957158",
    "33025535",
    "29025888",
    "29233650",
    "30630893",
    "39993397",
    "32911795"
  ],
  "refs": [
    {
      "label": "PubMed 22963552 — Biswas & Hwang (Curr Med Chem, 2013)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22963552/"
    },
    {
      "label": "PubMed 29025888 — Dal Negro et al., RESTORE RCT (Eur Respir J, 2017)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29025888/"
    },
    {
      "label": "PubMed 30630893 — Jolliffe et al., COPD IPD Meta-Analysis (Thorax, 2019)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30630893/"
    },
    {
      "label": "PubMed 39993397 — Jolliffe et al., ARI Meta-Analysis (Lancet Diabetes Endocrinol, 2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39993397/"
    },
    {
      "label": "PubChem — Erdosteine (CID 65632)",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/Erdosteine"
    },
    {
      "label": "PubChem — Cholecalciferol / Vitamin D3 (CID 5280795)",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/Cholecalciferol"
    }
  ]
}
```