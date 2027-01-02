<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_nilvadipine_alzheimer_cerebral_blood_flow | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Executive Summary
No human randomized trial, cohort, or pharmacokinetic study directly evaluates **vitamin D3 (cholecalciferol)** combined with **nilvadipine** (a prescription dihydropyridine calcium channel blocker). The sole indexed direct publication is a 1988 rat model (PMID 3263872). Current evidence classifies this OTC×Rx pairing as **CAUTION (severity 2/4)** based on indirect pharmacokinetic, electrolyte, and clinical-context signals rather than proven synergy or contraindication. Any use or adjustment requires **physician or pharmacist discussion only**.

### 1. Pharmacokinetic Assessment (CYP3A4 Pathway)
- **Nilvadipine sensitivity:** Nilvadipine undergoes extensive CYP3A4-mediated clearance. Clinically, CYP3A induction by carbamazepine rendered plasma nilvadipine undetectable and precipitated loss of blood pressure control (Yasui-Furukori & Tateishi, 2002; PMID 11808819).
- **Vitamin D3 class signal:** Vitamin D signaling via VDR modulates CYP3A4 expression. In a 6-week human study (n=16; Schwartz, 2009; PMID 18754003), cholecalciferol 800 IU/day significantly lowered plasma concentrations of atorvastatin and its active metabolites (P < 0.001). A systematic review of 109 reports (Robien et al., 2013; PMID 23307906) highlighted the need to clarify drug–vitamin D interactions, particularly for CYP3A4 substrates.
- **Implication:** Because no direct human PK study exists for nilvadipine, reduced exposure via CYP3A4 induction remains **theoretical/extrapolated**, yet plausible enough to warrant blood pressure monitoring.

### 2. Pharmacodynamic & Safety Considerations
- **Calcium homeostasis:** Physiological vitamin D3 repletion rarely causes hypercalcemia alone, but high doses—or co-use with calcium supplements, thiazide diuretics, renal impairment, or hyperparathyroidism—can elevate serum calcium (Robien et al., 2013; PMID 23307906). Hypercalcemia raises vascular tone and may complicate calcium channel blocker (CCB) hemodynamic control.
- **Preclinical combined model:** In rats given high-dose 1-alpha(OH)D3 (10 µg/kg for 2 weeks), oral nilvadipine (ED50 2.2 mg/kg) protected aortic endothelium from calcium deposition without lowering hypercalcemia (Mutoh et al., 1988; PMID 3263872). This does not establish human neurovascular synergy.
- **Geriatric safety context:** Older Alzheimer's patients on antihypertensives remain vulnerable to orthostatic hypotension and serious adverse events during routine care.

### 3. Alzheimer's Disease & Cerebral Blood Flow Context
- **Nilvadipine alone:** In the 18-month Phase III **NILVAD** RCT (n=511 randomized, 498 mITT, 8 mg/day sustained-release; Lawlor et al., 2018; PMID 30248105), nilvadipine showed **no benefit** on ADAS-Cog 12 (p = 0.465) or CDR-sb, with similar mortality (3 vs 4) but more serious adverse events (146 vs 101). In the nested ASL-MRI substudy (n=44 analyzed, 6 months; de Jong et al., 2019; PMID 31203725), systolic BP fell (−11.5 mmHg, P < 0.01) and left hippocampal CBF rose (+24.4 mL/100 g/min, P = 0.02; right +20.1, P = 0.06), while whole-brain gray-matter CBF stayed stable (P = 0.36).
- **Vitamin D3 alone:** Findings in dementia/AD are mixed. In the 5-year **Finnish Vitamin D Trial** (n=2,492, 1,600 or 3,200 IU/day, mean follow-up 4.2 years; Lönnroos et al., 2025; PMID 40243375), dementia incidence did not fall significantly (HR 0.77 and 0.72, 95% CIs crossing 1) in a largely sufficient population (baseline 25(OH)D 74.8 nmol/L). Conversely, Lai et al. (2022; PMID 35822270) reported worsened amyloid pathology in APP/PS1 mice and higher observational dementia risk (1.8×, n=14,648) and mortality (2.17×, n=980) with >146 days/year vitamin D3 use; observational confounding cannot be excluded.

### 4. Monitoring Guidance (Clinician Discussion Only)
Because nilvadipine is a prescription drug not approved for Alzheimer's disease, discuss any co-administration with the prescribing physician or pharmacist:
- Confirm clear indications for both nilvadipine (hypertension) and vitamin D3 (documented deficiency vs empirical use).
- Monitor seated and orthostatic blood pressure when starting, changing, or stopping vitamin D3.
- Check serum 25(OH)D, calcium, and renal function periodically in older adults, especially with renal impairment, calcium supplements, or thiazides.
- Avoid assuming unproven Alzheimer's neuroprotection or cerebral blood flow synergy from this combination.

```json
{
  "id": "vitamin_d3_plus_nilvadipine_alzheimer_cerebral_blood_flow",
  "pair_a": "Vitamin D3",
  "pair_b": "Nilvadipine (Alzheimer Cerebral Blood Flow)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Nilvadipine (Alzheimer / débit sanguin cérébral)",
  "name_en": "Vitamin D3 + Nilvadipine (Alzheimer's Cerebral Blood Flow)",
  "subtitle_fr": "Aucune étude humaine directe ; vigilance CYP3A4, calcémie et contexte clinique Alzheimer (discussion médicale)",
  "subtitle_en": "No direct human trial; caution around CYP3A4 exposure, calcium balance, and Alzheimer's context (clinician review)",
  "verdict_fr": "Prudence modérée (niveau 2/4) : aucune étude clinique humaine n'évalue directement l'association vitamine D3 + nilvadipine, et aucune synergie démontrée sur le débit sanguin cérébral (DSC) ou la cognition n'existe. La vigilance repose sur trois signaux indirects : la nilvadipine est un substrat sensible du CYP3A4 et la vitamine D3 peut abaisser l'exposition d'autres substrats CYP3A4 ; un excès de vitamine D3 peut induire une hypercalcémie susceptible de perturber l'effet vasodilatateur des inhibiteurs calciques ; et l'utilité thérapeutique de cette paire dans la maladie d'Alzheimer reste non prouvée. Tout ajustement relève strictement du médecin ou du pharmacien.",
  "verdict_en": "Moderate caution (severity 2/4): no human clinical trial directly tests vitamin D3 combined with nilvadipine, and no synergy on cerebral blood flow (CBF) or cognition is established. Caution rests on three indirect signals: nilvadipine is a sensitive CYP3A4 substrate and vitamin D3 lowered systemic levels of another CYP3A4 substrate in humans; excess vitamin D3 can promote hypercalcemia that complicates calcium channel blocker vascular effects; and neither agent has proven disease-modifying benefit in established Alzheimer's disease. Any use or adjustment requires physician or pharmacist discussion only.",
  "mechanism_fr": "Pharmacocinétique : la nilvadipine, inhibiteur calcique dihydropyridine, subit une forte clairance dépendante du CYP3A4 (un inducteur CYP3A comme la carbamazépine a rendu ses taux plasmatiques indétectables en clinique). La vitamine D3 (cholécalciférol) active le récepteur VDR, impliqué dans la régulation du CYP3A4 intestinal et hépatique ; chez l'humain, 800 UI/j pendant 6 semaines ont réduit significativement les concentrations d'atorvastatine, suggérant une interaction CYP3A4 à clarifier pour cette classe. Pharmacodynamie : la vitamine D3 augmente l'absorption calcique ; une hypercalcémie (doses excessives, diurétique thiazidique, insuffisance rénale) augmente le tonus vasculaire et peut compliquer le contrôle tensionnel sous inhibiteur calcique.",
  "mechanism_en": "Pharmacokinetics: nilvadipine, a dihydropyridine calcium channel blocker (CCB), depends heavily on CYP3A4 clearance (CYP3A induction by carbamazepine rendered plasma nilvadipine undetectable clinically). Vitamin D3 (cholecalciferol) engages vitamin D receptor (VDR) signaling implicated in intestinal and hepatic CYP3A4 regulation; in humans, 800 IU/day for 6 weeks significantly lowered atorvastatin concentrations, raising a class-level concern for CYP3A4 substrates. Pharmacodynamics: vitamin D3 enhances intestinal calcium absorption; hypercalcemia (from high doses, thiazide co-use, or renal impairment) raises vascular tone and may complicate antihypertensive response to CCBs.",
  "clinical_evidence_fr": "Aucune donnée clinique directe chez l'humain ne porte sur vitamine D3 + nilvadipine (le seul article indexé combinant les deux, de 1988 chez le rat, montre que la nilvadipine réduit la calcification aortique induite par la 1α(OH)D3 sans corriger l'hypercalcémie). Séparément, dans l'essai NILVAD de phase III (n=511, 8 mg/j, 78 semaines), la nilvadipine n'a pas ralenti le déclin cognitif (ADAS-Cog 12, p=0,465 ; effets indésirables graves : 146 vs 101), bien qu'une sous-étude IRM (n=44 analysés, 6 mois) ait montré une hausse du DSC hippocampique gauche (+24,4 mL/100 g/min, p=0,02) avec baisse tensionnelle (-11,5 mmHg). Pour la vitamine D3, un essai sur 5 ans (n=2 492) n'a pas réduit l'incidence de démence, tandis qu'une cohorte observationnelle (2022) signale un risque accru en usage prolongé (>146 j/an), non confirmé par essai randomisé.",
  "clinical_evidence_en": "No direct human clinical study evaluates vitamin D3 with nilvadipine; the sole indexed combined paper (1988 rat model) found nilvadipine reduced 1-alpha(OH)D3-induced aortic calcification without lowering hypercalcemia. Separately, in the Phase III NILVAD trial (n=511, 8 mg/day, 78 weeks), nilvadipine failed to slow cognitive decline (ADAS-Cog 12, p=0.465; serious adverse events 146 vs 101), although an ASL-MRI substudy (n=44 analyzed, 6 months) showed higher left hippocampal CBF (+24.4 mL/100 g/min, P=0.02) alongside lower systolic BP (-11.5 mmHg). For vitamin D3, a 5-year RCT (n=2,492) found no reduction in incident dementia, whereas a 2022 observational cohort raised caution about prolonged use (>146 days/year), without causal confirmation.",
  "guidance_fr": "Ne pas initier, modifier ni arrêter la nilvadipine ou une supplémentation en vitamine D3 sans avis du médecin prescripteur ou du pharmacien (aucune posologie personnelle ne peut être recommandée ici). En cas de co-prescription, discuter d'un suivi de la pression artérielle (risque de perte d'efficacité tensionnelle via induction CYP3A4 potentielle ou d'hypotension orthostatique liée au traitement de fond), ainsi que d'un bilan périodique de la 25(OH)D, de la calcémie et de la fonction rénale, surtout chez le sujet âgé, polymédiqué ou sous thiazidique ou calcium. Ne pas utiliser cette association hors cadre médical dans l'espoir d'un effet neuroprotecteur prouvé dans la maladie d'Alzheimer.",
  "guidance_en": "Do not start, adjust, or stop nilvadipine or vitamin D3 supplementation without consulting the prescribing physician or pharmacist (no personal dosing advice is given here). If co-administered under medical care, discuss monitoring blood pressure (both for potential reduced antihypertensive control if CYP3A4 induction occurs and for baseline orthostatic hypotension risk) as well as periodic serum 25(OH)D, calcium, and renal function checks—especially in older adults with polypharmacy, renal impairment, or concurrent calcium/thiazide use. Avoid assuming unproven Alzheimer's neuroprotection or cerebral blood flow synergy from combining these agents.",
  "pmids": [
    "31203725",
    "30248105",
    "18754003",
    "23307906",
    "11808819",
    "3263872",
    "35822270",
    "40243375"
  ],
  "refs": [
    {
      "label": "de Jong et al. (2019), Hypertension — NILVAD Cerebral Blood Flow Substudy",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31203725/"
    },
    {
      "label": "Lawlor et al. (2018), PLoS Med — NILVAD Phase III Trial in Alzheimer's Disease",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30248105/"
    },
    {
      "label": "Schwartz (2009), Clin Pharmacol Ther — Vitamin D3 and Atorvastatin PK",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Robien et al. (2013), Nutr Clin Pract — Drug-Vitamin D Interactions Review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Yasui-Furukori & Tateishi (2002), J Clin Pharmacol — Carbamazepine & Nilvadipine",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11808819/"
    },
    {
      "label": "Lönnroos et al. (2025), J Gerontol A — Finnish Vitamin D Trial on Dementia",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40243375/"
    }
  ]
}
```