<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_hydroxyzine_generalized_anxiety_disorder | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Verdict
**Classification: `NEUTRAL` (Severity 1/4 — Mild/Benign).**
No clinically significant pharmacokinetic (PK) or pharmacodynamic (PD) interaction is established between over-the-counter **vitamin D3 (cholecalciferol)** and prescription **hydroxyzine** used for **generalized anxiety disorder (GAD)**. Direct PubMed literature searches returned zero human trials, pharmacokinetic studies, or case reports evaluating this exact combination (the single overlapping search hit, PMID 29149414, is an unrelated oncology review of TCTP). Neither synergy nor adverse interaction has been clinically demonstrated for the pair.

### Pharmacokinetic Assessment (ADH / CYP3A4 / Activation)
- **Hydroxyzine clearance:** Cytosolic hepatic **alcohol dehydrogenase (ADH)** plays a critical role in metabolizing hydroxyzine (PMID 33415501), oxidizing its alcohol side chain to the active carboxylic acid metabolite cetirizine. Cytochrome P450 enzymes (CYP3A4/5) represent a secondary pathway.
- **Vitamin D3 metabolism & VDR cross-talk:** Cholecalciferol undergoes hepatic 25-hydroxylation (primarily CYP2R1) and renal 1-alpha-hydroxylation (CYP27B1) to form active calcitriol. While calcitriol-bound VDR can modulate CYP3A4 expression in experimental settings, the systematic review by Robien et al. of 109 human reports (PMID 23307906) notes that clinical evidence for CYP3A4-mediated drug–vitamin D interactions (such as decreased atorvastatin concentrations) remains low-quality and inconclusive, requiring stronger trials.
- **Absorption/chelation:** No gastrointestinal absorption interference, transporter conflict, or chelation mechanism connects fat-soluble cholecalciferol with hydroxyzine.

### Pharmacodynamic Assessment & GAD Evidence
- **CNS / cardiac overlap:** At standard nutritional intakes, vitamin D3 lacks sedative, anticholinergic, or hERG-blocking properties and does not potentiate hydroxyzine-induced drowsiness or QT prolongation.
- **Anxiety / GAD evidence nuance:** A small two-group study in vitamin D-deficient GAD patients (n = 30; 15 per group, PMID 31478182) reported improved GAD-7 scores, higher serotonin, and lower neopterin after adding weekly 50,000 IU vitamin D for 3 months to unspecified standard of care. A systematic review of 20 RCTs (n = 2,256, PMID 35156551) described limited adjuvant vitamin D evidence for anxiety symptoms. Importantly, **neither evaluated hydroxyzine specifically**, and the international **WFSBP/CANMAT Taskforce guidelines** (PMID 35311615) explicitly state that no nutraceutical evaluated for anxiety disorders (aside from NAC in OCD-related disorders) has sufficient Grade A evidence for routine clinical recommendation. Therefore, classifying this pair as `SYNERGY` would overstate preliminary, non-drug-specific deficiency-repletion data.

### Independent Safety Precautions (Physician / Pharmacist Discussion Only)
- **Hydroxyzine (Rx):** Pharmacovigilance data (59 reports, 1955–2016) and patch-clamp hERG assays characterize hydroxyzine as carrying a **conditional risk of QT prolongation and torsade de pointes** (PMID 28480041), primarily when combined with cardiovascular disease, electrolyte abnormalities, or arrhythmogenic co-medications. EMA Article 31 risk-minimization measures restrict adult dosing to the lowest effective dose (max 100 mg/day) for the shortest possible duration and advise avoiding use in older adults (max 50 mg/day if unavoidable). Consistent with this, the 2025 Harvard South Shore GAD algorithm advises caution with hydroxyzine in older patients (PMID 39352792).
- **Vitamin D3 (OTC):** The **EFSA NDA Panel (2023)** maintained the tolerable upper intake level (UL) at **100 µg/day (4,000 IU/day)** for adults (including pregnancy/lactation) and adolescents aged 11–17 years, and 50 µg/day for children aged 1–10 years, based on persistent hypercalciuria as the critical endpoint (PMID 37560437).
- **Clinical framing:** Patients should not start, stop, or adjust prescription hydroxyzine or high-dose vitamin D3 independently. Serum 25(OH)D testing and a medication/cardiac-risk review (including concomitant QT-prolonging drugs and electrolytes) should be coordinated with a prescribing physician or pharmacist.

### Evidence Limits
This audit relies on class-level PK/safety literature and non-hydroxyzine-specific GAD vitamin D studies because no dedicated randomized controlled trial or human PK crossover study has examined cholecalciferol coadministered with hydroxyzine.

```json
{
  "id": "vitamin_d3_plus_hydroxyzine_generalized_anxiety_disorder",
  "pair_a": "Vitamin D3",
  "pair_b": "Hydroxyzine (generalized anxiety disorder)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Hydroxyzine (trouble anxieux généralisé)",
  "name_en": "Vitamin D3 + Hydroxyzine (Generalized Anxiety Disorder)",
  "subtitle_fr": "Aucune interaction clinique directe établie ; les précautions cardiaques de l'hydroxyzine et le statut vitaminique D s'évaluent séparément.",
  "subtitle_en": "No established direct clinical interaction; hydroxyzine cardiac precautions and vitamin D status are evaluated independently.",
  "verdict_fr": "Neutre (sévérité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique cliniquement significative n'est établie entre la vitamine D3 (cholécalciférol) et l'hydroxyzine. Aucun essai clinique humain n'a spécifiquement évalué cette association dans le trouble anxieux généralisé (TAG). Une supplémentation vitaminique D ne renforce ni ne remplace de façon démontrée un anxiolytique prescrit. Les deux produits conservent toutefois leurs précautions propres, à discuter avec le médecin ou le pharmacien.",
  "verdict_en": "Neutral (severity 1/4): no clinically significant pharmacokinetic or pharmacodynamic interaction is established between vitamin D3 (cholecalciferol) and hydroxyzine. No human clinical trial has specifically evaluated this combination in generalized anxiety disorder (GAD). Vitamin D supplementation is not proven to potentiate or replace a prescribed anxiolytic. Both agents nevertheless retain their independent safety precautions, to be reviewed with a physician or pharmacist.",
  "mechanism_fr": "Sur le plan pharmacocinétique, l'hydroxyzine est majoritairement transformée dans le foie en son métabolite actif cétirizine via l'alcool déshydrogénase (ADH) cytosolique, et de façon secondaire par CYP3A4/5. Le cholécalciférol (vitamine D3) est activé par CYP2R1/CYP27B1 ; bien que le récepteur de la vitamine D (VDR) puisse moduler l'expression de CYP3A4 dans certains modèles, les revues systématiques chez l'humain restent non concluantes pour les substrats CYP3A4 et ne signalent aucun impact clinique sur l'hydroxyzine. Sur le plan pharmacodynamique, la vitamine D3 n'exerce ni effet sédatif ni blocage direct des canaux hERG aux apports nutritionnels courants, tandis que l'hydroxyzine agit comme antihistaminique H1 central avec risque conditionnel d'allongement du QT.",
  "mechanism_en": "Pharmacokinetically, hydroxyzine is largely oxidized in the liver to its active metabolite cetirizine via cytosolic alcohol dehydrogenase (ADH), with CYP3A4/5 representing a minor secondary route. Cholecalciferol (vitamin D3) is activated via CYP2R1/CYP27B1; although the vitamin D receptor (VDR) can modulate CYP3A4 expression experimentally, human systematic reviews remain inconclusive for CYP3A4 substrates and document no clinical effect on hydroxyzine. Pharmacodynamically, vitamin D3 has no sedative effect and does not block hERG channels at standard intakes, whereas hydroxyzine acts as a central H1-antihistamine with conditional QT-prolongation risk.",
  "clinical_evidence_fr": "La recherche directe sur PubMed ne retrouve aucun essai humain ni série de cas évaluant l'association vitamine D3 + hydroxyzine dans le TAG (le seul résultat croisé concerne une revue oncologique sur TCTP sans lien clinique). Une revue systématique de 109 études sur les interactions médicaments–vitamine D conclut que les données sur CYP3A4 demeurent limitées et incertaines. Concernant le TAG, une petite étude (n = 30 ; 15 par bras) chez des patients déficients en vitamine D a observé une amélioration des scores GAD-7 avec 50 000 UI/semaine ajoutées au traitement habituel (médicament non précisé), et une revue de 20 ECR décrit un intérêt adjuvant limité. Cependant, les recommandations WFSBP/CANMAT jugent les preuves insuffisantes pour recommander la vitamine D en routine dans les troubles anxieux.",
  "clinical_evidence_en": "Direct PubMed searching yields no human trial or case series evaluating vitamin D3 plus hydroxyzine in GAD (the sole overlapping hit is an unrelated oncology review on TCTP). A systematic review of 109 drug–vitamin D reports concludes that clinical data regarding CYP3A4 substrates remain limited and uncertain. Regarding GAD, a small two-group study (n = 30; 15 per group) in vitamin D-deficient patients reported improved GAD-7 scores when weekly 50,000 IU vitamin D was added to unspecified standard care, and a systematic review of 20 RCTs noted limited adjuvant anxiety evidence. However, WFSBP/CANMAT guidelines conclude no nutraceutical, including vitamin D, has sufficient Grade A evidence for routine use in anxiety disorders.",
  "guidance_fr": "Tout ajustement de l'hydroxyzine (médicament sur prescription) ou ajout de vitamine D3 doit être discuté avec un médecin ou un pharmacien, sans modifier de traitement prescrit seul. L'hydroxyzine comporte un risque conditionnel d'allongement du QT et de torsades de pointes (en particulier avec cardiopathie, troubles électrolytiques ou co-médications arythmogènes) : les autorités européennes (EMA) limitent son usage à la dose minimale efficace et déconseillent son emploi chez les personnes âgées. Pour la vitamine D3, un dosage de la 25(OH)D oriente l'opportunité d'une supplémentation ; l'EFSA maintient une limite supérieure de sécurité (UL) de 100 µg/j (4 000 UI/j) chez l'adulte afin d'éviter l'hypercalciurie et l'hypercalcémie.",
  "guidance_en": "Any adjustment to prescription hydroxyzine or addition of vitamin D3 should be discussed strictly with a physician or pharmacist, without altering prescribed therapy independently. Hydroxyzine carries a conditional risk of QT prolongation and torsade de pointes (notably with cardiovascular disease, electrolyte imbalance, or QT-prolonging co-medications); EMA guidance advises the lowest effective dose for the shortest duration and cautions against use in older adults. For vitamin D3, checking serum 25(OH)D helps guide whether supplementation is appropriate; EFSA sets a tolerable upper intake level (UL) of 100 µg/day (4,000 IU/day) for adults to avoid persistent hypercalciuria and hypercalcemia.",
  "pmids": [
    "33415501",
    "23307906",
    "28480041",
    "39352792",
    "35311615",
    "35156551",
    "31478182",
    "37560437"
  ],
  "refs": [
    {
      "label": "Di et al. (2021) AAPS J — ADH Metabolism Including Hydroxyzine (PMID 33415501)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33415501/"
    },
    {
      "label": "Robien et al. (2013) Nutr Clin Pract — Drug-Vitamin D Systematic Review (PMID 23307906)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Schlit et al. (2017) Pharmacol Res Perspect — Hydroxyzine QT/TdP Review (PMID 28480041)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28480041/"
    },
    {
      "label": "Sarris et al. (2022) WFSBP/CANMAT Nutraceutical Guidelines (PMID 35311615)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35311615/"
    },
    {
      "label": "Borges-Vieira et al. (2023) Nutr Neurosci — Vitamin D & Anxiety RCTs (PMID 35156551)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35156551/"
    },
    {
      "label": "EFSA NDA Panel (2023) EFSA J — Vitamin D Tolerable Upper Intake Level (PMID 37560437)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    }
  ]
}
```