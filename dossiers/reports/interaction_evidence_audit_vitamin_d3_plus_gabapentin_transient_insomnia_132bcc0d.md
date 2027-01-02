<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_gabapentin_transient_insomnia | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Clinical Pharmacology Audit: Vitamin D3 + Gabapentin (Transient Insomnia)

**Classification:** `NEUTRAL` — Severity **1/4** (no known clinically significant direct OTC×Rx interaction; physician/pharmacist oversight applies to prescription gabapentin).

#### 1. Pharmacokinetic Assessment (CYP450, Transport, Elimination)
- **Hepatic metabolism / CYP450:** Gabapentin is not metabolized in humans, does not bind plasma proteins, does not inhibit hepatic enzymes, and is excreted unchanged renally (half-life ≈ 6 h; Bockbrader et al., 2010; PMID 20818832). Consistent with FDA prescribing information (no CYP1A2/2A6/2C9/2C19/2D6/2E1/3A4 inhibition or induction), gabapentin does **not** accelerate CYP-mediated catabolism of 25-hydroxyvitamin D like classic enzyme-inducing antiepileptics (phenobarbital, carbamazepine, phenytoin; Meier & Kraenzlin, 2011; PMID 22870482).
- **Absorption & divalent-cation pitfall:** Gabapentin shows saturable intestinal absorption (absolute bioavailability falls from 60% at 900 mg/day to 33% at 3,600 mg/day; PMID 20818832). Standalone cholecalciferol does not compete with this transport pathway. In contrast, magnesium/aluminum antacids markedly reduce gabapentin absorption: 1 g magnesium oxide lowered Cmax by 33%, AUC(0-∞) by 43%, and oral bioavailability by 32% in healthy adults (n = 13), while omeprazole 20 mg had no significant effect (Yagi et al., 2012; PMID 22240839). This distinction matters if vitamin D3 is co-formulated with magnesium or taken near antacids.

#### 2. Pharmacodynamic & Direct Combination Evidence
- **Direct pair evidence:** No human RCT or pharmacokinetic interaction study evaluates vitamin D3 plus gabapentin for transient insomnia (or any sleep endpoint). The sole direct PubMed record is a multimodal case report of complex regional pain syndrome type 1 treated with calcitonin, gabapentin, calcium and vitamin D3, and physical therapy (Boyacı et al., 2014; PMID 25551816), which provides no causal sleep or interaction evidence.
- **Gabapentin in transient insomnia (separate evidence):** Two multicenter double-blind, placebo-controlled 5-hour phase-advance polysomnography trials tested gabapentin 30 min pre-bed:
  - Single-dose (PMID 25317090; 500 mg n = 125, 250 mg n = 125, placebo n = 127): wake after sleep onset (WASO) fell from 135.7 min (placebo) to 100.7 min (250 mg) and 73.2 min (500 mg); total sleep time (TST) rose from 311.4 to 356.5 and 378.7 min; slow-wave sleep rose from 12.6% to 15.4% and 17.0%, with no sleep-latency change, no next-day DSST/SSS impairment, and adverse events < 5%.
  - 28-day trial (PMID 25317091; 250 mg n = 128 vs placebo n = 128): PSG WASO fell on Day 1 (107.0 vs 149.1 min, p ≤ 0.001) and Day 28 (113.6 vs 152.3 min, p = 0.002); TST rose on Day 1 (347.6 vs 283.9 min) and Day 28 (335.3 vs 289.1 min, p ≤ 0.001). Most common adverse events were headache and somnolence.
  - **Overall synthesis:** Across 55 double-blind RCTs and 15 open-label studies, Hong et al. (2022; PMID 34819636) judged gabapentinoid evidence in insomnia **inconclusive/minimal**, advising use only with strong justification.
- **Vitamin D3 in sleep (separate evidence):** Pooling 3 RCTs within a 19-study systematic review (13 RCTs), Abboud (2022; PMID 35268051) found vitamin D modestly lowered Pittsburgh Sleep Quality Index scores versus placebo (MD −2.33, 95% CI −3.09 to −1.57; p < 0.001; I² = 0%; moderate certainty), though effects on sleep quantity, disorders, and RLS were not unanimous. Potential gains occur gradually—mainly when correcting deficiency—not acutely overnight.

#### 3. Chronic Bone Health & Safety Framing (Physician/Pharmacist Discussion Only)
- Despite lacking CYP induction, gabapentin has limited reports of altered bone metabolism in chronic antiepileptic use; ensuring adequate vitamin D and calcium intake is advised for long-term antiepileptic exposure (PMID 22870482), not specifically for transient insomnia.
- Gabapentin is a **prescription-only agent** used off-label for transient insomnia. All decisions on initiation, renal adjustment, sedation/fall risks, and FDA respiratory-depression warnings (especially with opioids or sleep-disordered breathing) belong strictly to a **physician or pharmacist**. Separate Al/Mg antacids at least 2 hours before gabapentin per labeling; taking vitamin D3 with a daytime meal avoids theoretical bedtime disruption.

```json
{
  "id": "vitamin_d3_plus_gabapentin_transient_insomnia",
  "pair_a": "Vitamin D3",
  "pair_b": "Gabapentin (transient insomnia)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Gabapentine (insomnie transitoire)",
  "name_en": "Vitamin D3 + Gabapentin (transient insomnia)",
  "subtitle_fr": "Aucune interaction directe établie ; aucune synergie clinique prouvée sur le sommeil transitoire",
  "subtitle_en": "No established direct interaction; no proven clinical synergy for transient insomnia",
  "verdict_fr": "NEUTRE (sévérité 1/4). Aucune interaction pharmacocinétique ou pharmacodynamique directe cliniquement significative n'est documentée entre la vitamine D3 (cholécalciférol) et la gabapentine. L'association ne présente pas de synergie prouvée contre l'insomnie transitoire et ne justifie pas l'usage non supervisé de la gabapentine (prescription hors AMM dans le sommeil). Un échange médecin/pharmacien reste indispensable.",
  "verdict_en": "NEUTRAL (severity 1/4). No clinically significant direct pharmacokinetic or pharmacodynamic interaction is documented between vitamin D3 (cholecalciferol) and gabapentin. The combination has no proven synergy for transient insomnia and does not justify unsupervised off-label gabapentin use for sleep. Physician or pharmacist review remains essential for any prescription agent.",
  "mechanism_fr": "La gabapentine n'est ni métabolisée par les enzymes hépatiques, ni inhibitrice enzymatique, ne se lie pas aux protéines plasmatiques et est éliminée inchangée par voie rénale (t1/2 ≈ 6 h ; absorption intestinale saturable, biodisponibilité 60 % à 33 % entre 900 et 3 600 mg/j) (PMID 20818832). Contrairement aux antiépileptiques inducteurs CYP450 (phénytoïne, carbamazépine, phénobarbital), elle n'accélère pas le catabolisme de la 25(OH)D (PMID 22870482). Le cholécalciférol, liposoluble, n'entre pas en compétition avec le transporteur de la gabapentine. En revanche, les antiacides au magnésium ou à l'aluminium diminuent nettement son absorption (MgO 1 g : ASC −43 %, biodisponibilité −32 %) (PMID 22240839) — point clé si la vitamine D3 est co-formulée avec des minéraux.",
  "mechanism_en": "Gabapentin is not metabolized by hepatic CYP450 enzymes, does not inhibit them, lacks plasma protein binding, and is excreted unchanged renally (t1/2 ≈ 6 h; saturable absorption with bioavailability dropping from 60% to 33% between 900 and 3,600 mg/day) (PMID 20818832). Unlike enzyme-inducing anticonvulsants (phenytoin, carbamazepine, phenobarbital), it does not upregulate CYP-mediated 25(OH)D catabolism (PMID 22870482). Fat-soluble cholecalciferol does not compete with gabapentin's intestinal transport. However, aluminum/magnesium antacids substantially lower gabapentin exposure (MgO 1 g: AUC −43%, bioavailability −32%) (PMID 22240839), which matters clinically if vitamin D3 is co-formulated with magnesium.",
  "clinical_evidence_fr": "Aucun essai clinique humain n'a évalué l'association vitamine D3 + gabapentine dans l'insomnie transitoire. Le seul résultat PubMed direct est un cas de syndrome douloureux régional complexe traité par approche multimodale (calcitonine, gabapentine, calcium, vitamine D3 et rééducation) (PMID 25551816). Séparément, deux essais contrôlés en décalage de phase de 5 h (modèle d'insomnie transitoire) ont montré que la gabapentine (250–500 mg) réduit les éveils nocturnes et augmente le sommeil total et profond (PMID 25317090, 25317091), mais une méta-analyse 2022 juge les preuves globales dans l'insomnie peu concluantes (PMID 34819636). Pour la vitamine D, une méta-analyse d'essais (3 ECR poolés) montre une amélioration subjective modeste du score PSQI (DM −2,33 ; p < 0,001), surtout sur terrain carencé, sans effet aigu démontré (PMID 35268051).",
  "clinical_evidence_en": "No human clinical trial has evaluated combined vitamin D3 plus gabapentin for transient insomnia. The sole direct PubMed record is a single case report of complex regional pain syndrome treated multimodally (calcitonin, gabapentin, calcium, vitamin D3, and physical therapy) (PMID 25551816). Separately, two 5-h phase-advance transient-insomnia RCTs found gabapentin (250–500 mg) reduced wake after sleep onset and increased total and slow-wave sleep without next-day impairment (PMID 25317090, 25317091), yet a 2022 meta-analysis deemed overall insomnia evidence inconclusive and minimal (PMID 34819636). For vitamin D, a meta-analysis pooling 3 RCTs reported a modest PSQI improvement (MD −2.33; p < 0.001), mainly relevant over weeks rather than acutely, with mixed sleep-disorder results (PMID 35268051).",
  "guidance_fr": "Discuter systématiquement avec le médecin ou le pharmacien avant toute prise de gabapentine (médicament sur prescription, hors AMM dans l'insomnie transitoire, vigilance sur la somnolence, l'insuffisance rénale et le risque de dépression respiratoire avec d'autres dépresseurs du SNC). La vitamine D3 seule n'impose pas d'ajustement de la gabapentine ; vérifier toutefois les excipients/co-formulations contenant du magnésium ou des antiacides Al/Mg (espacement d'au moins 2 h avant la gabapentine selon les monographies officielles). Un dosage de 25(OH)D avant supplémentation prolongée permet d'évaluer une carence, notamment chez les patients exposés à long terme aux antiépileptiques (PMID 22870482). Prise de vitamine D3 plutôt au repas le matin ou le midi si le patient suspecte une gêne à l'endormissement.",
  "guidance_en": "Discuss gabapentin strictly with a physician or pharmacist: it is a prescription drug used off-label for transient insomnia, requiring review of renal function, sedation risk, and respiratory-depression warnings when combined with opioids or other CNS depressants. Standalone vitamin D3 does not require gabapentin dose changes, but check labels for co-formulated magnesium or aluminum/magnesium antacids (separate antacids at least 2 hours before gabapentin per labeling). Checking baseline 25(OH)D before ongoing supplementation is reasonable, especially during long-term anticonvulsant exposure (PMID 22870482). Taking vitamin D3 with a daytime meal rather than bedtime is a pragmatic option if evening dosing seems disruptive.",
  "pmids": [
    "25551816",
    "25317090",
    "25317091",
    "34819636",
    "35268051",
    "20818832",
    "22240839",
    "22870482"
  ],
  "refs": [
    {
      "label": "Rosenberg et al., J Clin Sleep Med 2014 — Gabapentin single-dose transient insomnia RCT (PMID 25317090)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25317090/"
    },
    {
      "label": "Furey et al., J Clin Sleep Med 2014 — Gabapentin 28-day transient insomnia RCT (PMID 25317091)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25317091/"
    },
    {
      "label": "Hong et al., Mol Psychiatry 2022 — Gabapentinoids in insomnia meta-analysis (PMID 34819636)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34819636/"
    },
    {
      "label": "Abboud, Nutrients 2022 — Vitamin D supplementation and sleep meta-analysis (PMID 35268051)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35268051/"
    },
    {
      "label": "Bockbrader et al., Clin Pharmacokinet 2010 — Gabapentin & pregabalin PK/PD (PMID 20818832)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20818832/"
    },
    {
      "label": "Yagi et al., Drug Metab Pharmacokinet 2012 — MgO antacid vs gabapentin exposure (PMID 22240839)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22240839/"
    }
  ]
}
```