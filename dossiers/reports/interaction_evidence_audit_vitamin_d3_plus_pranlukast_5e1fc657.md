<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_pranlukast | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

# Clinical Pharmacology Audit: Vitamin D3 + Pranlukast

## Classification
- **Pair**: Vitamin D3 (cholecalciferol, OTC) x Pranlukast (CysLT1 receptor antagonist, Rx; approved in Japan, South Korea, and China; not FDA/EMA approved)
- **Verdict / Interaction Type**: `NEUTRAL`
- **Severity**: `1 / 4` (benign; no established clinically significant interaction)

## 1. Direct Human Evidence
Targeted NCBI PubMed searches returned **zero** clinical trials, pharmacokinetic drug-drug interaction (DDI) studies, or case reports directly evaluating vitamin D3 (cholecalciferol, calcitriol, or 25(OH)D) combined with pranlukast. This assessment relies on validated microsomal, hepatocyte, pharmacokinetic, and class-level clinical evidence.

## 2. Pharmacokinetic Evaluation
- **Pranlukast as perpetrator**: In human liver microsomes, pranlukast competitively inhibits CYP2C9 (Ki = 3.82 ± 0.50 µM; no effect on CYP3A4 midazolam 1-hydroxylation, CYP2C19, CYP1A2, CYP2D6, or CYP2E1; PMID 15370959) and reversibly inhibits CYP2C8/2C9 (Ki = 3.9 µM) and CYP3A4 (Ki = 4.1 µM; PMID 19336906). Crucially, Yoneda et al. reported hepatic-inlet unbound concentration ratios ([I]in,max,u/Ki) of **0.004** and **0.003** (~300-fold below concern thresholds), indicating minimal risk of altering CYP2C8/2C9 or CYP3A4 substrates clinically. Thus, disruption of vitamin D3 activation (CYP2R1/CYP27A1, CYP27B1) or catabolism (CYP24A1 and CYP3A4-mediated 4-hydroxylation to 4β,25(OH)2D3; PMID 22205755) is unlikely.
- **Vitamin D3 as perpetrator**: In 2D and 3D human hepatocyte models, 1α,25(OH)2D3 upregulates CYP3A4 mRNA and midazolam 1'-hydroxylation via VDR activation (with PXR/CAR involvement), while leaving most other CYP, phase II, and transporter genes largely unaffected (PMID 35184385). Clinically, vitamin D 800 IU/day for 6 weeks (n = 16) lowered atorvastatin and active metabolite concentrations alongside further cholesterol reductions (PMID 18754003), signaling caution for sensitive CYP3A4 substrates.
- **Why pranlukast is buffered**: Although CYP3A4 is its principal CYP isoform in vitro, ketoconazole and anti-CYP3A4 antibodies inhibited pranlukast metabolism by **<50%** (PMID 19336906), pointing to substantial non-CYP clearance. In a randomized crossover study of 16 healthy male volunteers, potent CYP3A4 inhibition by clarithromycin (200 mg twice daily for 7 days) barely altered pranlukast 225 mg exposure: AUC(0-∞) GMR **1.06** (90% CI 0.91–1.24) and Cmax GMR **1.17** (90% CI 0.95–1.45) (PMID 19122337). No trial has tested strong CYP3A4 inducers or active calcitriol with pranlukast, so a minor theoretical induction effect cannot be completely excluded at supraphysiologic vitamin D doses.
- **Absorption**: Both agents are poorly water-soluble. Pranlukast shows an upper-GI absorption window (distal small bowel and colon AUC0-24 ~1/7 and ~1/70 of gastric delivery) with meal-influenced exposure (PMID 24316098). No chelation or competitive absorption blockade with vitamin D3 is documented.

## 3. Pharmacodynamic & Safety Evaluation
- **No proven asthma synergy**: The updated 2023 Cochrane review (20 double-blind RCTs; 1,155 children, 1,070 adults; PMID 36744416) found **no effect** of vitamin D supplementation (mostly cholecalciferol) on asthma exacerbations requiring systemic corticosteroids (OR **1.04**, 95% CI 0.81–1.34; 14 studies, n = 1,778; high-quality evidence), exacerbation rate ratio (0.86, 0.62–1.19), or secondary asthma control outcomes. A `SYNERGY` label is therefore unsupported.
- **Safety**: No overlapping bleeding, serotonergic, QT, or renal risk is known. Serious adverse events were similar across vitamin D and placebo arms in the Cochrane review (OR 0.89, 0.56–1.41), with sporadic hypercalciuria, hypervitaminosis D, kidney stones, GI symptoms, and mild itch reported. Per NIH ODS, the adult tolerable upper intake level is 4,000 IU (100 µg)/day.

## 4. Guidance (Physician/Pharmacist Discussion Only)
Pranlukast is a prescription controller drug. Patients should review any vitamin D3 supplementation—particularly high-dose regimens or active analogs (calcitriol, alfacalcidol)—with their physician or pharmacist, never replace prescribed asthma therapy with supplements, and seek prompt care for worsening symptoms.

## Verified PMIDs
19122337, 19336906, 15370959, 22205755, 35184385, 18754003, 36744416, 24316098.

```json
{
  "id": "vitamin_d3_plus_pranlukast",
  "pair_a": "Vitamin D3",
  "pair_b": "Pranlukast",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Pranlukast",
  "name_en": "Vitamin D3 + Pranlukast",
  "subtitle_fr": "Aucune interaction clinique directe documentée ; risque pharmacocinétique faible et synergie asthmatique non démontrée.",
  "subtitle_en": "No direct clinical interaction documented; low pharmacokinetic risk and unproven additive asthma benefit.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) faute d’étude clinique directe et de signal de sécurité connu chez l’humain. Aux doses nutritionnelles usuelles de vitamine D3, aucune interaction pharmacocinétique cliniquement significative avec le pranlukast n’est attendue. La vitamine D3 ne présente pas non plus de synergie prouvée sur le contrôle de l’asthme et ne doit jamais remplacer le traitement prescrit.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4) due to the absence of direct human interaction studies or documented safety signals. At routine nutritional vitamin D3 intakes, no clinically meaningful pharmacokinetic interaction with pranlukast is expected. Vitamin D3 also lacks proven additive synergy for asthma control and must never substitute for prescribed controller therapy.",
  "mechanism_fr": "In vitro, le pranlukast inhibe le CYP2C8/2C9 (Ki ≈ 3,8–3,9 µM) et faiblement le CYP3A4 (Ki = 4,1 µM), mais ses ratios [I]in,max,u/Ki (0,003–0,004) sont ~300 fois sous le seuil d’alerte, écartant un effet clinique probable sur le métabolisme de la vitamine D3 (hydroxylations CYP2R1/CYP27A1/CYP27B1 et catabolisme CYP24A1/CYP3A4). Inversement, la forme active 1α,25(OH)2D3 induit le CYP3A4 hépatique via VDR (avec implication PXR/CAR) dans les hépatocytes humains, un mécanisme compatible avec la baisse d’exposition à l’atorvastatine observée en clinique. Toutefois, le pranlukast dépend aussi de voies non-CYP : le kétoconazole inhibe <50 % de son métabolisme in vitro et la clarithromycine ne modifie guère sa pharmacocinétique. Aucune chélation ni compétition d’absorption majeure n’est décrite.",
  "mechanism_en": "In vitro, pranlukast inhibits CYP2C8/2C9 (Ki ~3.8–3.9 µM) and variably CYP3A4 (Ki = 4.1 µM), yet hepatic-inlet [I]in,max,u/Ki ratios (0.003–0.004) lie ~300-fold below concern thresholds, making a clinical impact on vitamin D3 pathways (CYP2R1/CYP27A1/CYP27B1 activation; CYP24A1/CYP3A4 catabolism) unlikely. Conversely, active 1α,25(OH)2D3 induces hepatic CYP3A4 via VDR activation (with PXR/CAR involvement) in human hepatocyte models, consistent with lower exposure reported clinically for drugs such as atorvastatin. However, pranlukast relies substantially on non-CYP clearance: ketoconazole inhibits <50% of its metabolism in vitro, and clarithromycin minimally alters human exposure. No chelation or major transporter blockade is established.",
  "clinical_evidence_fr": "Aucun essai clinique ni cas rapporté n’évalue directement l’association vitamine D3 + pranlukast sur PubMed. Chez 16 volontaires sains, l’inhibiteur puissant du CYP3A4 clarithromycine (200 mg 2×/j, 7 jours) n’a pratiquement pas modifié l’exposition au pranlukast 225 mg (ASC0-∞ GMR 1,06 [IC90 % 0,91–1,24] ; Cmax 1,17 [0,95–1,45]). À l’inverse, 800 UI/j de vitamine D (6 semaines, n = 16) ont abaissé les concentrations d’atorvastatine et de ses métabolites actifs, signal compatible avec un effet sur des substrats sensibles du CYP3A4, non étudié pour le pranlukast. La méta-analyse Cochrane 2023 (20 essais, 1 155 enfants et 1 070 adultes) ne retrouve aucune réduction des exacerbations asthmatiques (OR 1,04 [IC95 % 0,81–1,34]).",
  "clinical_evidence_en": "No clinical trial or case report directly evaluates vitamin D3 combined with pranlukast in PubMed. In 16 healthy volunteers, potent CYP3A4 inhibition by clarithromycin (200 mg twice daily, 7 days) produced minimal change in single-dose pranlukast 225 mg exposure (AUC0-∞ GMR 1.06 [90% CI 0.91–1.24]; Cmax 1.17 [0.95–1.45]). Conversely, vitamin D 800 IU/day for 6 weeks (n = 16) lowered atorvastatin and active metabolite levels, a pattern consistent with CYP3A4-related DDI potential for sensitive drugs—though untested with pranlukast. The 2023 Cochrane review (20 RCTs; 1,155 children, 1,070 adults) found no reduction in asthma exacerbations requiring systemic corticosteroids (OR 1.04 [95% CI 0.81–1.34]).",
  "guidance_fr": "Le pranlukast est un médicament de prescription (commercialisé au Japon, en Corée et en Chine ; non autorisé FDA/EMA). Avant d’introduire ou d’ajuster une supplémentation en vitamine D3 — surtout à forte dose ou sous forme active (calcitriol, alfacalcidol) — demandez l’avis de votre médecin ou pharmacien. Ne dépassez pas la limite supérieure de sécurité adulte sans suivi médical (4 000 UI / 100 µg par jour selon le NIH ODS) et ne modifiez jamais votre traitement de fond asthmatique sur la base d’un complément alimentaire. Consultez rapidement en cas d’aggravation des symptômes respiratoires.",
  "guidance_en": "Pranlukast is a prescription medication (approved in Japan, South Korea, and China; not FDA/EMA approved). Discuss any vitamin D3 supplementation—especially high-dose regimens or active analogs (calcitriol, alfacalcidol)—with your prescribing physician or pharmacist. Avoid exceeding the adult tolerable upper intake level without medical supervision (4,000 IU / 100 µg daily per NIH ODS), and never alter or discontinue prescribed asthma therapy in favor of a supplement. Seek prompt medical evaluation if respiratory symptoms worsen.",
  "pmids": [
    "19122337",
    "19336906",
    "15370959",
    "22205755",
    "35184385",
    "18754003",
    "36744416",
    "24316098"
  ],
  "refs": [
    {
      "label": "Nakade et al. (2008) — Clarithromycin & Pranlukast PK in Healthy Volunteers (PMID 19122337)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19122337/"
    },
    {
      "label": "Yoneda et al. (2009) — Pranlukast Metabolism & CYP Inhibition in HLMs (PMID 19336906)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19336906/"
    },
    {
      "label": "Liu et al. (2004) — Pranlukast & Zafirlukast CYP450 Inhibition (PMID 15370959)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15370959/"
    },
    {
      "label": "Wang et al. (2012) — CYP3A4-Dependent Vitamin D Catabolism (PMID 22205755)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22205755/"
    },
    {
      "label": "Pavek et al. (2022) — Calcitriol CYP3A4 Induction in Human Hepatocytes (PMID 35184385)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35184385/"
    },
    {
      "label": "Williamson et al. (2023) — Cochrane Review: Vitamin D for Asthma (PMID 36744416)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36744416/"
    }
  ]
}
```