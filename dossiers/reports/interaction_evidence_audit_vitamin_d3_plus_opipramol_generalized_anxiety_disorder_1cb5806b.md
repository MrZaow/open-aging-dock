<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_opipramol_generalized_anxiety_disorder | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

# Clinical Pharmacology Audit: Vitamin D3 + Opipramol (Generalized Anxiety Disorder)

## Verdict Summary
- **Classification**: `NEUTRAL` — **Severity**: `1 / 4` (no established adverse interaction or proven pair-specific synergy).
- **Direct pair evidence**: 0 PubMed records evaluate co-administration of vitamin D3 (cholecalciferol/calcifediol/calcitriol) and opipramol.
- **Clinical framing**: Opipramol is a prescription anxiolytic; any decision to initiate, adjust, or combine supplementation should be discussed exclusively with the prescribing physician or pharmacist.

## Pharmacokinetic Analysis (CYP / Transporters / Absorption)
- **Opipramol disposition**: Opipramol is an iminostilbene tricyclic compound approved in Germany for generalized anxiety disorder (GAD) and somatoform disorders. It displays peak plasma concentrations around 3 h, a terminal half-life of ~11 h, and forms opipramol N-oxide and deshydroxyethyl opipramol metabolites (PMID 12642963). Its extensive hepatic metabolism proceeds **primarily via CYP2D6**, making hepatic impairment and CYP2D6-mediated polypharmacy the key pharmacokinetic considerations (PMID 28320023).
- **Vitamin D3 / VDR pathway**: Active 1α,25-dihydroxyvitamin D3 binds the vitamin D receptor (VDR), which participates in transcriptional regulation of **CYP3A4** and reciprocal vitamin D catabolism (PMID 22985909). Systematic review evidence highlights potential vitamin D interactions primarily with CYP3A4 substrates (e.g., lower atorvastatin concentrations) and hypercalcemia risk when combined with calcium and thiazide diuretics in vulnerable patients (PMID 23307906).
- **Expected PK impact**: Because opipramol clearance is predominantly CYP2D6-dependent and vitamin D3 is not a clinically recognized CYP2D6 inhibitor or inducer, relevant changes in opipramol exposure are **not expected** at nutritional intakes. No direct intestinal chelation or pH-dependent malabsorption conflict is documented. Secondary VDR-mediated CYP3A4 effects remain theoretically unstudied with opipramol, particularly at high doses.

## Pharmacodynamic Analysis (GAD Context & Safety)
- **Distinct receptor profiles**: Unlike classic tricyclic antidepressants, opipramol does not inhibit serotonin or norepinephrine reuptake; it acts largely via sigma receptor agonism alongside H1, D2, and 5-HT2 antagonism (PMID 28320023; PMID 11199949). Common class effects involve mild vigilance impairment and anticholinergic symptoms (PMID 28320023).
- **Additive risk check**: Vitamin D3 does not share sedative, anticholinergic, or monoamine-reuptake effects. Serotonin syndrome risk is not supported for this pair, and routine vitamin D3 status correction does not mimic opipramol toxicity.
- **Clinical efficacy nuance (synergy vs. deficiency repletion)**:
  - **Opipramol in GAD**: In a 28-day multicenter RCT (n = 307), opipramol (200 mg/day) outperformed placebo (63% vs. 47% global improvement) and showed efficacy comparable to alprazolam (64%) (PMID 11199949).
  - **Vitamin D3 in anxiety/GAD**: Crucially, the 2022 WFSBP/CANMAT international guidelines state that **no nutraceutical other than NAC (in OCD-related disorders) had sufficient Grade A evidence in any anxiety-related disorder**, while vitamin D received only weak support in unipolar depression (PMID 35311615).
  - **Adjunctive signals in deficiency**: A small 3-month study in vitamin D-deficient GAD patients (n = 30; standard of care ± 50,000 IU/week) reported improved GAD-7 scores, higher serum serotonin, and lower neopterin (PMID 31478182), though it was small, not placebo-controlled, and did not isolate opipramol. In a 6-month randomized trial of vitamin D-deficient patients with depression and anxiety, supplementation improved HAMA-14 anxiety scores (β = -2.235, 95% CI [-3.818, -0.653], p = 0.006) without changing depressive symptoms (PMID 32945627).
  - **Interpretation**: These data support evaluating and correcting **documented vitamin D deficiency** as general supportive care—not claiming direct pharmacodynamic synergy with opipramol.

## Practical Guidance (Physician / Pharmacist Discussion Only)
- Review serum 25(OH)D status, renal function, calcium intake, and co-medications (especially thiazide diuretics or CYP2D6-interacting drugs) with a physician or pharmacist before starting supplementation.
- Do not substitute vitamin D3 for prescribed opipramol or alter prescription dosing independently.
- Report new drowsiness, anticholinergic complaints, mood elevation, or symptoms of excess calcium/vitamin D intake to a healthcare professional.

## Key Limitations
- Zero direct human PK or RCT trials exist for Vitamin D3 + Opipramol.
- Extrapolations from general drug–vitamin D reviews (CYP3A4) and small deficiency-targeted anxiety studies carry limited certainty and cannot confirm pair-specific synergy.

```json
{
  "id": "vitamin_d3_plus_opipramol_generalized_anxiety_disorder",
  "pair_a": "Vitamin D3",
  "pair_b": "Opipramol (Generalized Anxiety Disorder)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Opipramol (TAG)",
  "name_en": "Vitamin D3 + Opipramol (GAD)",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique directe établie ; correction d’une carence à discuter avec un médecin.",
  "subtitle_en": "No established direct PK or PD interaction; discuss checking and correcting vitamin D deficiency with a physician.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4). Aucune étude clinique humaine ni donnée pharmacocinétique directe ne documente d'interaction défavorable — ni de synergie spécifique prouvée — entre la vitamine D3 (cholécalciférol) et l'opipramol dans le trouble anxieux généralisé (TAG). Les deux voies d'action et de métabolisme restent globalement distinctes, sans risque majeur attendu aux apports nutritionnels usuels. L'usage d'une supplémentation éventuelle doit toujours être discuté avec le médecin prescripteur ou le pharmacien.",
  "verdict_en": "Classified NEUTRAL (severity 1/4). No human clinical trial or direct pharmacokinetic study documents either an adverse interaction or a proven pair-specific synergy between vitamin D3 (cholecalciferol) and opipramol in generalized anxiety disorder (GAD). Their principal metabolic and receptor pathways are largely distinct, with no clinically significant conflict expected at usual nutritional intakes. Any decision to supplement alongside prescription opipramol should be discussed with the prescribing physician or pharmacist.",
  "mechanism_fr": "L'opipramol est un dérivé tricyclique atypique sans inhibition de la recapture de la sérotonine ou de la noradrénaline ; il agit surtout comme agoniste des récepteurs sigma et antagoniste H1, D2 et 5-HT2. Sa demi-vie terminale est d'environ 11 h et son métabolisme hépatique intense passe principalement par le CYP2D6 (PMID 28320023 ; 12642963). La vitamine D active (via le récepteur nucléaire VDR) régule plutôt le CYP3A4 (PMID 22985909 ; 23307906), sans inhibition ni induction clinique connue du CYP2D6. Aucune chélation digestive ni toxicité additive (sédation, effet anticholinergique ou syndrome sérotoninergique) n'est attendue. Un impact mineur théorique via le CYP3A4 ne peut toutefois être formellement exclu en l'absence d'étude dédiée.",
  "mechanism_en": "Opipramol is an atypical tricyclic compound lacking serotonin or norepinephrine reuptake inhibition; it acts predominantly as a sigma receptor agonist with H1, D2, and 5-HT2 antagonism. It exhibits a terminal half-life of ~11 h and undergoes extensive hepatic clearance primarily via CYP2D6 (PMID 28320023; 12642963). Active vitamin D acts via the nuclear vitamin D receptor (VDR) to modulate CYP3A4 expression (PMID 22985909; 23307906), with no clinically recognized CYP2D6 inhibition or induction. No gastrointestinal chelation or overlapping toxicity (sedation, anticholinergic burden, or serotonin syndrome) is expected. A minor theoretical CYP3A4 contribution cannot be strictly excluded without dedicated PK testing.",
  "clinical_evidence_fr": "Aucune publication PubMed n'évalue directement la co-administration vitamine D3 + opipramol. L'efficacité anxiolytique de l'opipramol dans le TAG est documentée (essai contrôlé randomisé, n = 307 : amélioration globale de 63 % contre 47 % sous placebo, comparable à l'alprazolam à 64 %, PMID 11199949). Côté vitamine D, les recommandations WFSBP/CANMAT 2022 concluent qu'à l'exception de la NAC dans les TOC, aucun nutraceutique ne dispose de preuves suffisantes dans les troubles anxieux (PMID 35311615). Chez des patients carencés, de petites études suggèrent toutefois un bénéfice d'appoint : étude non contrôlée par placebo dans le TAG (n = 30, 50 000 UI/semaine durant 3 mois, amélioration du GAD-7, PMID 31478182) et essai randomisé sur 6 mois (amélioration du score HAMA-14, p = 0,006, PMID 32945627). Ces résultats appuient la correction d'une carence plutôt qu'une synergie directe avec l'opipramol.",
  "clinical_evidence_en": "Zero PubMed studies directly evaluate vitamin D3 co-administered with opipramol. Opipramol monotherapy is supported in GAD by a placebo- and alprazolam-controlled RCT (n = 307: 63% global improvement vs. 47% placebo and 64% alprazolam, PMID 11199949). For vitamin D, 2022 WFSBP/CANMAT guidelines conclude that apart from NAC in OCD-related disorders, no nutraceutical has sufficient Grade A evidence in any anxiety disorder (PMID 35311615). Smaller studies in deficient adults suggest adjunctive symptom benefit: a 3-month non-placebo-controlled GAD study (n = 30, 50,000 IU/week plus standard care improved GAD-7, PMID 31478182) and a 6-month randomized trial showing reduced HAMA-14 anxiety scores (p = 0.006, PMID 32945627). This reflects deficiency repletion rather than proven synergy with opipramol.",
  "guidance_fr": "Ne jamais modifier, retarder ni remplacer un traitement prescrit par opipramol par de la vitamine D3. Avant toute supplémentation, demander l'avis du médecin prescripteur ou du pharmacien pour évaluer la pertinence d'un dosage sanguin de 25(OH)D, vérifier la fonction hépatique et rénale et passer en revue les autres traitements (notamment diurétiques thiazidiques ou inhibiteurs/inducteurs du CYP2D6). Privilégier le suivi médical afin d'éviter tout excès d'apport en vitamine D ou en calcium. Consulter rapidement un professionnel de santé en cas de somnolence inhabituelle, d'effets anticholinergiques gênants, d'agitation ou de signes d'hypercalcémie.",
  "guidance_en": "Do not replace, delay, or adjust prescribed opipramol therapy using vitamin D3 without medical supervision. Discuss supplementation with the prescribing physician or pharmacist, who can assess whether serum 25(OH)D testing is warranted, review hepatic and renal function, and check concurrent medications (particularly thiazide diuretics or CYP2D6-interacting drugs). Use clinician-guided monitoring rather than high unsupervised dosing to avoid excess vitamin D or calcium intake. Contact a healthcare professional promptly if unexpected drowsiness, bothersome anticholinergic symptoms, mood elevation, or signs of calcium excess occur.",
  "pmids": [
    "28320023",
    "11199949",
    "12642963",
    "23307906",
    "22985909",
    "35311615",
    "31478182",
    "32945627"
  ],
  "refs": [
    {
      "label": "Gahr et al., 2017 — Update Opipramol (CYP2D6, GAD) (PMID 28320023)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28320023/"
    },
    {
      "label": "Möller et al., 2001 — Opipramol RCT in GAD (PMID 11199949)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11199949/"
    },
    {
      "label": "Robien et al., 2013 — Drug-vitamin D interactions systematic review (PMID 23307906)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Sarris et al., 2022 — WFSBP/CANMAT nutraceutical guidelines (PMID 35311615)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35311615/"
    },
    {
      "label": "Eid et al., 2019 — Vitamin D adjunctive study in deficient GAD (PMID 31478182)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31478182/"
    },
    {
      "label": "Zhu et al., 2020 — Vitamin D randomized trial on anxiety symptoms (PMID 32945627)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32945627/"
    }
  ]
}
```