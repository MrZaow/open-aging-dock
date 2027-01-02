<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_propranolol_traumatic_memory_reactivation_in_pts | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Propranolol (PTSD Traumatic Memory Reactivation)

**Classification:** `NEUTRAL` (Severity: `1/4` — no direct clinically significant interaction known at standard nutritional doses; **unproven combination synergy**).

### 1. Direct Combination Evidence
A live NCBI PubMed audit identified **no human randomized controlled trials, cohort studies, case reports, or clinical pharmacokinetic interaction trials** testing co-administered vitamin D3 (cholecalciferol) with pre-reactivation propranolol for PTSD. Available hits mentioning both agents involve unrelated migraine preventive network meta-analyses comparing separate monotherapies (not combined PTSD protocols) or preclinical animal/cellular models (e.g., cirrhotic rat portal pressure, diabetic rat muscle adrenoceptor expression), which cannot establish human efficacy or safety for trauma memory reconsolidation.

### 2. Pharmacokinetic & Metabolic Assessment
- **Propranolol:** Undergoes extensive hepatic first-pass metabolism primarily via **CYP1A2** and **CYP2D6** (with **CYP2C19** substrate involvement and glucuronidation); FDA/DailyMed labeling notes no meaningful handling difference between CYP2D6 extensive and poor metabolizers in healthy adults, while 4-hydroxypropranolol is a weak CYP2D6 inhibitor.
- **Vitamin D3 (Cholecalciferol):** Hydroxylated to 25(OH)D primarily by **CYP2R1**, activated to 1,25(OH)₂D (calcitriol) by renal CYP27B1, and catabolized by CYP24A1 (with minor inducible CYP3A4 involvement). Although calcitriol can transcriptionally upregulate **CYP3A4** via the vitamin D receptor (VDR) in intestinal and hepatic cells (PMID `22903070`), clinical impact on systemic drug clearance at standard supplemental intakes remains unestablished and does not target propranolol's primary CYP1A2/CYP2D6 pathways.
- **Absorption / Food Effect Nuance:** Oral propranolol bioavailability increases with food, whereas fat-soluble vitamin D3 is commonly taken with a meal. Maintaining consistent meal timing around scheduled pre-reactivation sessions (rather than concern over direct vitamin D3 chemical interference) is a practical consideration to discuss with the prescribing team.
- **Interaction Databases:** Standard references list no direct drug-drug interaction between cholecalciferol and propranolol.

### 3. Pharmacodynamic & Single-Agent Context
- **Propranolol for PTSD Memory Reactivation (Off-Label Rx):** Findings remain mixed. Brunet et al. 2018 (PMID `29325446`, n=60 RCT) showed significant CAPS and PCL-S reductions over 6 weekly pre-reactivation sessions versus placebo, whereas Roullet et al. 2021 (PMID `33612830`, n=66 RCT) found no overall superiority over placebo at 1 week post-treatment (with sustained decline only in a severe baseline PTSD subgroup, PCL-S ≥ 65). Meta-analyses yield modest, heterogeneous effects in clinical samples (Pigeon et al. 2022, PMID `35361699`, 12 clinical studies, n=446, Hedges' g = −0.42, p=0.010) and highlight significant risk of bias across most trials (Astill Wright et al. 2021, PMID `34480016`, 25 RCTs).
- **Vitamin D3 in PTSD:** Evidence is primarily observational and mechanistic—not combined interventional proof. Lower 25(OH)D levels and vitamin D-binding protein (Gc) variants (`rs4588`, `rs7041`) correlated with PTSD in the SHIP-1 trauma-exposed population cohort (Terock et al. 2020, PMID `31518608`, n=1,653; deficiency OR = 2.02, p=0.028), and serum 25(OH)D tracked HPA-axis hormones in a recent cohort of 96 trauma patients (Ge et al. 2025, PMID `41089663`).
- **Safety Boundary:** At excessive intakes exceeding the adult tolerable upper intake level of **100 µg/day (4,000 IU/day)** (EFSA 2023, PMID `37560437`; NIH ODS), vitamin D toxicity can cause hypercalcemia and hypercalciuria, theoretically elevating cardiac arrhythmia/conduction risk—a relevant caution in patients receiving any heart-rate-lowering beta-blocker, though not a routine interaction at physiologic doses.

### 4. Clinical Safety Framing (Discussion Only)
Propranolol is a prescription beta-blocker carrying cardiopulmonary and metabolic precautions (hypotension, bradycardia, bronchospasm, withdrawal risk, masking of hypoglycemia) and its PTSD reconsolidation use is strictly specialist-guided and off-label. Patients should review all supplements, baseline 25(OH)D status, and meal timing around sessions exclusively with their physician or pharmacist—never self-initiating or modifying prescription medication.

```json
{
  "id": "vitamin_d3_plus_propranolol_traumatic_memory_reactivation_in_pts",
  "pair_a": "Vitamin D3",
  "pair_b": "Propranolol (traumatic memory reactivation in PTSD)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Propranolol (réactivation mnésique TSPT)",
  "name_en": "Vitamin D3 + Propranolol (PTSD memory reactivation)",
  "subtitle_fr": "Aucune interaction pharmacocinétique majeure documentée ni essai combiné chez l'humain ; suivi médical indispensable pour le propranolol hors AMM.",
  "subtitle_en": "No major documented PK/PD interaction and no human combination trials; physician supervision required for off-label propranolol.",
  "verdict_fr": "Interaction jugée neutre (sévérité 1/4) aux apports nutritionnels usuels : aucune interaction pharmacocinétique ou pharmacodynamique directe cliniquement significative n'est documentée entre la vitamine D3 (cholécalciférol) et le propranolol. Cependant, aucun essai humain ne démontre de synergie entre les deux pour la réactivation de souvenirs traumatiques dans le TSPT. Le propranolol restant un bêtabloquant sur ordonnance utilisé hors AMM dans ce protocole, toute association doit être discutée avec le médecin ou le pharmacien.",
  "verdict_en": "Rated neutral (severity 1/4) at standard nutritional intakes: no clinically significant direct pharmacokinetic or pharmacodynamic interaction is documented between vitamin D3 (cholecalciferol) and propranolol. However, no human clinical trials demonstrate synergy between the two for traumatic memory reactivation in PTSD. Because propranolol is a prescription beta-blocker used off-label in this specialist protocol, any concurrent supplementation or timing adjustment should be discussed strictly with a physician or pharmacist.",
  "mechanism_fr": "Les voies métaboliques majeures ne se chevauchent pratiquement pas. Le propranolol subit une oxydation hépatique principalement via CYP1A2 et CYP2D6 (ainsi que CYP2C19 et glucuronidation), sans différence notable entre métaboliseurs CYP2D6 lents et rapides selon le RCP FDA. La vitamine D3 est activée par CYP2R1 puis CYP27B1 et catabolisée par CYP24A1 (avec une voie mineure CYP3A4). Le calcitriol peut induire CYP3A4 via le récepteur VDR in vitro, sans impact clinique établi sur le propranolol. Point pratique : les repas augmentent la biodisponibilité orale du propranolol et favorisent l'absorption liposoluble de la vitamine D3.",
  "mechanism_en": "Major metabolic pathways show minimal overlap. Propranolol undergoes extensive hepatic metabolism mainly via CYP1A2 and CYP2D6 (plus CYP2C19 and glucuronidation), with FDA labeling noting no substantial handling difference between CYP2D6 extensive and poor metabolizers. Vitamin D3 is activated via CYP2R1 and CYP27B1 and cleared via CYP24A1 (plus minor inducible CYP3A4). Although 1,25(OH)2D can upregulate CYP3A4 transcription via VDR, no clinically relevant effect on propranolol clearance is established. Note that food increases oral propranolol bioavailability while aiding fat-soluble vitamin D3 absorption.",
  "clinical_evidence_fr": "Aucun essai contrôlé randomisé, étude de cohorte ni étude pharmacocinétique n'évalue l'association vitamine D3 + propranolol dans le TSPT (les études précliniques chez le rat ne s'appliquent pas à la clinique humaine). Pour le propranolol en pré-réactivation, les résultats sont contrastés : l'essai de Brunet 2018 (n=60) a montré une baisse significative des scores CAPS et PCL-S versus placebo, mais l'essai de Roullet 2021 (n=66) n'a pas retrouvé de supériorité globale à 1 semaine (signal seulement chez les cas sévères). Les méta-analyses rapportent un effet modeste mais hétérogène (Pigeon 2022, g=-0,42) et un risque de biais notable (Astill Wright 2021). Pour la vitamine D3, les liens avec le TSPT restent surtout observationnels (SHIP-1, n=1 653 ; axe HPA, n=96).",
  "clinical_evidence_en": "No randomized controlled trial, cohort study, or clinical pharmacokinetic study evaluates combined vitamin D3 plus propranolol in PTSD (rat preclinical studies do not translate directly to human memory reactivation). Evidence for pre-reactivation propranolol alone is mixed: Brunet 2018 (n=60) reported significant CAPS and PCL-S reductions versus placebo, whereas Roullet 2021 (n=66) found no overall superiority 1 week post-treatment (benefit suggested only in severe PTSD). Meta-analyses report modest, heterogeneous effects (Pigeon 2022, g=-0.42) alongside notable risk of bias (Astill Wright 2021). Vitamin D3 data in PTSD remain largely observational (SHIP-1, n=1,653; HPA-axis cohort, n=96).",
  "guidance_fr": "Toute démarche impliquant du propranolol pour la réactivation de souvenirs traumatiques relève exclusivement d'une discussion médicale et d'un encadrement psychiatrique spécialisé (risques cardiovasculaires, bronchospasme, hypotension, bradycardie). Signaler la prise de vitamine D3 au médecin ou au pharmacien afin d'évaluer le statut en 25(OH)D si besoin et la cohérence des horaires de prise par rapport aux repas (biodisponibilité du propranolol). Éviter tout excès en vitamine D3 au-delà de la limite supérieure de sécurité adulte fixée à 100 µg/jour (4 000 UI/jour) par l'EFSA (2023) et le NIH ODS, en raison du risque théorique d'hypercalcémie et de troubles du rythme cardiaque.",
  "guidance_en": "Any use of propranolol for traumatic memory reactivation requires strict physician/pharmacist discussion and specialist psychiatric oversight (cardiovascular effects, hypotension, bradycardia, bronchospasm risk). Disclose vitamin D3 use to your clinician or pharmacist so 25(OH)D status can be assessed if appropriate and meal timing around propranolol sessions stays consistent (food affects oral propranolol absorption). Avoid exceeding the adult tolerable upper intake level of 100 mcg/day (4,000 IU/day) set by EFSA (2023) and NIH ODS to prevent hypercalcemia and theoretical cardiac arrhythmia risk. Never adjust prescription therapy independently.",
  "pmids": [
    "29325446",
    "33612830",
    "35361699",
    "34480016",
    "31518608",
    "41089663",
    "22903070",
    "37560437"
  ],
  "refs": [
    {
      "label": "Brunet et al. 2018 - Pre-reactivation propranolol RCT in PTSD (Am J Psychiatry)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29325446/"
    },
    {
      "label": "Roullet et al. 2021 - Traumatic memory reactivation RCT in PTSD (Neuropsychopharmacology)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33612830/"
    },
    {
      "label": "Pigeon et al. 2022 - Propranolol reconsolidation meta-analysis (J Psychiatry Neurosci)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35361699/"
    },
    {
      "label": "Terock et al. 2020 - Vitamin D status and Gc variants in PTSD (SHIP-1 cohort)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31518608/"
    },
    {
      "label": "Lindh et al. 2012 - Vitamin D and CYP3A4/VDR drug-metabolising enzymes",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22903070/"
    },
    {
      "label": "NIH ODS - Vitamin D Health Professional Fact Sheet (UL 100 mcg / 4,000 IU)",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```