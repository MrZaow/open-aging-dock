<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_lacidipine | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Clinical Pharmacology Verdict: Vitamin D3 + Lacidipine — **CAUTION (Severity 2/4)**

No direct human clinical trial, pharmacokinetic interaction study, or case report evaluates **cholecalciferol (vitamin D3)** co-administered specifically with **lacidipine** (PubMed direct search: 0 hits). Official lacidipine summaries of product characteristics list strong CYP3A4 inhibitors and inducers as key interaction risks, but do not list vitamin D3 as a contraindication.

Nevertheless, classifying this OTC×Rx pair as **CAUTION (severity 2/4)**—rather than neutral or synergistic—best reflects two converging class-level mechanisms relevant to **high-dose supplementation** or **co-administered calcium**:

1. **Shared CYP3A4 Pharmacokinetic Pathway (Theoretical Induction)**
   - **Lacidipine** is a lipophilic 1,4-dihydropyridine calcium channel blocker (CCB) undergoing extensive hepatic and intestinal CYP3A4 first-pass metabolism. In healthy volunteers (n = 18), lacidipine 4 mg/d increased simvastatin Cmax by ~70% and AUC(0–24 h) by ~35% (PMID 11259986), and human liver microsome data confirm weak CYP3A4 inhibition (Ki = 29.34 µmol/L; PMID 22161476).
   - **Active vitamin D (1,25(OH)2D3)** activates the VDR–RXR heterodimer, binding the ER6 response element of the *CYP3A4* promoter and inducing intestinal CYP3A4 transcription (PMID 11723248).
   - **Clinical proof-of-concept:** In a human PK study of 16 patients, supplemental vitamin D (800 IU/d for 6 weeks) significantly lowered plasma concentrations of the CYP3A4 substrate **atorvastatin** and its active metabolites (P < 0.001; PMID 18754003), consistent with CYP3A4 induction. While far weaker than classical inducers such as rifampicin or carbamazepine, sustained high-dose cholecalciferol could theoretically reduce lacidipine exposure.

2. **Pharmacodynamic & Calcium Homeostasis Effects (Mixed Class Data)**
   - **Antagonism signal (calcium + vitamin D):** In a triple-blind RCT of 98 postmenopausal hypertensive women over 8 weeks using 24-h ABPM (PMID 35562420), calcium plus vitamin D increased mean SBP (P = 0.047) and DBP (P = 0.015), with notable elevations versus baseline among **CCB users** (SBP P = 0.019; DBP P = 0.001). Because calcium was co-supplemented, vitamin D3's isolated contribution cannot be separated, though a large meta-analysis of calcium + vitamin D (8 RCTs, n = 36,806; PMID 28230063) showed no overall office-BP benefit and a +1.49 mmHg SBP subgroup signal in men. Mechanistically, excess vitamin D increases intestinal calcium absorption, and frank hypercalcemia can oppose CCB-mediated vasodilation.
   - **Conflicting DHP-CCB trial vs. general-population null meta-analysis:** One double-blind RCT adding vitamin D 2,000 IU/d to **nifedipine** 30 mg/d (n = 126, 6 months; PMID 24942709) reported a greater 24-h BP reduction (−6.2/−4.2 mmHg vs. placebo, P < 0.001), particularly when baseline 25(OH)D was <30 ng/mL (−7.1/−5.7 mmHg). However, a comprehensive meta-analysis of 27 RCTs (n = 3,810; PMID 31922371) found **no significant BP-lowering effect** of vitamin D alone (SBP WMD −0.00 mmHg; DBP +0.19 mmHg). Thus, claiming clinical synergy for lacidipine is unsupported.

### Practical Framing (Physician/Pharmacist Discussion Only)
- Because lacidipine is a prescription antihypertensive, patients should **not** alter therapy independently.
- Physiological, clinician-approved maintenance vitamin D3 supplementation is typically compatible with dihydropyridine CCBs in normocalcemic individuals.
- Before initiating **high-dose OTC vitamin D3** or **combined calcium + vitamin D3**, consult a physician or pharmacist; periodic home/office BP checks and, when clinically indicated (high doses, renal impairment, or calcium co-use), serum calcium and 25(OH)D monitoring are prudent precautions.

```json
{
  "id": "vitamin_d3_plus_lacidipine",
  "pair_a": "Vitamin D3",
  "pair_b": "Lacidipine",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Lacidipine",
  "name_en": "Vitamin D3 + Lacidipine",
  "subtitle_fr": "Aucune étude clinique directe ; vigilance légère (CYP3A4 et calcium) en cas de forte dose",
  "subtitle_en": "No direct clinical study; mild class-level caution (CYP3A4 and calcium) at high doses",
  "verdict_fr": "Prudence légère à modérée (niveau 2/4), sans contre-indication établie. Aucun essai clinique ni rapport de pharmacocinétique n'a évalué directement l'association vitamine D3 (cholécalciférol) + lacidipine chez l'humain. Aux doses physiologiques usuelles, la co-administration est généralement bien tolérée. Toutefois, deux mécanismes indirects de classe justifient une vigilance : un possible effet inducteur de la vitamine D sur le CYP3A4 (voie métabolique majeure de la lacidipine) et un risque théorique d'atténuation tensionnelle en cas d'hypercalcémie ou de supplémentation associée en calcium. À discuter avec votre médecin ou pharmacien avant tout apport élevé.",
  "verdict_en": "Mild-to-moderate caution (severity 2/4), with no established contraindication. No human clinical trial or pharmacokinetic study has directly evaluated cholecalciferol (vitamin D3) plus lacidipine. At routine maintenance intakes, co-administration is generally well tolerated. However, two indirect class-level pathways support monitoring: potential vitamin D-mediated induction of CYP3A4 (lacidipine's primary clearance enzyme) and possible blunting of blood-pressure control if hypercalcemia or co-supplemented calcium occurs. Discuss high-dose supplementation with your physician or pharmacist.",
  "mechanism_fr": "Pharmacocinétique (CYP3A4) : la lacidipine est un inhibiteur calcique dihydropyridine lipophile fortement métabolisé par le CYP3A4 hépatique et intestinal ; elle partage cette voie avec la simvastatine et l'inhibe faiblement in vitro (Ki = 29,34 µmol/L). Le métabolite actif 1,25(OH)2D3 active le récepteur VDR-RXR, qui se fixe sur le motif ER6 du promoteur CYP3A4 et stimule sa transcription intestinale. Des apports élevés ou prolongés en vitamine D3 pourraient donc théoriquement accélérer la clairance de la lacidipine. Pharmacodynamique (calcium) : la vitamine D3 augmente l'absorption intestinale du calcium ; en cas d'excès induisant une hypercalcémie, le calcium extracellulaire élevé peut s'opposer partiellement à la vasodilatation induite par les inhibiteurs calciques et modifier le contrôle tensionnel.",
  "mechanism_en": "Pharmacokinetics (CYP3A4): lacidipine is a lipophilic dihydropyridine calcium channel blocker extensively metabolized by hepatic and intestinal CYP3A4; it shares this pathway with simvastatin and weakly inhibits CYP3A4 in vitro (Ki = 29.34 µmol/L). Active 1,25(OH)2D3 binds the vitamin D receptor (VDR-RXR), which activates the CYP3A4 promoter ER6 motif and upregulates intestinal CYP3A4 transcription. Sustained high-dose vitamin D3 could therefore theoretically increase lacidipine clearance. Pharmacodynamics (calcium): vitamin D3 enhances intestinal calcium absorption; if excess intake triggers hypercalcemia, elevated extracellular calcium may partially counteract calcium-channel-blocker vasodilation and impair blood-pressure control.",
  "clinical_evidence_fr": "Aucune donnée clinique directe sur vitamine D3 + lacidipine. Les preuves proviennent d'études de classe : chez 16 patients, 800 UI/j de vitamine D (6 sem.) ont réduit les taux d'atorvastatine, substrat du CYP3A4 (p < 0,001 ; Schwartz 2009), compatible avec une induction du CYP3A4. Un ECR triple aveugle (n = 98 femmes hypertendues, 8 sem. ; Sharifi 2022) a montré une hausse de la PA 24 h sous calcium + vitamine D chez les utilisatrices d'inhibiteurs calciques (PAS p = 0,019 ; PAD p = 0,001), bien que le calcium confonde l'effet propre de la vitamine D. À l'inverse, nifédipine + vitamine D 2 000 UI/j (n = 126, 6 mois ; Chen 2014) a réduit la PA 24 h de −6,2/−4,2 mmHg (p < 0,001), tandis qu'une méta-analyse de 27 ECR (n = 3 810 ; Zhang 2020) conclut à un effet nul de la vitamine D seule.",
  "clinical_evidence_en": "No direct clinical study exists for vitamin D3 + lacidipine. Class evidence is mixed: in 16 patients, vitamin D 800 IU/d (6 weeks) lowered plasma atorvastatin, a CYP3A4 substrate (P < 0.001; Schwartz 2009), consistent with CYP3A4 induction. A triple-blind RCT (n = 98 hypertensive women, 8 weeks; Sharifi 2022) found calcium + vitamin D raised 24-h BP in CCB users (SBP P = 0.019; DBP P = 0.001), though calcium confounds vitamin D3's isolated effect. Conversely, adding vitamin D 2,000 IU/d to nifedipine (n = 126, 6 months; Chen 2014) lowered 24-h BP by −6.2/−4.2 mmHg vs placebo (P < 0.001), whereas a 27-RCT meta-analysis (n = 3,810; Zhang 2020) found no BP reduction from vitamin D alone.",
  "guidance_fr": "Ne modifiez ni la lacidipine ni une supplémentation prescrite sans avis médical. Avant d'associer une vitamine D3 en vente libre à forte dose — ou un complément combinant vitamine D3 et calcium — discutez-en avec votre médecin ou votre pharmacien. En cas de cure prolongée à forte dose, d'insuffisance rénale ou d'apport calcique associé, le clinicien pourra juger utile un suivi de la pression artérielle (notamment en automesure), de la calcémie et du statut 25(OH)D. Les apports standards validés par un professionnel de santé posent rarement problème chez les patients normocalcémiques. Consultez rapidement si des signes d'hypercalcémie (soif intense, nausées, fatigue marquée, palpitations) ou une hausse inhabituelle de la tension apparaissent.",
  "guidance_en": "Do not stop or alter lacidipine or prescribed supplements without medical advice. Before starting high-dose over-the-counter vitamin D3—or a combined calcium plus vitamin D3 product—review the plan with your physician or pharmacist. During sustained high-dose supplementation, kidney disease, or concomitant calcium intake, your clinician may consider monitoring blood pressure, serum calcium, and 25(OH)D status. Routine clinician-approved maintenance supplementation rarely causes issues in normocalcemic patients. Seek prompt medical evaluation if signs suggestive of hypercalcemia (marked thirst, nausea, unusual fatigue, palpitations) or unexpected blood-pressure elevations occur.",
  "pmids": [
    "35562420",
    "18754003",
    "24942709",
    "11259986",
    "22161476",
    "11723248",
    "31922371",
    "28230063"
  ],
  "refs": [
    {
      "label": "Sharifi et al. (2022) Hypertens Res — Ca+Vit D and BP in CCB users (RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35562420/"
    },
    {
      "label": "Schwartz (2009) Clin Pharmacol Ther — Vitamin D & atorvastatin (CYP3A4)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Chen et al. (2014) Atherosclerosis — Vitamin D + nifedipine RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24942709/"
    },
    {
      "label": "Ziviani et al. (2001) Br J Clin Pharmacol — Lacidipine & simvastatin PK",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11259986/"
    },
    {
      "label": "Zhang et al. (2020) Prev Chronic Dis — Vitamin D & BP meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31922371/"
    },
    {
      "label": "NIH ODS — Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```