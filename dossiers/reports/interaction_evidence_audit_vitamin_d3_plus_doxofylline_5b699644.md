<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_doxofylline | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Doxofylline (OTC × Rx)

**Classification:** `NEUTRAL` — **Severity:** `1 / 4` (no documented direct interaction; standard clinician oversight for Rx polypharmacy)

### 1. Direct Evidence Screen
Live NCBI PubMed querying for `(doxofylline) AND ("vitamin D" OR cholecalciferol OR calcitriol OR ergocalciferol)` returned **0 records** (`count: 0`). A broader Europe PMC query similarly yielded **0 title/abstract matches**. Accordingly, no clinical trial, pharmacokinetic interaction study, or case report directly establishes either a harmful interaction or a synergistic benefit for this specific pair.

### 2. Pharmacokinetic Evaluation
- **Doxofylline** is a 7-(1,3-dioxolan-2-ylmethyl)xanthine bronchodilator developed to overcome the narrow therapeutic index and extensive drug-drug interaction (DDI) burden of theophylline. Oral administration in chronic bronchitis yields a mean elimination half-life of `7.01 ± 0.80 h` (peak `15.21 ± 1.73 µg/mL`; IV half-life `1.83 ± 0.37 h`) with notable inter-subject variability (Bologna et al., 1990; PMID 2227075). Minor metabolites detected in human plasma include theophylline-7-acetic acid and etofylline (Fang et al., 2019; PMID 31181483). Across clinical reviews, doxofylline consistently exhibits minimal DDIs relative to theophylline and does not require routine serum concentration monitoring (Matera et al., 2017, PMID 29255355; Cazzola & Matera, 2020, PMID 32094104; Covantsev et al., 2025, PMID 41089433).
- **Vitamin D3 (cholecalciferol)** is a fat-soluble prohormone requiring sequential hydroxylation; reviewed human drug-vitamin D interactions chiefly concern **CYP3A4** modulation (e.g., atorvastatin interplay) and intestinal absorption interference, rather than xanthine pathways (Robien et al., 2013, PMID 23307906; Kupisz-Urbańska et al., 2021, PMID 33920130; Virtanen, 2026, PMID 42850721).
- **Overlap assessment:** While absence of a dedicated human DDI trial means a subtle metabolic effect cannot be mathematically excluded, no clinically recognized CYP3A4, P-gp, protein-binding displacement, or gastrointestinal chelation conflict links these two agents.

### 3. Pharmacodynamic & Safety Evaluation
- **Calcium homeostasis & cardiac risk:** Preclinical evidence indicates that, unlike theophylline, doxofylline does **not** mobilize intracellular calcium stores or interfere with calcium influx (Franzone et al., 1991; PMID 1960014), lowering concern for additive calcium-linked excitability when vitamin D3 is supplemented. (Note: literature accounts vary on doxofylline's exact PDE and adenosine receptor affinities versus β2-adrenoceptor activity; Matera et al., 2017 vs. Covantsev et al., 2025.)
- **Respiratory outcomes (Synergy check):** Although doxofylline improves asthma outcomes compared with theophylline (Rogliani et al., 2019; 4 RCTs, n = 696, AE RR 0.76, 95% CI 0.59–0.99; PMID 31388422), adjunctive **vitamin D3** has **not** shown broad exacerbation prevention. In Lung VITAL (n = 3632; 1977 COPD, 1654 asthma; vitamin D3 2000 IU/d over 5 years), supplementation did not reduce COPD exacerbations (rate ratio 1.10; 95% CI 0.93–1.29) or FEV1 decline in unselected adults (Gold et al., 2025; PMID 39922497). A 2025 review noted benefit mainly in severe deficiency (`25(OH)D < 10 ng/mL`; p = 0.006 in one meta-analysis; Rocha et al., 2025; PMID 40161173), and a 2022 meta-analysis (11 COPD RCTs, n = 1183; 19 asthma RCTs, n = 2025) reported biomarker/spirometric shifts without exacerbation reduction (Wang et al., 2022; PMID 36520525). One small retrospective study (n = 114) pairing vitamin D with budesonide/formoterol and **theophylline sodium glycinate** (not doxofylline) cannot support a synergy claim for doxofylline (Ni et al., 2024; PMID 39092061).
- **Additive toxicity:** No additive bleeding, serotonergic, renal, or hepatic toxicity is documented between vitamin D3 and doxofylline. As Kupisz-Urbańska et al. (2021; PMID 33920130) emphasize for multimorbid older adults, absence of hard evidence does not exclude context-dependent risks from co-prescribed drugs (e.g., thiazide diuretics with calcium + vitamin D causing hypercalcemia, per Robien et al., 2013).

### 4. Practical Physician/Pharmacist Discussion Points
- Confirm vitamin D3 use alongside prescription doxofylline with the prescribing clinician or pharmacist; do not alter prescription therapy independently.
- Assess full medication profile for actual vitamin D interactors (thiazide diuretics plus calcium, systemic/inhaled corticosteroids affecting bone health, or potent CYP3A4 modulators).
- Consider discussing whether baseline `25(OH)D` testing (and serum calcium when indicated) is clinically warranted rather than empirical supplementation.

```json
{
  "id": "vitamin_d3_plus_doxofylline",
  "pair_a": "Vitamin D3",
  "pair_b": "Doxofylline",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Doxofylline",
  "name_en": "Vitamin D3 + Doxofylline",
  "subtitle_fr": "Aucune interaction clinique directe documentée ; association a priori compatible sous suivi médical",
  "subtitle_en": "No documented direct clinical interaction; generally compatible under clinician oversight",
  "verdict_fr": "Neutre (sévérité 1/4) — aucune interaction pharmacocinétique ou pharmacodynamique directe n'est documentée chez l'humain entre la vitamine D3 (cholécalciférol) et la doxofylline (0 résultat PubMed direct). Contrairement à la théophylline, la doxofylline présente un profil d'interactions médicamenteuses nettement réduit et une fenêtre thérapeutique plus large. Toutefois, les preuves humaines sont insuffisantes pour revendiquer une synergie respiratoire directe hors carence sévère en vitamine D. La co-administration reste un sujet à valider avec le médecin ou le pharmacien au regard du terrain et des autres traitements respiratoires.",
  "verdict_en": "Neutral (severity 1/4) — no direct human pharmacokinetic or pharmacodynamic interaction is documented between vitamin D3 (cholecalciferol) and doxofylline (0 direct PubMed hits). Unlike theophylline, doxofylline exhibits substantially fewer drug-drug interactions and a wider therapeutic window. However, human evidence does not establish direct respiratory synergy for asthma or COPD exacerbations beyond correcting severe vitamin D deficiency. Because doxofylline is a prescription bronchodilator, confirm suitability and any monitoring needs with the prescribing physician or pharmacist.",
  "mechanism_fr": "La doxofylline est une méthylxanthine substituée en position 7 par un groupement dioxolane, distincte de la théophylline : les revues cliniques rapportent une absence d'interactions médicamenteuses majeures comparables à celles de la théophylline et une meilleure tolérance. Elle est métabolisée notamment en acide théophylline-7-acétique et en étofylline, sans recourir à un suivi plasmatique systématique. La vitamine D3 (cholécalciférol) subit des hydroxylations dépendantes des cytochromes (notamment CYP3A4 dans les interactions documentées). En l'absence d'étude dédiée, aucun conflit CYP, P-gp, de chélation ou de mobilisation du calcium intracellulaire n'est établi ; en préclinique, la doxofylline ne mobilise pas les réserves calciques cytosoliques.",
  "mechanism_en": "Doxofylline is a methylxanthine bearing a dioxolane group at position 7, distinct from theophylline: clinical reviews report minimal drug-drug interactions relative to theophylline and improved tolerability. It yields minor metabolites such as theophylline-7-acetic acid and etofylline without requiring routine plasma-level monitoring. Vitamin D3 (cholecalciferol) undergoes cytochrome P450-mediated metabolism, with CYP3A4 implicated in several drug-vitamin D interactions. Although no dedicated co-administration PK study exists, no shared CYP3A4 clash, P-gp conflict, or chelation risk is documented. Preclinically, unlike theophylline, doxofylline does not mobilize intracellular calcium stores or alter cellular calcium influx.",
  "clinical_evidence_fr": "La recherche directe sur PubMed ne retrouve aucune étude clinique ni cas rapporté évaluant la vitamine D3 avec la doxofylline (0 publication). L'évaluation repose donc sur des données indirectes : les synthèses cliniques (Matera 2017, Cazzola 2020, Covantsev 2025) confirment un profil de sécurité favorable et peu d'interactions pour la doxofylline dans l'asthme et la BPCO. Côté vitamine D3, la revue systématique de Robien (2013, 109 études) identifie des risques surtout avec certains médicaments CYP3A4 ou les diurétiques thiazidiques associés au calcium. Dans l'essai randomisé Lung VITAL (n = 3632, 2000 UI/j sur 5 ans), la vitamine D3 ne réduit pas les exacerbations de BPCO (RR 1,10 ; IC 95 % 0,93–1,29) ni le déclin du VEMS chez des adultes non sélectionnés pour une carence.",
  "clinical_evidence_en": "Direct PubMed screening identifies zero clinical studies or case reports assessing vitamin D3 combined with doxofylline. Assessment therefore relies on indirect clinical evidence: major reviews (Matera 2017, Cazzola 2020, Covantsev 2025) consistently note doxofylline's favorable safety profile and minimal drug-drug interaction liability in asthma and COPD. For vitamin D3, Robien et al. (2013; 109 reports) emphasize interactions chiefly involving select CYP3A4 substrates or thiazide diuretics paired with calcium. In the Lung VITAL RCT (n = 3632; 2000 IU/d for 5 years), vitamin D3 did not reduce COPD exacerbations (rate ratio 1.10; 95% CI 0.93–1.29) or FEV1 decline in adults unselected for deficiency.",
  "guidance_fr": "Discutez systématiquement de toute supplémentation en vitamine D3 avec le médecin prescripteur ou le pharmacien avant de l'associer à la doxofylline (traitement sur ordonnance), sans jamais modifier ni interrompre la doxofylline de sa propre initiative. Faute d'essai direct, l'absence de preuve d'interaction n'équivaut pas à une absence totale de risque chez les patients polymédiqués ou âgés. Il est pertinent d'aborder en consultation l'intérêt d'un dosage sérique de la 25(OH)D (notamment en cas de suspicion de carence sévère ou de corticothérapie associée) et le contrôle de la calcémie si du calcium, un diurétique thiazidique ou d'autres co-traitements sont prescrits. Consulter un professionnel en cas de symptômes inhabituels (nausées, palpitations, soif intense).",
  "guidance_en": "Always discuss any vitamin D3 supplementation with the prescribing physician or pharmacist when taking prescription doxofylline, and never start, adjust, or stop prescription therapy independently. Because direct co-administration trials are lacking, absence of documented interaction does not entirely exclude risk in older or polymedicated patients. Topics worth reviewing with a clinician include whether checking serum 25(OH)D is appropriate (particularly with suspected severe deficiency or concurrent corticosteroid therapy) and whether serum calcium monitoring is warranted when calcium supplements, thiazide diuretics, or other interacting co-medications are present. Seek medical evaluation for unexpected symptoms such as persistent nausea, palpitations, or marked thirst.",
  "pmids": [
    "29255355",
    "32094104",
    "41089433",
    "1960014",
    "23307906",
    "33920130",
    "39922497",
    "40161173"
  ],
  "refs": [
    {
      "label": "Matera et al. (2017) Int J Chron Obstruct Pulmon Dis — Doxofylline pharmacology and DDI profile",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29255355/"
    },
    {
      "label": "Cazzola & Matera (2020) Respir Med — Effect of doxofylline in asthma and COPD",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32094104/"
    },
    {
      "label": "Covantsev et al. (2025) Biomed Rep — Doxofylline in chronic obstructive airway diseases",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41089433/"
    },
    {
      "label": "Robien et al. (2013) Nutr Clin Pract — Drug-vitamin D interactions systematic review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Gold et al. (2025) J Nutr — Lung VITAL RCT of vitamin D3 in COPD and asthma",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39922497/"
    },
    {
      "label": "Rocha et al. (2025) Cureus — Vitamin D supplementation and COPD exacerbations review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40161173/"
    }
  ]
}
```