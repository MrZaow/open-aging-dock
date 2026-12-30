<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_ramelteon | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Ramelteon (OTC × Rx)

### Verdict: `NEUTRAL` (Severity 1/4 — No Established Clinical Interaction)

There are **no published human drug–drug interaction (DDI) trials, randomized controlled trials, or case reports** evaluating the concurrent use of cholecalciferol (vitamin D3) and ramelteon (MT1/MT2 melatonin receptor agonist for sleep-onset insomnia). Standard regulatory labeling for ramelteon (Rozerem DailyMed SPL, Takeda) flags potent CYP1A2 inhibition (fluvoxamine, contraindicated), strong CYP3A4/CYP2C9 inhibitors (caution), and strong CYP inducers (rifampin), without listing vitamin D3. No overlapping risks of bleeding, serotonin toxicity, electrolyte disturbance, hepatotoxicity, nephrotoxicity, or additive CNS sedation exist.

### Pharmacokinetic Assessment

- **Ramelteon metabolic pathways (PMID: 20478852):** Obach & Ryder (2010) quantified hepatic clearance contributions in human liver microsomes as **CYP1A2 (49%)**, **CYP2C19 (42%)**, and **CYP3A4 (8.6%)**, whereas in **human intestinal microsomes only CYP3A4** contributes. In vivo strong-inhibitor shifts illustrate this multi-pathway architecture (fluvoxamine 128-fold, fluconazole 2.36-fold, ketoconazole 1.82-fold in that report).
- **VDR-mediated CYP3A4 induction (PMID: 22903070, 18754003):** Vitamin D activates the vitamin D receptor (VDR), which transcriptionally upregulates intestinal and hepatic CYP3A4 (Lindh et al., 2012). Clinical proof-of-concept exists with the CYP3A4 substrate atorvastatin: 800 IU/day of vitamin D for 6 weeks in 16 patients lowered atorvastatin and active metabolite concentrations (*P* < 0.001) while still lowering LDL-C (97 ± 28 vs 83 ± 30 mg/dL) and total cholesterol (169 ± 35 vs 157 ± 37 mg/dL, *P* < 0.005) (Schwartz, 2009). Given ramelteon's intestinal CYP3A4 first-pass clearance, high-dose vitamin D3 could **theoretically** lower ramelteon exposure slightly—yet this has never been measured in humans and remains unestablished clinically.
- **In vitro CYP inhibition caveat (PMID: 10219964):** Cholecalciferol inhibited **recombinant** CYP1A1, CYP2C8, and CYP2C19 in vitro (competitively for CYP1A1 and CYP2C19; Yamazaki & Shimada, 1999), without demonstrating clinically relevant inhibition in human liver microsomes.
- **Reverse direction & food effect:** Ramelteon has no documented effect on cholecalciferol absorption or vitamin D hydroxylation/catabolism (CYP2R1, CYP27B1, CYP24A1). However, their **optimal food conditions diverge**: vitamin D3 is fat-soluble and commonly taken with a meal containing fat, whereas ramelteon should not be taken with or immediately after a high-fat meal (delayed/blunted onset per Rozerem labeling). Separating intake naturally avoids any absorption-timing conflict.

### Pharmacodynamic Assessment (Sleep & Insomnia)

- **Why this is `NEUTRAL` rather than `SYNERGY`:** Observational data link vitamin D deficiency (25(OH)D < 20 ng/mL) to sleep disorders (OR 1.50, 95% CI 1.31–1.72), poor sleep quality (OR 1.59), and short sleep duration (OR 1.74) across 9 studies (n = 9,397; PMID: 30275418). A systematic review/meta-analysis of 19 intervention studies (13 RCTs; 3 pooled) found vitamin D supplementation reduced Pittsburgh Sleep Quality Index scores (MD −2.33, 95% CI −3.09 to −1.57, *p* < 0.001, *I*² = 0%, moderate certainty), though effects on sleep disorders, difficulty, and sleepiness were **not unanimous** (PMID: 35268051).
- Ramelteon modestly shortens latency to persistent sleep (10–19 min) and extends total sleep time (8–22 min) via MT1/MT2 agonism, with mild adverse events (headache 7%, dizziness 5%, somnolence 5%, fatigue 4%, nausea 3%) and no rebound or dependence signal (PMID: 17157111). Correcting vitamin D deficiency may independently improve background sleep quality, but **no clinical evidence supports direct pharmacological synergy** with ramelteon.

### Clinical Discussion Points (Physician / Pharmacist Only)

- Confirm with a **physician or pharmacist** before combining supplements with prescription ramelteon, particularly regarding baseline 25(OH)D status, concomitant CYP1A2/CYP2C/CYP3A4-modulating medications, hepatic status, and persistent insomnia beyond 7–10 days.
- Discuss practical timing separation (e.g., daytime mealtime vitamin D3 vs bedtime ramelteon without a high-fat meal), **without** modifying prescribed ramelteon therapy independently.
- If high-dose vitamin D3 is started or stopped while using ramelteon, simply flag any noticeable shift in sleep-onset efficacy to the prescriber.

```json
{
  "id": "vitamin_d3_plus_ramelteon",
  "pair_a": "Vitamin D3",
  "pair_b": "Ramelteon",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Rameltéon",
  "name_en": "Vitamin D3 + Ramelteon",
  "subtitle_fr": "Aucune interaction clinique établie ; nuance théorique CYP3A4 intestinal via VDR et horaires alimentaires distincts.",
  "subtitle_en": "No established clinical interaction; theoretical VDR-CYP3A4 modulation and distinct meal-timing profiles.",
  "verdict_fr": "Aucune interaction clinique documentée chez l'humain entre la vitamine D3 (cholécalciférol) et le rameltéon (agoniste MT1/MT2 sur ordonnance). Les deux composés n'induisent ni sédation additive ni toxicité partagée connue. L'association est jugée neutre : une modulation enzymatique CYP3A4 via le récepteur VDR reste purement théorique et aucune synergie pharmacologique directe n'a été évaluée dans un essai clinique combiné.",
  "verdict_en": "No human clinical interaction is documented between vitamin D3 (cholecalciferol) and ramelteon (prescription MT1/MT2 receptor agonist). The pair shows no additive sedation and no known shared toxicity. Overall evidence is neutral: VDR-mediated CYP3A4 modulation remains purely theoretical, and no combined clinical trial has demonstrated pharmacological synergy for insomnia.",
  "mechanism_fr": "Le rameltéon est métabolisé au niveau hépatique par le CYP1A2 (49 %), le CYP2C19 (42 %) et le CYP3A4 (8,6 %), et exclusivement par le CYP3A4 au niveau intestinal (premier passage). La vitamine D active le récepteur nucléaire VDR, capable d'induire la transcription du CYP3A4 intestinal et hépatique ; une réduction théorique d'exposition au rameltéon est donc envisageable sous fortes doses, mais jamais démontrée. In vitro, le cholécalciférol inhibe aussi les isoformes recombinantes CYP1A1, CYP2C8 et CYP2C19 sans impact établi sur microsomes hépatiques humains. Enfin, la vitamine D3 est liposoluble (repas gras), tandis qu'un repas riche en graisses altère le pic d'action du rameltéon.",
  "mechanism_en": "Ramelteon undergoes hepatic metabolism via CYP1A2 (49%), CYP2C19 (42%), and CYP3A4 (8.6%), and exclusive CYP3A4-mediated first-pass clearance in the intestine. Vitamin D activates the nuclear receptor VDR, which transcriptionally upregulates intestinal and hepatic CYP3A4; theoretically, high-dose vitamin D3 could modestly lower ramelteon exposure, though this has never been shown clinically. In vitro, cholecalciferol inhibited recombinant CYP1A1, CYP2C8, and CYP2C19 (competitively for CYP1A1 and CYP2C19) without demonstrated inhibition in human liver microsomes. Absorption profiles also differ: fat-soluble vitamin D3 prefers meals, whereas high-fat meals blunt/delay ramelteon onset.",
  "clinical_evidence_fr": "Aucun essai clinique, étude pharmacocinétique ni cas rapporté n'évalue directement la prise conjointe vitamine D3 + rameltéon. Les preuves disponibles sont indirectes. Pour le CYP3A4, un essai chez 16 patients sous atorvastatine a montré qu'une supplémentation de 800 UI/j pendant 6 semaines abaissait les concentrations d'atorvastatine (P < 0,001) tout en réduisant davantage le LDL-cholestérol (P < 0,005). Pour le sommeil, une méta-analyse observationnelle (9 études, n = 9 397) associe un déficit en 25(OH)D < 20 ng/mL aux troubles du sommeil (OR 1,50). Une méta-analyse d'intervention (19 études, 13 ECR ; 3 ECR regroupés) retrouve une amélioration du score PSQI (DM −2,33 ; p < 0,001), mais des résultats hétérogènes sur l'insomnie clinique. Le rameltéon réduit la latence d'endormissement de 10 à 19 minutes.",
  "clinical_evidence_en": "No clinical trial, pharmacokinetic study, or case report has directly assessed combined vitamin D3 and ramelteon use; all data are indirect. Regarding VDR-CYP3A4 induction, a study of 16 atorvastatin-treated patients found that vitamin D 800 IU/day for 6 weeks lowered atorvastatin concentrations (P < 0.001) while reducing LDL-C further (P < 0.005). For sleep, an observational meta-analysis (9 studies, n = 9,397) linked 25(OH)D < 20 ng/mL to sleep disorders (OR 1.50). An intervention meta-analysis (19 studies, 13 RCTs; 3 pooled) reported improved PSQI scores (MD −2.33, p < 0.001), though findings for clinical sleep disorders were inconsistent. Ramelteon shortens sleep latency by 10–19 minutes across trials.",
  "guidance_fr": "Le rameltéon étant un médicament de prescription, toute association avec un complément de vitamine D3 doit être discutée avec un médecin ou un pharmacien, notamment en présence d'autres traitements modulant les CYP1A2, CYP2C ou CYP3A4. Ne modifiez jamais la prise du rameltéon sans avis médical. En pratique générale, un professionnel peut confirmer l'intérêt d'une prise espacée (vitamine D3 avec un repas de la journée, rameltéon au coucher sans repas riche en graisses) et vérifier le statut en 25(OH)D en cas d'insomnie persistante. En cas de supplémentation élevée débutée ou arrêtée, signalez tout changement perçu sur l'endormissement au prescripteur.",
  "guidance_en": "Because ramelteon is a prescription medication, combining it with vitamin D3 should be discussed with a physician or pharmacist, especially when other CYP1A2, CYP2C, or CYP3A4 modulators are used. Never alter prescribed ramelteon therapy without medical advice. A clinician can confirm whether separating intake (daytime mealtime vitamin D3 vs bedtime ramelteon without a high-fat meal) fits the patient's regimen and review 25(OH)D status if sleep complaints persist. If high-dose vitamin D3 is started or stopped, report any perceived change in sleep-onset efficacy to the prescriber.",
  "pmids": [
    "20478852",
    "22903070",
    "18754003",
    "10219964",
    "17157111",
    "35268051",
    "30275418"
  ],
  "refs": [
    {
      "label": "Obach & Ryder (2010) — Ramelteon CYP1A2/2C19/3A4 metabolism (PMID 20478852)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20478852/"
    },
    {
      "label": "Lindh et al. (2012) — Vitamin D & CYP3A4 regulation (PMID 22903070)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22903070/"
    },
    {
      "label": "Schwartz (2009) — Vitamin D & atorvastatin PK interaction (PMID 18754003)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Abboud (2022) — Vitamin D supplementation & sleep meta-analysis (PMID 35268051)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35268051/"
    },
    {
      "label": "Borja & Daniel (2006) — Ramelteon clinical review (PMID 17157111)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17157111/"
    },
    {
      "label": "DailyMed FDA Label — Rozerem (ramelteon), Takeda",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=9de82310-70e8-47b9-b1fc-6c6848b99455"
    }
  ]
}
```