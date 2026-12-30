<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_canagliflozin | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 (Cholecalciferol) + Canagliflozin

### Verdict
**SYNERGY (Severity 1/4 — mild, preliminary protective interaction).** No clinically significant pharmacokinetic conflict is established between vitamin D3 and canagliflozin. Available human challenge data indicate that correcting baseline vitamin D deficiency blunts acute canagliflozin-induced perturbations in the FGF23/1,25-dihydroxyvitamin D/PTH axis. However, evidence is limited to short-term surrogate biomarkers in a small cohort (n = 11); no randomized trial demonstrates that vitamin D3 lowers clinical fracture incidence in canagliflozin users.

### Pharmacokinetic Assessment (UGT, CYP, Transporters)
- **Canagliflozin clearance:** Eliminated mainly via O-glucuronidation mediated by **UGT1A9** (metabolite M7) and **UGT2B4** (metabolite M5), with minor oxidative metabolism (~7%) via CYP3A4 (Francke et al., *J Clin Pharmacol* 2015, PMID 25827774; FDA Invokana label). Pharmacogenomic data confirm that UGT1A9*3 (+45% AUC) and UGT2B4*2 (+18% AUC) variants materially alter systemic exposure.
- **Vitamin D3 interaction potential:** Cholecalciferol does not meaningfully inhibit or induce UGT1A9 or UGT2B4. In a clinical probe study (Tuey et al., *J Clin Pharmacol* 2022, PMID 35678297), cholecalciferol repletion modestly increased oral midazolam (CYP3A4 substrate) clearance in non-CKD controls (n = 5, median +10.5 L/h) with no change in CKD patients (n = 14). Because CYP3A4 accounts for only ~7% of canagliflozin clearance, clinically relevant loss of canagliflozin efficacy via VDR-mediated CYP3A4 induction is unlikely.

### Pharmacodynamic Assessment (Bone-Mineral Axis)
- **Acute endocrine cascade:** In a single-blind randomized crossover study of 25 healthy hospitalized adults (Blau et al., *JCI Insight* 2018, PMID 29669938), canagliflozin 300 mg/day for 5 days increased placebo-subtracted serum phosphorus (+16%), intact plasma FGF23 (+20%), and plasma PTH (+25%), while decreasing active 1,25(OH)2D (−10%). A broader review of SGLT2 inhibitors (Cianciolo et al., *JBMR Plus* 2019, PMID 31768494) confirms similar mineral perturbations with serum calcium typically remaining within normal limits.
- **Direct Vitamin D3 + Canagliflozin human evidence:** In a paired outpatient challenge study (Shahidzadeh Yazdi et al., *J Clin Endocrinol Metab* 2024, PMID 37738423), 11 vitamin D-deficient individuals (25(OH)D ≤ 20 ng/mL) from a community-based Amish cohort in Lancaster, Pennsylvania received 5-day canagliflozin 300 mg/day challenges before and after cholecalciferol repletion (50,000 IU once or twice weekly for 4–6 weeks, targeting ≥ 30 ng/mL). Repletion increased mean 25(OH)D from 16.5 ± 1.6 to 44.3 ± 5.5 ng/mL (P = 0.0006) and 24,25(OH)2D from 1.0 ± 0.1 to 4.3 ± 0.6 ng/mL (P = 0.0002) without altering baseline 1,25(OH)2D or PTH. Post-repletion, canagliflozin-induced reductions in 1,25(OH)2D were attenuated from −31.3% ± 4.7% to −9.3% ± 8.3% (P = 0.04), and PTH elevations dropped from +36.2% ± 6.2% to +9.7% ± 3.7% (P = 0.005).
- **Long-term skeletal outcomes (context):** In the CANVAS Program (n = 10,142; Neal et al., *NEJM* 2017, PMID 28605608), fractures were higher with canagliflozin than placebo (15.4 vs 11.9 per 1,000 patient-years; HR 1.26, 95% CI 1.04–1.52). A 104-week randomized study in 716 older adults with T2DM (Bilezikian et al., *JCEM* 2016, PMID 26580234) reported small placebo-subtracted total hip BMD losses (−0.9% at 100 mg, −1.2% at 300 mg) without meaningful changes in bone strength. Conversely, CREDENCE (n = 4,401 with diabetic nephropathy; Perkovic et al., *NEJM* 2019, PMID 30990260) found no significant difference in fracture rates.

### Key Limitations & Safety Framing
- **Evidence limits:** Small sample size (n = 11), short 5-day exposure, community-based Amish cohort in Lancaster, Pennsylvania, and biomarker-only endpoints.
- **Safety boundary:** Canagliflozin tends to lower active 1,25(OH)2D rather than elevate it, making direct drug-induced hypercalcemia unlikely. Nevertheless, unsupervised vitamin D3 intake above the adult tolerable upper intake level of 4,000 IU (100 mcg)/day from all sources (NIH ODS / EFSA) increases risks of hypercalcemia, hypercalciuria, and nephrolithiasis.
- **Clinical action (physician/pharmacist discussion only):** Do not self-adjust prescription therapy or initiate high-dose vitamin D3 independently. Discuss 25(OH)D testing, appropriate supplementation targets, and serum calcium/renal monitoring with the prescribing physician or pharmacist, especially in patients with CKD, osteoporosis, or prior fractures.

```json
{
  "id": "vitamin_d3_plus_canagliflozin",
  "pair_a": "Vitamin D3",
  "pair_b": "Canagliflozin",
  "interaction_type": "SYNERGY",
  "severity": 1,
  "name_fr": "Vitamine D3 + Canagliflozine",
  "name_en": "Vitamin D3 + Canagliflozin",
  "subtitle_fr": "Soutien protecteur préliminaire de l'axe FGF23/PTH/1,25(OH)2D sans interaction pharmacocinétique établie",
  "subtitle_en": "Preliminary buffering of the FGF23/PTH/1,25(OH)2D axis without established pharmacokinetic conflict",
  "verdict_fr": "Synergie protectrice modeste et préliminaire (niveau 1/4). Aucune interaction pharmacocinétique cliniquement significative n'est décrite entre le cholécalciférol et la canagliflozine. En revanche, une étude humaine interventionnelle (n = 11) suggère que la correction d'une carence en vitamine D atténue la baisse aiguë de 1,25(OH)2D et la hausse de PTH induites par la canagliflozine. Les preuves portent toutefois sur des biomarqueurs à court terme, sans essai démontrant une réduction clinique des fractures. À discuter avec le médecin ou le pharmacien.",
  "verdict_en": "Modest, preliminary protective synergy (severity 1/4). No clinically significant pharmacokinetic interaction is established between cholecalciferol and canagliflozin. A paired human challenge study (n = 11) suggests that correcting vitamin D deficiency attenuates acute canagliflozin-induced reductions in 1,25(OH)2D and elevations in PTH. Because evidence relies on short-term surrogate biomarkers rather than fracture-endpoint trials, supplementation decisions should be discussed with a physician or pharmacist.",
  "mechanism_fr": "Pharmacocinétique : la canagliflozine est éliminée surtout par O-glucuronoconjugaison via UGT1A9 (métabolite M7) et UGT2B4 (M5), avec une oxydation CYP3A4 mineure (~7 %). Aucune interférence directe du cholécalciférol n'est établie sur ces voies ; bien que la réplétion en vitamine D3 ait augmenté modestement la clairance du midazolam (sonde CYP3A4) chez des sujets sains sans MRC, l'impact clinique sur la canagliflozine reste négligeable. Pharmacodynamie : la canagliflozine augmente le phosphate sérique, ce qui stimule le FGF23, inhibe la 1-alpha-hydroxylase (baisse de 1,25(OH)2D) et élève la PTH. Un statut suffisant en 25(OH)D tamponne cet axe hormonal sans induire d'hypercalcémie synergique (la calcémie reste habituellement normale sous iSGLT2).",
  "mechanism_en": "Pharmacokinetics: canagliflozin is primarily cleared via O-glucuronidation by UGT1A9 (M7) and UGT2B4 (M5), with minor CYP3A4 oxidation (~7%). No clinically relevant interference by cholecalciferol on these pathways is established; although vitamin D3 repletion modestly increased oral midazolam (CYP3A4 probe) clearance in non-CKD controls, clinical impact on canagliflozin exposure is unlikely. Pharmacodynamics: canagliflozin raises serum phosphate, triggering FGF23 secretion that suppresses 1,25(OH)2D synthesis and raises PTH. Adequate 25(OH)D stores buffer this calciotropic hormone perturbation, without synergistic hypercalcemia risk since serum calcium typically remains normal on SGLT2 inhibitors.",
  "clinical_evidence_fr": "Chez 25 volontaires sains (essai croisé randomisé, Blau 2018), la canagliflozine 300 mg/j × 5 jours a accru le phosphate (+16 %), le FGF23 (+20 %) et la PTH (+25 %), tout en réduisant le 1,25(OH)2D (−10 %). Dans l'étude appariée de Shahidzadeh Yazdi 2024 (n = 11 adultes carencés, 25(OH)D ≤ 20 ng/mL), la réplétion en vitamine D3 (25(OH)D de 16,5 à 44,3 ng/mL, P = 0,0006) a réduit l'effet aigu de la canagliflozine sur le 1,25(OH)2D (−31,3 % à −9,3 %, P = 0,04) et la PTH (+36,2 % à +9,7 %, P = 0,005). Sur les critères osseux, CANVAS (n = 10 142) a relevé un surrisque de fractures (15,4 vs 11,9/1 000 patients-années ; HR 1,26, IC 95 % 1,04–1,52) et une étude de 104 semaines (n = 716) une baisse modeste de DMO de hanche (−0,9 % à −1,2 %), mais CREDENCE (n = 4 401) n'a pas confirmé d'excès fracturaire.",
  "clinical_evidence_en": "In a randomized crossover study of 25 healthy adults (Blau 2018), canagliflozin 300 mg/day for 5 days increased serum phosphorus (+16%), intact FGF23 (+20%), and PTH (+25%) while lowering 1,25(OH)2D (−10%). In a paired outpatient study of 11 vitamin D-deficient adults (25(OH)D ≤ 20 ng/mL; Shahidzadeh Yazdi 2024), cholecalciferol repletion raised mean 25(OH)D from 16.5 to 44.3 ng/mL (P = 0.0006) and attenuated canagliflozin-induced drops in 1,25(OH)2D (−31.3% to −9.3%, P = 0.04) and rises in PTH (+36.2% to +9.7%, P = 0.005). Clinically, CANVAS (n = 10,142) noted more fractures (15.4 vs 11.9/1,000 patient-years; HR 1.26, 95% CI 1.04–1.52) and a 104-week RCT (n = 716) found modest hip BMD loss (−0.9% to −1.2%), whereas CREDENCE (n = 4,401) showed no excess fracture risk.",
  "guidance_fr": "Aucun schéma posologique personnel n'est recommandé ici : toute supplémentation en vitamine D3 chez un patient traité par canagliflozine doit être discutée avec le médecin prescripteur ou le pharmacien. La démarche clinique vise à éviter la carence en 25(OH)D, notamment chez les patients âgés, atteints de maladie rénale chronique ou à risque fracturaire, sans jamais dépasser en automédication la limite supérieure de sécurité adulte fixée à 4 000 UI (100 µg)/jour toutes sources confondues (NIH/EFSA). Des apports excessifs exposent à une hypercalcémie, une hypercalciurie ou des lithiases rénales. Discuter de l'intérêt d'un suivi biologique (25(OH)D, calcémie, fonction rénale) avec l'équipe soignante.",
  "guidance_en": "No personal dosing advice is provided here: any vitamin D3 supplementation alongside prescription canagliflozin should be discussed with the prescribing physician or pharmacist. Clinical framing focuses on avoiding 25(OH)D deficiency—especially in older adults, patients with chronic kidney disease, or those with elevated fracture risk—while not exceeding the adult tolerable upper intake level of 4,000 IU (100 mcg)/day from all sources (NIH/EFSA) without medical supervision, because excessive doses increase risks of hypercalcemia, hypercalciuria, and kidney stones. Discuss appropriate monitoring (25(OH)D, serum calcium, renal function) with your clinician.",
  "pmids": [
    "37738423",
    "29669938",
    "28605608",
    "30990260",
    "26580234",
    "31768494",
    "25827774",
    "35678297"
  ],
  "refs": [
    {
      "label": "Shahidzadeh Yazdi et al., JCEM 2024 (PMID 37738423)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37738423/"
    },
    {
      "label": "Blau et al., JCI Insight 2018 (PMID 29669938)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29669938/"
    },
    {
      "label": "Perkovic et al., NEJM 2019 - CREDENCE (PMID 30990260)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30990260/"
    },
    {
      "label": "Neal et al., NEJM 2017 - CANVAS (PMID 28605608)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28605608/"
    },
    {
      "label": "FDA Invokana (canagliflozin) Prescribing Information (2018)",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2018/204042s031lbl.pdf"
    },
    {
      "label": "NIH ODS - Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```