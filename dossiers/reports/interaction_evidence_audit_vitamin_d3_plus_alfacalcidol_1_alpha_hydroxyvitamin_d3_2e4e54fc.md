<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_alfacalcidol_1_alpha_hydroxyvitamin_d3 | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Verdict & Regulatory Context
- **Classification**: CAUTION (Severity **3/4** — major caution; avoid unsupervised co-use).
- **Status**: **Vitamin D3 (cholecalciferol)** is OTC; **alfacalcidol (1α-hydroxyvitamin D3)** is a **prescription-only** active vitamin D prodrug.
- **Labeling Nuance**: Alfacalcidol SmPC monographs (e.g., *One-Alpha*, section 4.5) advise **avoiding concomitant vitamin D preparations** due to additive hypercalcemia risk, whereas section 4.3 contraindicates active hypercalcemia rather than listing nutritional cholecalciferol as universally contraindicated. Specialist-supervised co-use occurs selectively in endocrine or post-surgical settings.

### Pharmacokinetic & Pharmacodynamic Mechanisms
- **Additive Pharmacodynamics (Dominant)**: Cholecalciferol undergoes hepatic 25-hydroxylation to 25(OH)D and then renal or extrarenal 1α-hydroxylation to calcitriol (1,25(OH)2D3). Alfacalcidol is already 1α-hydroxylated, bypassing tightly regulated renal activation and requiring only hepatic 25-hydroxylation to form the **identical active calcitriol hormone**. Both converge on the vitamin D receptor (VDR), enhancing intestinal calcium and phosphate absorption and raising urinary calcium load.
- **Pharmacokinetics**: No clinically dominant CYP3A4, P-gp, UGT, or chelation interaction is established between the two agents. Theoretical competition at hepatic 25-hydroxylase is secondary to additive calcemic signaling. Pre-fetched structural NMR data (PMID 31289106, rat enzyme study) indicate that lacking a C25-hydroxyl disrupts specificity of the CYP24A1–adrenodoxin complex, illustrating distinct catabolic handling of 1α(OH)D3 before 25-hydroxylation.

### Human Clinical Evidence Synthesis
- **Direct Combination RCTs**: None identified specifically evaluating add-on cholecalciferol with alfacalcidol using safety/hypercalcemia as a primary endpoint.
- **Class Meta-Analyses (Hypercalcemia)**:
  - *Clin Kidney J* 2021 (PMID 34754440): 6 RCTs (n = 799) of single-agent oral active 1α-hydroxylated vitamin D (5 paricalcitol, 1 alfacalcidol at 1.75–7.0 µg/week) in non-dialysis CKD with SHPT; hypercalcemia occurred in **1.1–43.3%** vs **0–3.4%** with placebo (**OR 6.63, 95% CI 2.37–18.55, P < 0.001**).
  - *Cochrane Database Syst Rev* 2014 (PMID 24729336): 53 RCTs (n = 91,791; 22 smaller calcitriol/alfacalcidol trials); vitamin D or analogues (± calcium) raised hypercalcemia risk (**21 trials, n = 17,124; RR 2.28, 95% CI 1.57–3.31**), highest for calcitriol (**4 trials, n = 988; RR 4.41, 95% CI 2.14–9.09**).
- **Head-to-Head RCTs (Separate Arms)**:
  - *Front Med* 2021 (PMID 35127748): 81 completing hemodialysis patients (12 weeks); cholecalciferol (12,000 IU/week) raised 25(OH)D (12.9 → 31.3 ng/mL) and 1,25(OH)2D (13.8 → 25.1 pmol/L, p < 0.0001), while alfacalcidol (1.5 µg/week) modestly raised 1,25(OH)2D (13.5 → 18.5 pmol/L, p = 0.02).
  - *Clin Kidney J* 2026 (PMID 41948115): 86 children with steroid-exposed nephrotic syndrome; alfacalcidol + calcium improved lumbar BMD (+0.028 ± 0.008 vs -0.002 ± 0.008 g/cm², P = 0.035) and lowered relapse rate (7.9% vs 41.9%, P = 0.045) vs cholecalciferol + calcium.
- **Specialist Context & Narrow Therapeutic Margin**:
  - *Medicine (Baltimore)* 2026 (PMID 43150513): Retrospective cohort (n = 120) combining low-dose vitamin D3 (125 IU/d + 600 mg calcium), alfacalcidol (0.5 µg/d), and weekly alendronate; non-randomized, confounded, and lacks dedicated hypercalcemia endpoints in the abstract.
  - *J Musculoskelet Neuronal Interact* 2019 (PMID 31475947): Post-parathyroidectomy hungry bone syndrome managed long-term with supervised alfacalcidol, vitamin D3, calcium, and magnesium.
  - *Eur J Endocrinol* 2015 (PMID 26160136): ESE guideline establishing active vitamin D analogues plus calcium as standard care for adult chronic hypoparathyroidism (limited trial evidence base).
  - *Clin Pract* 2019 (PMID 31240092): Accidental 4-fold alfacalcidol overdose (from 1.0 µg/d + 1.6 g calcium) caused calcium **16.7 mg/dL**, AKI (**creatinine 2.48 mg/dL**), hypertension, and acute anemia (**Hb 10.2 g/dL**).

### Clinical Safety Framing (Physician/Pharmacist Discussion Only)
- Never start, stop, or adjust prescription alfacalcidol or add OTC vitamin D3 (multivitamins, cod-liver oil, combination supplements) without physician or pharmacist review.
- Disclose calcium supplements, thiazide diuretics, kidney disease, and cardiac glycosides (digitalis arrhythmia risk with hypercalcemia).
- Any clinician-authorized co-administration requires monitoring (serum/urinary calcium, phosphate, creatinine, 25(OH)D) and vigilance for nausea, excessive thirst, polyuria, constipation, weakness, or confusion.

```json
{
  "id": "vitamin_d3_plus_alfacalcidol_1_alpha_hydroxyvitamin_d3",
  "pair_a": "Vitamin D3",
  "pair_b": "Alfacalcidol (1-Alpha-Hydroxyvitamin D3)",
  "interaction_type": "CAUTION",
  "severity": 3,
  "name_fr": "Vitamine D3 + Alfacalcidol (1α-hydroxyvitamine D3)",
  "name_en": "Vitamin D3 + Alfacalcidol (1α-Hydroxyvitamin D3)",
  "subtitle_fr": "Doublon pharmacodynamique OTC × Rx : risque additif d'hypercalcémie, d'hypercalciurie et d'atteinte rénale sans suivi médical.",
  "subtitle_en": "OTC × Rx pharmacodynamic overlap: additive risk of hypercalcemia, hypercalciuria, and renal injury without medical monitoring.",
  "verdict_fr": "PRUDENCE MAJEURE (sévérité 3/4). L'automédication en vitamine D3 (cholécalciférol) est déconseillée sous alfacalcidol (médicament sur ordonnance). Les deux molécules activent la même voie hormonale du récepteur de la vitamine D (VDR), exposant à un cumul d'effets calcémiques (hypercalcémie, hypercalciurie, néphrocalcinose, insuffisance rénale aiguë). Ce n'est toutefois pas une contre-indication absolue dans toutes les situations : en cas de carence documentée ou d'indication spécialisée (hypoparathyroïdie, syndrome des os affamés), une association encadrée peut être décidée exclusivement par le médecin avec surveillance biologique rapprochée.",
  "verdict_en": "MAJOR CAUTION (severity 3/4). Unsupervised over-the-counter vitamin D3 (cholecalciferol) should be avoided while taking prescription alfacalcidol. Both agents converge on the same vitamin D receptor (VDR) hormonal pathway, creating additive calcemic risk (hypercalcemia, hypercalciuria, nephrocalcinosis, and acute kidney injury). This is not an absolute contraindication in every context: in documented deficiency or specialist indications (e.g., chronic hypoparathyroidism, hungry bone syndrome), supervised co-administration may be considered exclusively by a physician with close biochemical monitoring.",
  "mechanism_fr": "Interaction principalement pharmacodynamique additive (voie VDR). Le cholécalciférol subit une 25-hydroxylation hépatique en 25(OH)D puis une 1α-hydroxylation rénale (ou extrarénale) en calcitriol, forme active. L'alfacalcidol, déjà hydroxylé en 1α, court-circuite l'étape rénale et ne requiert que la 25-hydroxylation hépatique pour former le même calcitriol. Les deux convergent vers le même pool actif de 1,25(OH)2D et le récepteur VDR, stimulant l'absorption intestinale du calcium et du phosphate. Ce chevauchement réduit la marge de régulation physiologique, surtout en cas d'insuffisance rénale ou d'apports calciques associés. Aucune interaction CYP/P-gp cliniquement démontrée ne domine ; le partage théorique de la 25-hydroxylase hépatique reste secondaire face au risque additif hypercalcémiant.",
  "mechanism_en": "Primarily an additive pharmacodynamic interaction on the VDR pathway. Cholecalciferol undergoes hepatic 25-hydroxylation to 25(OH)D followed by renal (or extrarenal) 1α-hydroxylation to active calcitriol. Alfacalcidol is already 1α-hydroxylated, bypassing the renal step and requiring only hepatic 25-hydroxylation to form the identical calcitriol hormone. Both converge on the same active 1,25(OH)2D pool and VDR signaling axis, boosting intestinal calcium and phosphate absorption. Because alfacalcidol bypasses tightly regulated renal activation, adding native vitamin D3 can produce cumulative calcemic load, especially with reduced kidney function or concurrent calcium. No clinically dominant CYP/P-gp interaction is established; potential competition at hepatic 25-hydroxylase is secondary to additive hypercalcemia risk.",
  "clinical_evidence_fr": "Aucun ECR dédié n'a évalué la sécurité de l'ajout de vitamine D3 à l'alfacalcidol. Les RCP (rubrique 4.5) déconseillent l'association à d'autres vitamines D. Dans l'IRC non dialysée (6 ECR, n=799 ; 5 paricalcitol, 1 alfacalcidol ; PMID 34754440), la vitamine D active accroît l'hypercalcémie (OR 6,63 ; IC 95 % 2,37-18,55). La revue Cochrane (PMID 24729336) confirme ce risque de classe (RR 2,28 ; calcitriol RR 4,41). Des ECR comparatifs montrent que chaque agent élève le calcitriol (PMID 35127748 ; PMID 41948115). Un usage encadré existe dans l'hypoparathyroïdie (PMID 26160136), le syndrome des os affamés (PMID 31475947) ou une cohorte post-opératoire confondue (PMID 43150513). Un surdosage accidentel en alfacalcidol (calcémie 16,7 mg/dL, IRA ; PMID 31240092) rappelle sa marge thérapeutique étroite.",
  "clinical_evidence_en": "No dedicated RCT has tested the safety of adding cholecalciferol to alfacalcidol. SmPC monographs (section 4.5) advise avoiding concomitant vitamin D products. In non-dialysis CKD (6 RCTs, n=799; 5 paricalcitol, 1 alfacalcidol; PMID 34754440), active vitamin D increased hypercalcemia (OR 6.63, 95% CI 2.37-18.55; P<0.001). A Cochrane review (PMID 24729336) confirmed class hypercalcemia risk (RR 2.28; calcitriol RR 4.41). Head-to-head RCTs show both agents raise 1,25(OH)2D (PMID 35127748; PMID 41948115). Supervised regimens appear in chronic hypoparathyroidism guidance (PMID 26160136), hungry bone syndrome (PMID 31475947), and a confounded retrospective cohort (PMID 43150513). Accidental alfacalcidol overdose (calcium 16.7 mg/dL, AKI; PMID 31240092) illustrates its narrow therapeutic margin.",
  "guidance_fr": "Ne pas ajouter, interrompre ni modifier la vitamine D3 (y compris multivitamines, huiles de foie de morue ou compléments combinés) ni l'alfacalcidol sans avis préalable de votre médecin ou pharmacien. L'alfacalcidol est un médicament de prescription à marge thérapeutique étroite : signalez systématiquement tout complément en vente libre, apport calcique, diurétique thiazidique ou digitalique (risque d'arythmie en cas d'hypercalcémie). Si le médecin juge une association pertinente (par exemple carence avérée en 25(OH)D ou pathologie endocrinienne suivie), seul lui doit fixer l'indication et le suivi biologique (calcémie, calciurie, phosphatémie, créatinine, 25(OH)D). En cas de nausées, soif intense, polyurie, constipation, faiblesse ou confusion, consultez rapidement.",
  "guidance_en": "Do not start, stop, or alter vitamin D3 supplements (including multivitamins, cod-liver oil, or combination products) or prescription alfacalcidol without first discussing it with your physician or pharmacist. Alfacalcidol is a narrow-therapeutic-index prescription medicine: disclose all OTC supplements, calcium products, thiazide diuretics, and cardiac glycosides (hypercalcemia increases arrhythmia risk). Only your treating physician or specialist should determine whether co-administration is appropriate (e.g., documented 25(OH)D deficiency or specialist endocrine care) and arrange appropriate monitoring (serum/urinary calcium, phosphate, creatinine, 25(OH)D). Seek prompt medical evaluation for nausea, excessive thirst, frequent urination, constipation, weakness, or confusion.",
  "pmids": [
    "34754440",
    "24729336",
    "35127748",
    "41948115",
    "43150513",
    "31475947",
    "26160136",
    "31240092"
  ],
  "refs": [
    {
      "label": "Active vitamin D & hypercalcaemia meta-analysis (ND-CKD), Clin Kidney J 2021",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34754440/"
    },
    {
      "label": "Cochrane review: vitamin D & analogues for fractures/hypercalcaemia (2014)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24729336/"
    },
    {
      "label": "Cholecalciferol vs alfacalcidol RCT in hemodialysis, Front Med 2021",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35127748/"
    },
    {
      "label": "Alfacalcidol vs cholecalciferol RCT in pediatric nephrotic syndrome, 2026",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41948115/"
    },
    {
      "label": "ESE clinical guideline: chronic hypoparathyroidism in adults (2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26160136/"
    },
    {
      "label": "Alfacalcidol overdose, hypercalcemia & AKI case report, Clin Pract 2019",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31240092/"
    }
  ]
}
```