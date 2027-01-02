<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_mexiletine_als_hyperexcitability | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Summary
- **Verdict:** **NEUTRAL** (`severity = 1/4`)
- **Pair:** Vitamin D3 (OTC cholecalciferol) × Mexiletine (Rx Class IB antiarrhythmic studied off-label for ALS hyperexcitability and muscle cramps)
- **Direct human interaction studies:** **None identified** on PubMed (the sole co-mention hit, PMID `20301639`, is a GeneReviews chapter on myotonic dystrophy type 2 rather than an interaction study).

### Pharmacokinetic Assessment
1. **Hepatic CYP450 pathways (no meaningful overlap):**
   - Mexiletine is hydroxylated predominantly by **CYP2D6** with a secondary contribution from **CYP1A2** (7–30% of *p*- and 2-hydroxylase activity in human liver microsomes; Nakajima et al., 1998, PMID `9690950`).
   - Vitamin D3 undergoes hepatic 25-hydroxylation (CYP2R1/CYP27A1), renal 1α-hydroxylation (CYP27B1), and catabolism (CYP24A1). It is not established as an inhibitor or inducer of CYP2D6 or CYP1A2. Reported vitamin D–drug nuclear receptor cross-talk (VDR/PXR) involves **CYP3A4** substrates such as atorvastatin (Robien et al., 2013, PMID `23307906`).
2. **Renal excretion and urinary pH (no expected shift):**
   - Mexiletine elimination is strongly pH-dependent: plasma half-life increased from **2.8 h** at urinary pH 5.0 (57.5% excreted unchanged in 48 h) to **8.6 h** at pH 8.0 (Kiddie et al., 1974, PMID `22454952`). Cholecalciferol does not acidify or alkalinize urine.
3. **Absorption / chelation:** No gastrointestinal binding or chelation pathway connects fat-soluble cholecalciferol with oral mexiletine hydrochloride.

### Pharmacodynamic & Disease-Specific Clinical Evidence
- **Mexiletine in ALS:**
  - *Phase II safety/cramps RCT (Weiss et al., 2016, PMID `26911633`):* 60 sporadic ALS patients randomized to placebo, 300 mg/d, or 900 mg/d for 12 weeks. Dose-dependent cramp frequency reduction (300 mg: 31% of placebo, *p* = 0.047; 900 mg: 16% of placebo, *p* = 0.002), but 32% discontinued at 900 mg/d vs 5% placebo (*p* = 0.026). No ALSFRS-R or SVC progression benefit.
  - *Crossover cramp RCT (Oskarsson et al., 2018, PMID `29510461`):* Mexiletine 150 mg twice daily reduced cramp frequency by 1.8 cramps/day (5.3 placebo → 3.5 mexiletine) and severity by 15/100 units (*p* = 0.01) without altering fasciculations.
  - *Hyperexcitability RCT (Weiss et al., 2021, PMID `33340120`):* 20 ALS patients randomized to placebo vs 300 or 600 mg/d for 4 weeks. Resting motor threshold remained unchanged vs placebo increase (*p* = 0.039), with secondary reductions in MEP amplitude (*p* = 0.013) and accommodation half-time (*p* = 0.002).
- **Vitamin D3 in ALS:**
  - *6-month cholecalciferol RCT (Trojsi et al., 2020, PMID `31197218`):* 48 ALS patients with 25(OH)D <30 ng/mL randomized to 50,000, 75,000, or 100,000 IU/month (33 analyzed at 6 months). Higher doses increased serum 25(OH)D more than 50,000 IU/month, but no significant differences appeared in ALSFRS-R or UMN scores (*p* > 0.05).
- **Hypercalcemia caveat (indirect electrolyte risk):** Excess chronic vitamin D3 intake can induce persistent hypercalciuria and hypercalcemia—particularly alongside supplemental calcium or thiazide diuretics (PMID `23307906`). EFSA (2023, PMID `37560437`) established a LOAEL of **250 µg/day** and maintained the adult Tolerable Upper Intake Level (UL) at **100 µg VDE/day (4,000 IU/day)**. Because mexiletine is a Class IB antiarrhythmic requiring baseline electrolyte and cardiac evaluation (EMA Namuscla EPAR), avoiding unmonitored hypercalcemia is prudent clinical practice.

### Clinical Safety Framing (Physician / Pharmacist Discussion Only)
- Standard-intake vitamin D3 and mexiletine have no documented direct interaction, so **NEUTRAL (1/4)** avoids spurious alert fatigue.
- Because mexiletine is a narrow-therapeutic-index prescription drug (used off-label in ALS), patients must discuss any supplement—including dose, calcium co-supplementation, or thiazide use—with their **prescribing neurologist, physician, or pharmacist**.
- No personal dosing recommendation is provided here; clinicians decide whether 25(OH)D, serum calcium, or ECG follow-up is appropriate.

```json
{
  "id": "vitamin_d3_plus_mexiletine_als_hyperexcitability",
  "pair_a": "Vitamin D3",
  "pair_b": "Mexiletine (ALS Hyperexcitability)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Mexilétine (hyperexcitabilité SLA)",
  "name_en": "Vitamin D3 + Mexiletine (ALS Hyperexcitability)",
  "subtitle_fr": "Aucune interaction CYP2D6/CYP1A2 ou pH urinaire documentée ; absence de synergie prouvée sur la SLA",
  "subtitle_en": "No documented CYP2D6/CYP1A2 or urinary pH interaction; no proven clinical synergy in ALS",
  "verdict_fr": "Interaction NEUTRE (sévérité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique cliniquement significative n'est documentée chez l'humain entre la vitamine D3 à apport standard et la mexilétine. Toutefois, aucun essai clinique n'a évalué leur co-administration et aucune synergie démontrée n'est établie sur l'hyperexcitabilité motrice dans la SLA. Seul un excès chronique de vitamine D3 induisant une hypercalcémie pourrait perturber indirectement l'excitabilité membranaire.",
  "verdict_en": "NEUTRAL interaction (severity 1/4): no clinically significant pharmacokinetic or pharmacodynamic interaction is documented in humans between standard-intake vitamin D3 and mexiletine. However, no clinical trial has evaluated their co-administration, and no proven synergy is established for motor hyperexcitability in ALS. Only chronic vitamin D3 excess causing hypercalcemia could theoretically disturb membrane excitability alongside a Class IB antiarrhythmic.",
  "mechanism_fr": "La mexilétine (antiarythmique de classe IB, bloqueur sodique) est principalement hydroxylée au niveau hépatique par le CYP2D6 et secondairement par le CYP1A2 (7 à 30 % ; PMID 9690950). Sa clairance rénale dépend fortement du pH urinaire : demi-vie de 2,8 h à pH 5,0 contre 8,6 h à pH 8,0 (PMID 22454952). La vitamine D3 (cholécalciférol), activée par les cytochromes CYP2R1/CYP27A1 et CYP27B1 puis catabolisée par CYP24A1, n'est pas un inhibiteur ni un inducteur cliniquement pertinent du CYP2D6 ou du CYP1A2, et ne modifie pas le pH urinaire. Ses effets transcriptionnels via VDR/PXR concernent surtout le CYP3A4 (ex. atorvastatine ; PMID 23307906). En pharmacodynamie, seule une hypercalcémie toxique induite par un surdosage en vitamine D3 pourrait altérer l'équilibre électrolytique cardiaque et neuromusculaire.",
  "mechanism_en": "Mexiletine (a Class IB antiarrhythmic sodium-channel blocker) undergoes hepatic hydroxylation primarily via CYP2D6 and secondarily via CYP1A2 (7–30%; PMID 9690950). Its renal elimination is highly pH-dependent, with half-life lengthening from 2.8 h at urine pH 5.0 to 8.6 h at pH 8.0 (PMID 22454952). Vitamin D3 (cholecalciferol), activated via CYP2R1/CYP27A1 and CYP27B1 and cleared via CYP24A1, is not a clinically relevant CYP2D6 or CYP1A2 inhibitor/inducer and does not alter urinary pH. Its nuclear-receptor cross-talk (VDR/PXR) primarily relates to CYP3A4 substrates such as atorvastatin (PMID 23307906). Pharmacodynamically, only toxic hypercalcemia from excess vitamin D3 could indirectly shift cardiac or neuromuscular membrane excitability.",
  "clinical_evidence_fr": "La recherche PubMed directe ne retrouve aucun essai d'interaction ni d'association vitamine D3 + mexilétine (uniquement une mention fortuite dans un article de synthèse sur la dystrophie myotonique de type 2). Les données disponibles portent séparément sur chaque agent : dans la SLA, la mexilétine a montré en phase II une réduction dose-dépendante des crampes musculaires (n = 60, 300 vs 900 mg/j ; 32 % d'arrêts à 900 mg/j ; PMID 26911633) et en essai croisé (150 mg x 2/j ; −1,8 crampe/j ; PMID 29510461), ainsi que des signes préliminaires sur l'hyperexcitabilité corticale et axonale (n = 20 ; PMID 33340120), sans effet démontré sur la progression SLA (ALSFRS-R). Un essai randomisé de vitamine D3 dans la SLA (n = 48 ; 50 000 à 100 000 UI/mois sur 6 mois) n'a pas modifié les scores ALSFRS-R ni UMN (PMID 31197218). La revue systématique de Robien et al. (PMID 23307906) ne signale aucune interaction avec la mexilétine.",
  "clinical_evidence_en": "Direct PubMed searching identifies zero clinical interaction or co-administration studies for vitamin D3 plus mexiletine (only an incidental co-mention in a myotonic dystrophy type 2 review). Separate human evidence exists for each agent: in ALS, mexiletine reduced muscle cramp frequency in a phase II RCT (n=60, 300 vs 900 mg/d; 32% discontinuation at 900 mg/d; PMID 26911633) and a crossover RCT (150 mg twice daily; −1.8 cramps/day; PMID 29510461), and showed preliminary changes in cortical/axonal excitability (n=20; PMID 33340120), without altering ALSFRS-R progression. A 6-month cholecalciferol RCT in ALS (n=48; 50,000–100,000 IU/month) showed no effect on ALSFRS-R or UMN scores (PMID 31197218). The Robien et al. systematic review (PMID 23307906) reports no mexiletine interaction.",
  "guidance_fr": "La mexilétine est un médicament de prescription à marge thérapeutique étroite (usage hors AMM dans la SLA) exigeant un suivi cardiaque et électrolytique médical : toute décision d'associer, d'adapter ou d'interrompre la vitamine D3 relève exclusivement d'une discussion avec le neurologue, le médecin prescripteur ou le pharmacien. Signaler toute supplémentation, notamment à forte dose, ainsi que toute prise concomitante de calcium ou de diurétique thiazidique (risque d'hypercalcémie ; PMID 23307906). À titre informatif, la limite supérieure de sécurité (UL) de l'EFSA pour l'adulte est de 100 µg/j (4 000 UI/j ; critère critique : hypercalciurie persistante ; PMID 37560437). En cas de déficit documenté en 25(OH)D, le médecin peut encadrer le bilan biologique (calcémie, 25(OH)D) et le suivi ECG si indiqué. Ne pas modifier la posologie de mexilétine sans avis médical.",
  "guidance_en": "Mexiletine is a narrow-therapeutic-index prescription antiarrhythmic (used off-label in ALS) requiring medical cardiac and electrolyte oversight: any decision to add, adjust, or stop vitamin D3 must be discussed strictly with the prescribing neurologist, physician, or pharmacist. Disclose all vitamin D3 supplements—especially high-dose products—plus any concurrent calcium or thiazide diuretics (hypercalcemia risk; PMID 23307906). For general reference only, the EFSA adult Tolerable Upper Intake Level (UL) is 100 µg/day (4,000 IU/day), anchored to persistent hypercalciuria (PMID 37560437). When 25(OH)D deficiency is documented, clinicians determine whether serum calcium/25(OH)D checks or ECG monitoring are warranted. Never initiate or alter mexiletine dosing without medical supervision.",
  "pmids": [
    "33340120",
    "26911633",
    "29510461",
    "31197218",
    "9690950",
    "22454952",
    "23307906",
    "37560437"
  ],
  "refs": [
    {
      "label": "Weiss et al., Muscle Nerve 2021 — Mexiletine & ALS hyperexcitability (PMID 33340120)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33340120/"
    },
    {
      "label": "Weiss et al., Neurology 2016 — Mexiletine phase II RCT in ALS (PMID 26911633)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26911633/"
    },
    {
      "label": "Trojsi et al., Eur J Clin Nutr 2020 — Vitamin D3 RCT in ALS (PMID 31197218)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31197218/"
    },
    {
      "label": "Nakajima et al., Br J Clin Pharmacol 1998 — CYP2D6/CYP1A2 metabolism (PMID 9690950)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9690950/"
    },
    {
      "label": "Robien et al., Nutr Clin Pract 2013 — Drug–vitamin D review (PMID 23307906)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "EMA EPAR — Namuscla (mexiletine) prescribing & safety overview",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/namuscla"
    }
  ]
}
```