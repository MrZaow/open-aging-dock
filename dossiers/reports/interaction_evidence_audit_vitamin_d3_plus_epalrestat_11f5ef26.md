<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_epalrestat | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Summary
This evidence audit evaluates the OTC x Rx combination of **vitamin D3 (cholecalciferol)** and **epalrestat** (a reversible, noncompetitive prescription aldose reductase inhibitor approved in Japan for diabetic peripheral neuropathy). Across NCBI PubMed and ClinicalTrials.gov (0 registered studies), **no human clinical trial, cohort study, case report, or pharmacokinetic drug-drug interaction (DDI) study** evaluates combined vitamin D3 and epalrestat. Overall classification is **NEUTRAL (severity 1/4)**: no documented harmful interaction or additive toxicity signal, while potential mechanistic complementarity remains strictly preclinical and unconfirmed in humans.

### Pharmacokinetic Assessment
- **Vitamin D3 metabolic axis** (PMID 24529992): Cholecalciferol undergoes hepatic 25-hydroxylation primarily via **CYP2R1** to 25-hydroxyvitamin D [25(OH)D], followed by **CYP27B1**-mediated 1-alpha-hydroxylation to active 1,25(OH)2D, and catabolism by **CYP24A1**. Actions are mediated transcriptionally via the vitamin D receptor (VDR).
- **Epalrestat interaction potential**: No human PubMed study demonstrates clinically meaningful modulation of CYP2R1, CYP27B1, CYP24A1, intestinal vitamin D3 absorption, or chelation by epalrestat. Epalrestat is generally well tolerated in healthy volunteer bioequivalence and clinical trials (evaluated at 50 mg three times daily in clinical trials in Japan), with no published reports of altered 25(OH)D status.
- **Hepatic context**: The most frequently reported adverse effects of epalrestat are **liver enzyme elevations** and gastrointestinal symptoms (nausea, vomiting) (PMID 18447661). A mouse toxicology study reported epalrestat-associated hepatic oxidative stress, inflammatory infiltration, and early profibrotic gene expression (PMID 28204799). While physiological vitamin D3 supplementation is not hepatotoxic and shares no known toxicity mechanism with epalrestat, clinicians monitoring epalrestat-treated patients already evaluate baseline and periodic liver function.

### Pharmacodynamic Complementarity & Preclinical Evidence
- **Schwann cell & nerve conduction pathway** (PMID 25998127): In hyperglycemic models, Schwann cells de-differentiate and peripheral nerves de-myelinate through sorbitol accumulation and suppressed Igf1 expression. Importantly, this study tested **an aldose reductase inhibitor** (lowering sorbitol) **or vitamin D3** (restoring Igf1) separately rather than as a combined regimen; both rescued Schwann cell maturation and nerve conduction in vivo.
- **Combined animal study** (PMID 35401868): The sole direct combination publication evaluated oral vitamin D (27 mcg/kg), epalrestat (57 mg/kg), and vitamin D + epalrestat in high-fat-diet/streptozotocin diabetic rats (with and without scopolamine-induced amnesia). All active arms improved behavioral, biochemical, and hippocampal histopathological outcomes versus diabetic controls. However, the abstract does not establish statistically superior synergy over monotherapy, and animal cognition data cannot be extrapolated to human diabetic neuropathy outcomes.

### Separate Human Monotherapy Evidence
- **Epalrestat monotherapy** (PMID 16801576; 18447661): In the 3-year multicenter open-label ADCT trial (n = 594 analyzed), epalrestat (150 mg/day) prevented deterioration in median motor nerve conduction velocity (difference 1.6 m/s, p < 0.001), minimum F-wave latency, and vibration perception threshold, and eased numbness, sensory abnormality, and cramping—especially with better glycemic control and mild microangiopathy.
- **Vitamin D monotherapy** (PMID 32089370; 42776121): A 2020 systematic review (4 studies, n = 364) reported improved McGill Pain Questionnaire scores (p < 0.0001) without HbA1c change (p = 0.3), while one trial showed no nerve conduction change. A 2026 systematic review and meta-analysis (33 studies, n = 17,369) confirmed lower serum vitamin D in patients with diabetic peripheral neuropathy (12 observational studies, n = 2,937; SMD -0.90, p = 0.003) and reduced neuropathic pain severity after supplementation (7 interventional studies, n = 437; SMD -1.30, p < 0.0001), again independent of HbA1c (p = 0.18).

### Clinical Safety Framing
Because epalrestat is a prescription agent (and is not marketed in all jurisdictions), **any decision to initiate, combine, or adjust vitamin D3 with epalrestat must be discussed directly with the prescribing physician or pharmacist**. Do not self-prescribe high-dose cholecalciferol. Discuss checking serum 25(OH)D (and calcium if using elevated doses), plus routine liver enzyme and gastrointestinal monitoring appropriate for epalrestat therapy.

```json
{
  "id": "vitamin_d3_plus_epalrestat",
  "pair_a": "Vitamin D3",
  "pair_b": "Epalrestat",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Épalrestat",
  "name_en": "Vitamin D3 + Epalrestat",
  "subtitle_fr": "Aucune interaction clinique humaine démontrée ; pistes précliniques complémentaires dans la neuropathie diabétique",
  "subtitle_en": "No proven human clinical interaction; complementary preclinical pathways in diabetic neuropathy",
  "verdict_fr": "Classification neutre (gravité 1/4) : aucun conflit pharmacocinétique ni risque toxique additif humain n'est documenté entre la vitamine D3 (cholécalciférol) et l'épalrestat. Toutefois, aucune étude clinique humaine ni essai pharmacocinétique n'évalue leur association directe. La complémentarité observée sur des modèles diabétiques reste préclinique et ne prouve pas une synergie clinique supérieure chez l'humain.",
  "verdict_en": "Neutral classification (severity 1/4): no pharmacokinetic conflict or additive human toxicity is documented between vitamin D3 (cholecalciferol) and epalrestat. However, no human clinical trial or pharmacokinetic study has evaluated their direct combination. Mechanistic complementarity observed in experimental diabetes models remains preclinical and does not prove superior clinical synergy in humans.",
  "mechanism_fr": "La vitamine D3 est activée par CYP2R1 (25-hydroxylation hépatique) puis CYP27B1 (1α-hydroxylation) et catabolisée par CYP24A1 avant d'agir via le récepteur VDR. Aucune donnée humaine ne montre que l'épalrestat (inhibiteur non compétitif de l'aldose réductase) perturbe ces cytochromes, l'absorption intestinale ou la liaison de la vitamine D3. Sur le plan pharmacodynamique, les deux voies sont distinctes : baisse du sorbitol intracellulaire pour l'inhibition de l'aldose réductase versus hausse d'Igf1 et modulation VDR pour la vitamine D3, ce qui limite la redondance sans démontrer d'interaction néfaste.",
  "mechanism_en": "Vitamin D3 is activated by hepatic CYP2R1 (25-hydroxylation) and CYP27B1 (1-alpha-hydroxylation), then catabolized by CYP24A1, signaling via the vitamin D receptor (VDR). No human evidence shows that epalrestat (a noncompetitive aldose reductase inhibitor) alters these cytochromes, intestinal absorption, or vitamin D3 transport. Pharmacodynamically, their pathways diverge: reducing intracellular sorbitol via aldose reductase inhibition versus increasing Igf1 expression and VDR signaling—distinct, non-conflicting mechanisms without confirmed human interaction.",
  "clinical_evidence_fr": "Aucun essai clinique humain combinant vitamine D3 et épalrestat n'est recensé dans PubMed ni ClinicalTrials.gov (0 étude). Chez l'animal, un inhibiteur de l'aldose réductase ou la vitamine D3 ont chacun restauré la différenciation des cellules de Schwann en hyperglycémie (PMID 25998127), et leur co-administration orale a amélioré des paramètres cognitifs et hippocampiques chez des rats diabétiques sans démonstration de supériorité sur les monothérapies dans le résumé (PMID 35401868). Séparément, chez l'humain, l'épalrestat a ralenti la baisse de conduction nerveuse à 3 ans (PMID 16801576) et la vitamine D a réduit la douleur neuropathique dans des méta-analyses (PMID 32089370 ; 42776121).",
  "clinical_evidence_en": "Zero human trials combine vitamin D3 and epalrestat in PubMed or ClinicalTrials.gov. Preclinically, either an aldose reductase inhibitor or vitamin D3 separately rescued hyperglycemic Schwann cell de-differentiation (PMID 25998127), and oral co-administration improved cognitive and hippocampal outcomes in diabetic rats, though the abstract does not demonstrate superiority over monotherapy (PMID 35401868). Separately in humans, epalrestat preserved nerve conduction velocity over 3 years (PMID 16801576), while vitamin D meta-analyses showed reduced neuropathic pain (PMID 32089370; 42776121) without altering HbA1c.",
  "guidance_fr": "L'épalrestat étant un médicament sur ordonnance (commercialisé notamment au Japon, non disponible partout), toute association ou adaptation avec de la vitamine D3 doit être discutée exclusivement avec le médecin prescripteur ou le pharmacien. Aucune posologie personnelle ne doit être initiée en automédication. En pratique médicale, le praticien peut évaluer la pertinence d'un dosage de 25(OH)D (et de la calcémie si dose élevée), ainsi que le suivi hépatique et digestif habituel lié à l'épalrestat (élévation possible des transaminases ; PMID 18447661 et données animales PMID 28204799).",
  "guidance_en": "Because epalrestat is a prescription medication (approved in countries such as Japan, not marketed globally), any decision to combine or adjust vitamin D3 alongside it must be discussed solely with the prescribing physician or pharmacist. Do not self-initiate therapeutic regimens or high-dose supplementation. Clinicians commonly review serum 25(OH)D (and calcium if elevated intakes are considered) alongside the routine liver enzyme and gastrointestinal monitoring warranted for epalrestat therapy (PMID 18447661; mouse hepatic stress data PMID 28204799).",
  "pmids": [
    "35401868",
    "25998127",
    "16801576",
    "18447661",
    "28204799",
    "24529992",
    "32089370",
    "42776121"
  ],
  "refs": [
    {
      "label": "Kulkarni et al. 2022 (Cogn Neurodyn) - Vitamin D + Epalrestat in diabetic rats",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35401868/"
    },
    {
      "label": "Hao et al. 2015 (J Biol Chem) - Sorbitol, Igf1, ARI or vitamin D3 in Schwann cells",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25998127/"
    },
    {
      "label": "Hotta et al. 2006 (Diabetes Care) - 3-year ADCT epalrestat trial in DPN",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16801576/"
    },
    {
      "label": "Ramirez & Borja 2008 (Pharmacotherapy) - Epalrestat efficacy and safety review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18447661/"
    },
    {
      "label": "Bikle 2014 (Chem Biol) - Vitamin D metabolism and VDR mechanisms",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24529992/"
    },
    {
      "label": "Alrabadi et al. 2026 (Nutr Neurosci) - Vitamin D and DPN meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42776121/"
    }
  ]
}
```