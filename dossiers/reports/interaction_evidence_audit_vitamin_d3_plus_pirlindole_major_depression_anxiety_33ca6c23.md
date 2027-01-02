<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_pirlindole_major_depression_anxiety | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Pirlindole (Major Depression & Anxiety)

**Classification:** NEUTRAL (Severity 1/4) | **Evidence Gap:** No direct pair trials or case reports

### 1. Direct Evidence & Agent Profiles
- **Direct pair data:** Live NCBI PubMed searches returned **0** clinical trials, pharmacokinetic (PK) studies, or adverse-event reports evaluating cholecalciferol (vitamin D3) combined with pirlindole.
- **Pirlindole (Rx):** A tetracyclic, selective, reversible inhibitor of monoamine oxidase A (RIMA) approved in certain European and non-European countries for depression (PMID:21877764). In a meta-analysis of 9 active-comparator RCTs in major depression, pirlindole showed efficacy comparable to active antidepressants and a modest advantage on Hamilton Anxiety Rating Scale (HARS) change (0.26; p = 0.03), although original trial quality was limited (PMID:21053988).
- **Vitamin D3 (OTC):** A fat-soluble prohormone evaluated extensively as a mood nutraceutical and for deficiency correction.

### 2. Pharmacokinetic (PK) Assessment
- **Pirlindole disposition:** Preclinical reviews note extensive first-pass metabolism (20-30% absolute bioavailability in animal models) and secondary noradrenaline/serotonin reuptake inhibition (PMID:9368911). Clinically, its reversible MAO-A inhibition and relatively short elimination half-life make tyramine ("cheese") reactions unlikely (PMID:21877764). Specific human CYP isoform contributions to pirlindole clearance are not established in indexed clinical DDI studies.
- **Vitamin D3 disposition & DDI profile:** Vitamin D undergoes hepatic 25-hydroxylation and renal 1alpha-hydroxylation and interacts transcriptionally with CYP3A4 via the vitamin D receptor. A systematic review of 109 human drug-vitamin D reports (PMID:23307906) found the clearest signals for **atorvastatin** (lower atorvastatin exposure with concurrent vitamin D) and **thiazide diuretics plus calcium/vitamin D** (hypercalcemia risk in older adults, renal impairment, or hyperparathyroidism), while highlighting insufficient high-quality evidence for CYP3A4-mediated drug interactions broadly.
- **PK conclusion:** No chelation, transporter/renal toxicity, or clinically established CYP-mediated interaction with pirlindole is documented; the lack of human CYP phenotyping for pirlindole remains a theoretical evidence gap.

### 3. Pharmacodynamic (PD) & Clinical Efficacy Assessment
- **Depressive symptoms:** WFSBP/CANMAT 2022 clinician guidelines assign vitamin D a **weak recommendation (+)** in unipolar depression based on Grade A evidence (PMID:35311615). A 2024 dose-response meta-analysis (31 RCTs, n = 24,189; PMID:39552387) reported reduced depressive symptoms (SMD -0.32 per 1,000 IU/day overall, moderate GRADE; SMD -0.57 in depressive-symptom subgroups), strongest at <= 24 weeks.
- **Antidepressant augmentation reality check:** Rigorous adjunctive RCTs did **not** confirm superiority on primary endpoints. In the 6-month DepFuD trial (n = 281 randomized, 234 analyzed; PMID:41933624), 4,000 IU/day vs 400 IU/day cholecalciferol added to ongoing depression treatment yielded a non-significant MADRS difference (Cohen's d = -0.09, 95% CI -0.32 to 0.14). In a 12-week RCT adding high-dose vitamin D (60,000 IU every 5 days) to escitalopram in severely deficient MDD patients (PMID:35843459), primary HDRS outcomes were indistinguishable (p = 0.92), although placebo patients required 4 mg/day higher escitalopram doses at endpoint.
- **Anxiety symptoms:** Ghaemi et al. (2024; PMID:39552387) found **no significant effect** of vitamin D3 supplementation on anxiety symptoms.
- **Safety / serotonergic risk:** No clinical evidence links vitamin D3 to serotonin syndrome, hypertensive crisis, bleeding, or cardiac conduction toxicity when co-administered with pirlindole or RIMAs.

### 4. Clinical Discussion Points (Physician / Pharmacist Only)
- Because pirlindole is a prescription-only antidepressant with country-specific regulatory status, all medication and supplement decisions must be made with the prescribing physician or pharmacist.
- Current evidence does not support starting, adjusting, or discontinuing pirlindole or taking high-dose vitamin D3 specifically for synergistic mood or anxiety efficacy.
- When vitamin D deficiency is suspected, clinicians may evaluate serum 25(OH)D status, hypercalcemia risk factors (calcium co-supplementation, thiazides, renal dysfunction, hyperparathyroidism), and concurrent CYP3A4 substrates (e.g., atorvastatin), while reviewing any other serotonergic agents.

```json
{
  "id": "vitamin_d3_plus_pirlindole_major_depression_anxiety",
  "pair_a": "Vitamin D3",
  "pair_b": "Pirlindole (Major Depression & Anxiety)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Pirlindole (Dépression majeure et anxiété)",
  "name_en": "Vitamin D3 + Pirlindole (Major Depression & Anxiety)",
  "subtitle_fr": "Aucune interaction pharmacologique documentée ; signal adjuvant faible et hétérogène dans la dépression",
  "subtitle_en": "No documented pharmacological interaction; weak, heterogeneous adjunctive signal in depression",
  "verdict_fr": "Interaction NEUTRE (sévérité 1/4, absence d'essai direct). Aucune interaction pharmacocinétique ou pharmacodynamique cliniquement démontrée n'a été rapportée entre le cholécalciférol (vitamine D3) et le pirlindole, un inhibiteur sélectif et réversible de la MAO-A (IMAO-A). Bien que la vitamine D soit faiblement recommandée comme adjuvant dans la dépression unipolaire par les recommandations WFSBP/CANMAT 2022, les essais randomisés récents d'adjonction aux antidépresseurs sont négatifs sur le critère principal. L'association ne démontre donc pas de synergie prouvée et relève uniquement d'un avis médical.",
  "verdict_en": "NEUTRAL interaction (severity 1/4; no direct pair trials). No clinically demonstrated pharmacokinetic or pharmacodynamic interaction has been reported between cholecalciferol (vitamin D3) and pirlindole, a selective reversible MAO-A inhibitor (RIMA). Although WFSBP/CANMAT 2022 guidelines assign vitamin D a weak recommendation (+) in unipolar depression, recent antidepressant augmentation RCTs were null on primary endpoints. The pairing shows no proven synergy and warrants physician or pharmacist review rather than self-directed combination.",
  "mechanism_fr": "Le pirlindole inhibe de façon sélective et réversible la MAO-A (avec une faible inhibition secondaire de la recapture de la noradrénaline et de la sérotonine décrite en préclinique) et présente un effet de premier passage important ainsi qu'une demi-vie courte rendant un effet « fromage » (tyramine) improbable. La vitamine D3 est activée par hydroxylation hépatique (notamment CYP2R1/CYP3A4) puis rénale (CYP27B1) et peut moduler l'expression du CYP3A4 via le récepteur VDR. Les isoformes CYP humaines impliquées dans la clairance du pirlindole ne sont pas caractérisées dans la littérature clinique indexée, et aucune chélation, compétition rénale ni crise sérotoninergique ou hypertensive liée à la vitamine D3 n'est documentée.",
  "mechanism_en": "Pirlindole selectively and reversibly inhibits MAO-A (with secondary noradrenaline and serotonin reuptake inhibition noted preclinically), undergoes extensive first-pass metabolism, and has a short elimination half-life making tyramine ('cheese') reactions unlikely. Vitamin D3 undergoes hepatic (e.g., CYP2R1/CYP3A4) and renal (CYP27B1) activation and can modulate CYP3A4 expression via the vitamin D receptor. Human CYP isoforms mediating pirlindole clearance are not established in indexed clinical DDI studies, and no chelation, renal competition, hypertensive crisis, or serotonin syndrome attributable to vitamin D3 has been documented.",
  "clinical_evidence_fr": "Aucun essai clinique ni cas d'interaction n'évalue directement vitamine D3 + pirlindole. Pour le pirlindole seul, une méta-analyse de 9 ECR contre comparateurs actifs retrouve une efficacité antidépressive comparable et une baisse modeste du score d'anxiété HARS (0,26 ; p = 0,03), avec une qualité méthodologique limitée. Pour la vitamine D3, Ghaemi et al. (2024 ; 31 ECR, n = 24 189) montrent une réduction des symptômes dépressifs (DMS = -0,32 par 1 000 UI/j ; GRADE modéré), sans effet significatif sur l'anxiété. Les essais adjuvants DepFuD (2026 ; 4 000 vs 400 UI/j, d = -0,09, NS) et Kumar et al. (2022, escitalopram ; p = 0,92) sont négatifs. Les revues systématiques signalent surtout des interactions avec l'atorvastatine et les thiazidiques/calcium.",
  "clinical_evidence_en": "No clinical trial or case report evaluates vitamin D3 plus pirlindole directly. For pirlindole monotherapy, a meta-analysis of 9 active-comparator RCTs found comparable antidepressant efficacy and a modest HARS anxiety reduction (0.26; p = 0.03), though trial quality was limited. For vitamin D3, Ghaemi et al. (2024; 31 RCTs, n = 24,189) reported reduced depressive symptoms (SMD -0.32 per 1,000 IU/day; moderate GRADE), with no significant effect on anxiety. However, adjunctive RCTs DepFuD (2026; 4,000 vs 400 IU/day, Cohen's d = -0.09, NS) and Kumar et al. (2022, with escitalopram; p = 0.92) were null on primary endpoints. Systematic review data note vitamin D interactions mainly with atorvastatin and thiazide-calcium regimens.",
  "guidance_fr": "Discussion avec le médecin ou le pharmacien indispensable (le pirlindole est un médicament sur ordonnance à disponibilité réglementaire variable selon les pays). Ne pas initier, augmenter ni interrompre le pirlindole ou une vitamine D3 à forte dose dans l'objectif d'une synergie antidépressive ou anxiolytique non démontrée. En cas de suspicion de déficit, seul un professionnel de santé peut évaluer la pertinence d'un dosage de la 25(OH)D et du suivi du risque d'hypercalcémie (en particulier avec les diurétiques thiazidiques, le calcium, une insuffisance rénale ou une hyperparathyroïdie) ou des substrats du CYP3A4 (ex. atorvastatine). Signaler tout autre traitement ou complément sérotoninergique.",
  "guidance_en": "Discuss exclusively with a physician or pharmacist (pirlindole is a prescription-only medication with region-dependent approval). Do not start, escalate, or stop pirlindole or high-dose vitamin D3 on the expectation of unproven antidepressant or anxiolytic synergy. A clinician can determine whether serum 25(OH)D testing is appropriate and review co-medications for documented vitamin D considerations, including hypercalcemia risk (thiazide diuretics, calcium supplements, renal impairment, hyperparathyroidism) and CYP3A4 substrates such as atorvastatin. Disclose all concurrent prescription drugs and serotonergic supplements during clinical follow-up.",
  "pmids": [
    "35311615",
    "21053988",
    "21877764",
    "9368911",
    "39552387",
    "41933624",
    "35843459",
    "23307906"
  ],
  "refs": [
    {
      "label": "WFSBP/CANMAT Guidelines: Nutraceuticals in Psychiatric Disorders (Sarris et al., 2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35311615/"
    },
    {
      "label": "Vitamin D3 Dose-Response Meta-Analysis in Depression & Anxiety (Ghaemi et al., 2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39552387/"
    },
    {
      "label": "DepFuD 6-Month Adjunctive Vitamin D3 RCT in MDD (Mikola et al., 2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41933624/"
    },
    {
      "label": "Vitamin D Augmentation with Escitalopram RCT in MDD (Kumar et al., 2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35843459/"
    },
    {
      "label": "Drug-Vitamin D Interactions Systematic Review (Robien et al., 2013)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Pirlindole Meta-Analysis in Major Depression (Macedo et al., 2011)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21053988/"
    }
  ]
}
```