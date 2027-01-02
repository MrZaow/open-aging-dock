<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_efonidipine | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Efonidipine

### Verdict & Classification
- **Classification**: `CAUTION` (Severity **2 / 4** — mild-to-moderate, theoretical/class-level caution)
- **Evidence Scope**: **0 direct PubMed records** specifically evaluating co-administration of cholecalciferol (vitamin D3) and efonidipine in humans. Assessment relies on verified human CYP3A4 probe/substrate trials, dihydropyridine (DHP) calcium channel blocker (CCB) class pharmacology, preclinical efonidipine inhibition studies, and randomized/meta-analytic blood pressure evidence.

### 1. Pharmacokinetic Evaluation (Bidirectional CYP3A4 / P-gp Axis)
- **Vitamin D3 → CYP3A4 Induction (Human Probe Evidence)**: Active 1,25-dihydroxyvitamin D activates the vitamin D receptor (VDR), which shares promoter response elements with PXR on *CYP3A4*. Two human studies support clinically detectable shifts in CYP3A4 substrate disposition following vitamin D supplementation:
  - **Tuey SM et al. (2022, *J Clin Pharmacol*, PMID 35678297)**: In a 2-phase study of adults with baseline 25(OH)D <30 ng/mL, cholecalciferol repletion (up to 16 weeks) increased oral midazolam clearance in all healthy controls (*n*=5; median +10.5 L/h, IQR 0.62–16.7 L/h), whereas no pharmacokinetic shift occurred in CKD patients (*n*=14).
  - **Schwartz JB (2009, *Clin Pharmacol Ther*, PMID 18754003)**: Vitamin D (800 IU/day for 6 weeks; *n*=16) lowered atorvastatin and active metabolite concentrations (*P*<0.001) while unexpectedly reducing LDL-C and total cholesterol further.
  - Because DHP CCBs undergo extensive CYP3A4-mediated metabolism, vitamin D3 repletion could theoretically lower systemic exposure of sensitive CYP3A4-substrate DHPs, though no human pharmacokinetic study has quantified this effect for efonidipine specifically.
- **Efonidipine → CYP3A4 / P-gp Inhibition (Preclinical Only)**:
  - **Li C et al. (2012, *J Pharmacokinet Pharmacodyn*, PMID 22210483)**: In rat and in vitro assays, efonidipine inhibited CYP3A4 (IC50 = 0.08 µM) and P-gp in a concentration-dependent manner, raising oral repaglinide AUC by 51.3% and Cmax by 28.6%.
  - **Katoh M et al. (2000, *Pharm Res*, PMID 11145223)**: In P-gp-overexpressing LLC-GA5-COL150 cells, (-)-efonidipine and (+)-efonidipine inhibited `[3H]`daunorubicin transport with IC50 values of 17.3 µM and 20.6 µM, respectively.
  - **Roizen JD et al. (2018, *J Clin Invest*, PMID 29461981)**: Human genetics confirm CYP3A4 mediates oxidative inactivation of vitamin D metabolites (gain-of-function *CYP3A4* c.902T>C causes vitamin D-dependent rickets type 3, oxidizing 1,25(OH)2D 10-fold faster than wild-type). Thus, CYP3A4 inhibition by efonidipine could theoretically slow vitamin D catabolism, though clinical relevance at therapeutic efonidipine exposures has **not** been established in humans.

### 2. Pharmacodynamic Evaluation (Blood Pressure & Calcium Homeostasis)
- **Efonidipine Profile**: Dual **L- and T-type** Ca²⁺ channel blocker (*Cardiovasc Drug Rev* 2002, PMID 12070536) producing vasodilation with minimal reflex tachycardia, dilation of both afferent and efferent glomerular arterioles, and reduced proteinuria.
- **Blood Pressure Evidence Is Inconsistent**:
  - **Chen WR et al. (2014, *Atherosclerosis*, PMID 24942709)**: Single-center double-blind RCT (*n*=126 Chinese patients on nifedipine 30 mg/day) reported an additional 24-h ambulatory BP reduction of -6.2/-4.2 mmHg (*P*<0.001; -7.1/-5.7 mmHg when baseline 25(OH)D <30 ng/mL, *n*=113) with 2,000 IU/day vitamin D for 6 months, and comparable tolerability versus placebo.
  - **Beveridge LA et al. (2015, *JAMA Intern Med*, PMID 25775274)**: Systematic review and meta-analysis (46 RCTs, *n*=4,541; individual patient data from 27 RCTs, *n*=3,092) demonstrated **no effect** of vitamin D on SBP (0.0 mmHg, 95% CI -0.8 to 0.8; IPD -0.5 mmHg) or DBP (-0.1 mmHg, 95% CI -0.6 to 0.5; IPD +0.2 mmHg), concluding vitamin D should not be used as an antihypertensive agent.
- **Calcium Balance**: Routine OTC vitamin D3 intakes seldom cause hypercalcemia, whereas marked hypercalcemia from excess dosing, granulomatous disease, or active vitamin D analogues could theoretically oppose calcium channel blockade.

### 3. Clinical Safety Framing (Physician / Pharmacist Discussion Only)
Because efonidipine is a prescription antihypertensive and direct interaction data are absent, any vitamin D3 supplementation plan should be reviewed with the prescribing physician or pharmacist. No personal dosing advice is provided. Clinicians may monitor blood pressure, serum calcium, and 25(OH)D (plus renal function/proteinuria where indicated), especially in CKD or patients on concomitant CYP3A4-sensitive drugs or high-dose vitamin D regimens.

```json
{
  "id": "vitamin_d3_plus_efonidipine",
  "pair_a": "Vitamin D3",
  "pair_b": "Efonidipine",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Éfonidipine",
  "name_en": "Vitamin D3 + Efonidipine",
  "subtitle_fr": "Aucune étude clinique directe ; prudence modérée liée à l’axe CYP3A4/P-gp et au suivi tensionnel ou calcique.",
  "subtitle_en": "No direct human trial; mild caution via the CYP3A4/P-gp axis and routine blood pressure or calcium monitoring.",
  "verdict_fr": "Prudence modérée (niveau 2/4). Aucune étude humaine n’a évalué directement l’association vitamine D3 (cholécalciférol) et éfonidipine, inhibiteur calcique dihydropyridine bloquant les canaux L et T. Aux apports usuels, aucun risque majeur documenté n’émerge. Toutefois, la réplétion en vitamine D peut augmenter la clairance de certains substrats du CYP3A4 chez le sujet sain, tandis que l’éfonidipine inhibe CYP3A4 et P-gp in vitro et chez l’animal. De plus, l’effet antihypertenseur de la vitamine D reste contradictoire, et tout excès calcique lié à de fortes doses peut interférer avec l’action des inhibiteurs calciques. Une discussion avec le médecin ou le pharmacien reste indispensable avant d’associer ce médicament sur ordonnance.",
  "verdict_en": "Mild-to-moderate caution (severity 2/4). No human clinical study has directly evaluated vitamin D3 (cholecalciferol) combined with efonidipine, a dual L- and T-type dihydropyridine calcium channel blocker. Standard vitamin D3 intakes show no documented major hazard. However, cholecalciferol repletion can increase clearance of certain CYP3A4 substrates in healthy adults, while efonidipine inhibits CYP3A4 and P-gp in vitro and in rats. In addition, blood pressure effects of vitamin D remain inconsistent across trials, and marked hypercalcemia from excess dosing could theoretically oppose calcium channel blockade. Discuss co-use with a physician or pharmacist because efonidipine is a prescription agent.",
  "mechanism_fr": "Deux mécanismes pharmacocinétiques indirects et bidirectionnels sont plausibles. Premièrement, la forme active 1,25(OH)2D active le récepteur nucléaire VDR et peut induire la transcription intestinale du CYP3A4, augmentant potentiellement la clairance des médicaments métabolisés par cette voie (dont de nombreuses dihydropyridines). Deuxièmement, l’éfonidipine inhibe le CYP3A4 (CI50 de 0,08 µM in vitro chez le rat) et le transporteur P-gp (CI50 de 17,3 µM et 20,6 µM pour ses énantiomères (-) et (+) dans des cellules LLC-GA5-COL150), alors que le CYP3A4 participe aussi à l’inactivation de la vitamine D. Sur le plan pharmacodynamique, l’éfonidipine bloque les canaux calciques L et T (vasodilatation artériolaire afférente et efférente, baisse de la protéinurie) ; une hypercalcémie iatrogène importante pourrait théoriquement antagoniser ce blocage, bien que ce risque reste exceptionnel aux apports nutritionnels courants.",
  "mechanism_en": "Two indirect, bidirectional pharmacokinetic pathways are plausible. First, active 1,25(OH)2D engages the vitamin D receptor (VDR) and can transcriptionally induce intestinal CYP3A4, potentially accelerating clearance of CYP3A4-metabolized drugs (a pathway shared by many dihydropyridine calcium channel blockers). Second, efonidipine inhibits CYP3A4 (IC50 0.08 µM in rat/in vitro assays) and P-gp efflux (IC50 17.3 µM and 20.6 µM for (-)- and (+)-efonidipine in LLC-GA5-COL150 cells), whereas CYP3A4 also participates in oxidative inactivation of vitamin D metabolites. Pharmacodynamically, efonidipine blocks both L- and T-type calcium channels, lowering blood pressure and proteinuria via afferent and efferent arteriolar dilation; severe hypercalcemia from excessive dosing could theoretically oppose calcium channel blockade, though routine intakes rarely cause hypercalcemia.",
  "clinical_evidence_fr": "Aucune publication PubMed ne teste directement le couple vitamine D3 + éfonidipine. Les preuves reposent sur des études de classe. Chez l’humain, la réplétion en cholécalciférol (jusqu’à 16 semaines) a augmenté la clairance du midazolam oral (sonde CYP3A4) chez tous les témoins sains (n=5, médiane +10,5 L/h ; PMID 35678297), mais pas dans l’insuffisance rénale chronique (n=14). De même, la vitamine D (800 UI/j, 6 semaines, n=16) a réduit les concentrations d’atorvastatine (substrat CYP3A4, p<0,001 ; PMID 18754003). Côté tension, un essai contrôlé (nifédipine 30 mg/j ± vitamine D 2 000 UI/j, n=126) a noté -6,2/-4,2 mmHg sur 24 h (p<0,001 ; PMID 24942709), mais une méta-analyse sur données individuelles (46 essais, n=4 541) ne retrouve aucun effet antihypertenseur significatif (0,0/-0,1 mmHg ; PMID 25775274). Les données d’inhibition CYP3A4/P-gp par l’éfonidipine restent précliniques (PMID 22210483, 11145223).",
  "clinical_evidence_en": "Zero PubMed records directly test vitamin D3 plus efonidipine; evidence comes from class and mechanistic studies. In humans, cholecalciferol repletion (up to 16 wk) raised oral midazolam (CYP3A4 probe) clearance in all healthy controls (n=5; median +10.5 L/h; PMID 35678297), with no change in CKD (n=14). Vitamin D (800 IU/d, 6 wk, n=16) also lowered atorvastatin (CYP3A4 substrate) and active metabolite levels (P<0.001; PMID 18754003). For BP, one RCT adding vitamin D (2,000 IU/d) to nifedipine (30 mg/d; n=126) showed -6.2/-4.2 mmHg over 24 h (P<0.001; PMID 24942709), while an IPD meta-analysis (46 trials, n=4,541) found no BP effect (0.0/-0.1 mmHg; PMID 25775274). Efonidipine CYP3A4/P-gp inhibition data are preclinical (PMID 22210483, 11145223); human CYP3A4 gain-of-function mutations accelerate 1,25(OH)2D inactivation (PMID 29461981).",
  "guidance_fr": "Échangez avec votre médecin ou votre pharmacien avant d’initier ou d’ajuster une supplémentation en vitamine D3 pendant un traitement par éfonidipine, notamment en cas d’insuffisance rénale chronique, de maladie granulomateuse, d’hyperparathyroïdie ou de prise de dérivés actifs de la vitamine D. Ne modifiez jamais la prescription d’éfonidipine sans avis médical. Le praticien pourra juger utile de surveiller la tension artérielle, la calcémie et le taux sérique de 25(OH)D (ainsi que la fonction rénale ou la protéinurie selon le contexte) afin d’écarter toute variation d’efficacité tensionnelle ou tout excès de calcium. Évitez l’automédication par doses massives de vitamine D sans contrôle biologique, et signalez toute baisse ou hausse inhabituelle de la tension, fatigue, soif intense, nausées ou œdèmes.",
  "guidance_en": "Discuss starting or modifying vitamin D3 supplementation with your physician or pharmacist while taking prescription efonidipine, especially in chronic kidney disease, granulomatous disorders, hyperparathyroidism, or alongside active vitamin D analogues. Never adjust efonidipine therapy without medical supervision. Your clinician may consider monitoring blood pressure, serum calcium, and 25-hydroxyvitamin D (plus renal parameters where relevant) to rule out altered blood pressure control or calcium excess. Avoid unsupervised high-dose vitamin D supplementation, and promptly report unusual blood pressure changes, excessive thirst, nausea, fatigue, confusion, or peripheral edema to your care team.",
  "pmids": [
    "35678297",
    "18754003",
    "24942709",
    "25775274",
    "22210483",
    "11145223",
    "29461981",
    "12070536"
  ],
  "refs": [
    {
      "label": "Tuey SM et al., J Clin Pharmacol 2022 — Cholecalciferol & midazolam CYP3A4 PK",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35678297/"
    },
    {
      "label": "Schwartz JB, Clin Pharmacol Ther 2009 — Vitamin D & atorvastatin interaction",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Chen WR et al., Atherosclerosis 2014 — Vitamin D + nifedipine RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24942709/"
    },
    {
      "label": "Beveridge LA et al., JAMA Intern Med 2015 — Vitamin D & BP IPD meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "Li C et al., J Pharmacokinet Pharmacodyn 2012 — Efonidipine CYP3A4/P-gp",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22210483/"
    },
    {
      "label": "Roizen JD et al., J Clin Invest 2018 — CYP3A4 mutation & vitamin D inactivation",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29461981/"
    }
  ]
}
```