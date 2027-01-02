<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_inosine_pranobex_isoprinosine | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Clinical Pharmacology Summary
The combination **Vitamin D3 (cholecalciferol) + Inosine Pranobex (Isoprinosine)** is classified as **NEUTRAL (severity 1/4)** based on current human clinical evidence and regulatory pharmacology. There is **no direct pharmacokinetic or pharmacodynamic drug-drug interaction**, and **no proven clinical synergy** in human trials.

### Pharmacokinetics & Interaction Screening
- **Vitamin D3**: Fat-soluble secosteroid hydroxylated hepatically via CYP2R1 to 25(OH)D, activated primarily via renal/extrarenal CYP27B1 to 1,25(OH)2D, and inactivated by CYP24A1 with mainly biliary/fecal elimination.
- **Inosine Pranobex**: Synthetic 3:1 molar complex of the *p*-acetamidobenzoate salt of *N,N*-dimethylamino-2-propanol and inosine (PMID 2431857). It does not exhibit clinically relevant CYP, UGT, or P-gp inhibition/induction. Its inosine moiety enters endogenous purine catabolism via xanthine oxidase to **uric acid**, with predominantly renal excretion of metabolites.
- **SmPC / Label Status**: Regulatory summaries do not list vitamin D among inosine pranobex interactions (French ANSM Section 4.5 states *« Sans objet »*; other European SmPCs note caution with xanthine oxidase inhibitors, uricosurics/diuretics, zidovudine, or immunosuppressants rather than cholecalciferol).
- **Absorption / Chelation / Organ Risks**: No GI chelation, bleeding, serotonergic, or hepatic interaction is identified.

### Pharmacodynamics & Overlapping Renal Context
- Both agents influence immunity through separate mechanisms—VDR-mediated modulation vs T-cell proliferation, NK-cell activity, and cytokine shifts (PMID 31168764; note Ewopharma International funding). However, distinct immunomodulatory activity in vitro does **not** equate to synergistic clinical efficacy.
- **Uric Acid & Urolithiasis Check**: Inosine pranobex predictably raises serum and urinary uric acid and is contraindicated in symptomatic hyperuricemia. Reassuringly, systematic meta-analytic evidence shows vitamin D status categories do not significantly increase serum uric acid (pooled mean difference 0.072 mg/dL, 95% CI -0.153 to 0.298; vitamin D deficiency itself tracked higher hyperuricemia odds OR 1.496; PMID 33049785), and an umbrella review of 17 meta-analyses found vitamin D did not increase nephrolithiasis risk, whereas gout was a suggestive causal risk factor (PMID 38814276). The only indirect concern is **excessive** vitamin D3 exceeding the adult tolerable upper intake level (100 mcg / 4,000 IU/day per EFSA and NIH ODS), which can cause hypercalciuria/hypercalcemia and compound urinary stone vulnerability.

### Human Clinical Evidence
- **Direct cohort evidence (no synergy trial)**: No RCT has tested the combination. In a retrospective propensity-score-matched cohort of 790 hospitalized unvaccinated COVID-19 patients (282 deaths; PMID 38050692), neither vitamin D nor isoprinosine significantly reduced hospital mortality (0/50 matching runs), unlike prophylactic vs full-dose anticoagulation (16/50 runs).
- **Consensus positioning**: A 20-member Czech primary-care RAND/UCLA consensus panel agreed on vitamin D consideration while disagreeing on recommending isoprinosine for outpatient COVID-19 (PMID 34416813).
- **Standalone efficacy limitations**:
  - Updated vitamin D ARI meta-analysis (40 RCTs, n=61,589; PMID 39993397): overall OR 0.94 (95% CI 0.88–1.00; p=0.057; I²=26.4%), non-significant; serious adverse events unchanged (OR 0.96, 95% CI 0.90–1.04).
  - Phase 4 RCT of inosine pranobex in ARVI (n=463; PMID 27821093): primary endpoint non-significant overall (HR 1.175; 95% CI 0.806–1.714; p=0.324), with statistical significance only in a subgroup of healthy non-obese adults <50 years (BMI <30 kg/m²).

### Clinical Safety Framing (Physician/Pharmacist Discussion Only)
Inosine pranobex is a **prescription-only medication** whose market authorization varies by country (withdrawn from community retail in France). Patients should **never** combine, initiate, or adjust prescription immunomodulators based on supplement protocols without consulting their physician or pharmacist. Standard-dose vitamin D3 co-use requires no expected spacing, but prescribers should evaluate baseline gout, hyperuricemia, kidney stone history, and renal function, monitor serum/urinary uric acid and renal parameters during prolonged inosine pranobex use, maintain hydration, and keep total vitamin D3 intake within guideline upper limits (≤100 mcg / 4,000 IU/day unless medically supervised).

```json
{
  "id": "vitamin_d3_plus_inosine_pranobex_isoprinosine",
  "pair_a": "Vitamin D3",
  "pair_b": "Inosine Pranobex (Isoprinosine)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Inosine pranobex (Isoprinosine)",
  "name_en": "Vitamin D3 + Inosine Pranobex (Isoprinosine)",
  "subtitle_fr": "Aucune interaction directe documentée ni synergie clinique prouvée ; vigilance urique et rénale liée à l'Isoprinosine seule.",
  "subtitle_en": "No documented direct interaction or proven clinical synergy; uric acid and renal monitoring relate to inosine pranobex itself.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique directe n'est documentée entre la vitamine D3 (cholécalciférol) et l'inosine pranobex (médicament sur ordonnance), et les RCP réglementaires ne listent pas la vitamine D parmi ses interactions. Inversement, aucune synergie clinique humaine n'est démontrée : les deux substances ne réduisent pas significativement la mortalité hospitalière liée à la COVID-19 dans l'unique cohorte rétrospective directe disponible (PMID 38050692). Aux apports standards de vitamine D3, aucun ajustement ni espacement n'est attendu, sous réserve d'un suivi médical adapté à l'inosine pranobex (acide urique, fonction rénale) et d'éviter tout surdosage en vitamine D3.",
  "verdict_en": "Rated NEUTRAL (severity 1/4): no direct pharmacokinetic or pharmacodynamic interaction is documented between OTC vitamin D3 (cholecalciferol) and prescription inosine pranobex (Isoprinosine), and regulatory SmPCs do not list vitamin D among its interactions. Conversely, no human clinical synergy is established: neither agent significantly lowered COVID-19 hospital mortality in the only direct retrospective cohort evaluating both (PMID 38050692). At standard vitamin D3 intakes, no dose adjustment or timing separation is expected, provided physician-directed monitoring accounts for inosine pranobex's own uric acid and renal profile and excessive vitamin D3 intake is avoided.",
  "mechanism_fr": "Les voies métaboliques sont distinctes. Le cholécalciférol subit une hydroxylation hépatique (CYP2R1 → 25(OH)D), puis rénale/extrarénale (CYP27B1 → 1,25(OH)2D), avant catabolisme par CYP24A1 et élimination bilio-fécale. L'inosine pranobex (complexe molaire 3:1 entre le sel p-acétamidobenzoate du N,N-diméthylamino-2-propanol et l'inosine ; PMID 2431857) n'est pas un substrat ni un modulateur clinique notable des cytochromes CYP, des UGT ou de la P-gp. Son fragment inosine suit le catabolisme endogène des purines via la xanthine oxydase vers l'acide urique, avec élimination majoritairement rénale. Bien que les deux agents modulent l'immunité (récepteur VDR vs prolifération T/NK), aucune interférence d'absorption ni potentialisation toxique directe n'existe aux doses usuelles ; seule une hypercalciurie induite par un excès de vitamine D3 pourrait majorer un risque lithiasique en cas d'hyperuricosurie.",
  "mechanism_en": "Their metabolic pathways are largely independent. Cholecalciferol undergoes hepatic hydroxylation (CYP2R1 → 25(OH)D) and renal/extrarenal activation (CYP27B1 → 1,25(OH)2D), followed by CYP24A1 catabolism and biliary/fecal elimination. Inosine pranobex (a 3:1 molar complex of the p-acetamidobenzoate salt of N,N-dimethylamino-2-propanol and inosine; PMID 2431857) is not a clinically relevant substrate, inhibitor, or inducer of CYP enzymes, UGTs, or P-gp. Its inosine moiety enters endogenous purine catabolism via xanthine oxidase to form uric acid, with predominantly renal excretion. Although both modulate immunity via distinct pathways (VDR signaling vs T-cell/NK-cell activity), no GI chelation or direct toxicity overlap occurs at standard doses; only excessive vitamin D3 causing hypercalciuria could indirectly add stone risk alongside hyperuricosuria.",
  "clinical_evidence_fr": "Aucun essai randomisé dédié n'a testé l'association vitamine D3 + inosine pranobex. Dans une cohorte rétrospective hospitalière COVID-19 (n=790 analysés, score de propension ; PMID 38050692), ni la vitamine D ni l'isoprinosine n'ont réduit significativement la mortalité (0/50 réplications). Un consensus tchèque de soins primaires (PMID 34416813) a retenu la vitamine D mais rejeté la recommandation d'isoprinosine. Séparément, la méta-analyse actualisée sur la vitamine D en prévention des infections respiratoires aiguës (40 ECR, n=61 589 ; PMID 39993397) reste non significative (OR 0,94 ; IC95 % 0,88–1,00 ; p=0,057), et l'ECR de phase 4 d'inosine pranobex (n=463 ; PMID 27821093) échoue sur le critère principal (HR 1,175 ; p=0,324). Enfin, la vitamine D n'augmente pas l'uricémie ni les calculs rénaux (PMID 33049785, 38814276).",
  "clinical_evidence_en": "No dedicated randomized trial has tested combined vitamin D3 plus inosine pranobex. In a propensity-score-matched COVID-19 hospital cohort (n=790 analyzed; PMID 38050692), neither vitamin D nor isoprinosine significantly reduced mortality (0/50 matching runs). A Czech primary-care RAND/UCLA consensus (PMID 34416813) agreed on vitamin D consideration but disagreed on recommending isoprinosine. Individually, the updated meta-analysis of vitamin D for acute respiratory infections (40 RCTs, n=61,589; PMID 39993397) found non-significant protection (OR 0.94; 95% CI 0.88–1.00; p=0.057), and the Phase 4 ARVI trial of inosine pranobex (n=463; PMID 27821093) missed its primary endpoint overall (HR 1.175; p=0.324). Vitamin D neither raises uric acid nor promotes nephrolithiasis (PMID 33049785, 38814276).",
  "guidance_fr": "Discussion avec le médecin ou le pharmacien indispensable : l'inosine pranobex est un médicament de prescription (non commercialisé en ville en France, indications variables selon les pays). Ne jamais associer ou modifier ce traitement en automédication. En cas de prescription, signaler toute supplémentation en vitamine D3 et vérifier les contre-indications/précautions propres à l'inosine pranobex : hyperuricémie symptomatique, goutte, antécédents de lithiase urinaire ou insuffisance rénale (suivi de l'uricémie, de l'uricurie et de la fonction rénale si traitement prolongé). Respecter la limite supérieure tolérable adulte pour la vitamine D3 (100 µg / 4 000 UI/j, hors suivi médical) afin d'éviter hypercalcémie ou hypercalciurie, et veiller à une hydratation suffisante.",
  "guidance_en": "Physician or pharmacist discussion only: inosine pranobex is a prescription-only drug with country-specific regulatory status and should never be initiated or adjusted for self-medication. If prescribed, disclose all vitamin D3 supplements and review inosine pranobex's own contraindications and precautions: symptomatic hyperuricemia, gout, history of kidney stones, or renal impairment (monitoring serum/urinary uric acid and renal function during prolonged use). Avoid exceeding the adult vitamin D3 tolerable upper intake level (100 mcg / 4,000 IU/day without medical supervision) to prevent hypercalcemia or hypercalciuria, and maintain adequate hydration. Do not expect proven antiviral synergy from stacking the two agents.",
  "pmids": [
    "38050692",
    "34416813",
    "31168764",
    "27821093",
    "2431857",
    "39993397",
    "38814276",
    "33049785"
  ],
  "refs": [
    {
      "label": "Plasek et al. 2024 - COVID-19 hospital mortality cohort (vitamin D, isoprinosine)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38050692/"
    },
    {
      "label": "Seifert et al. 2021 - Primary care COVID-19 RAND/UCLA consensus",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34416813/"
    },
    {
      "label": "Beran et al. 2016 - Phase 4 RCT inosine pranobex in ARVI",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27821093/"
    },
    {
      "label": "Sliva et al. 2019 - Inosine pranobex immunomodulation review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31168764/"
    },
    {
      "label": "Jolliffe et al. 2025 - Vitamin D and ARI meta-analysis (Lancet Diabetes Endocrinol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39993397/"
    },
    {
      "label": "Ma et al. 2024 - Nephrolithiasis risk factors umbrella review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38814276/"
    }
  ]
}
```