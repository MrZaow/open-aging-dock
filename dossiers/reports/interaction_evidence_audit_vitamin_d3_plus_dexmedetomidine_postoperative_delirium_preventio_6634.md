<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_dexmedetomidine_postoperative_delirium_preventio | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Dexmedetomidine for Postoperative Delirium Prevention in Older Adults

### Verdict: NEUTRAL (Severity 1/4)
No human randomized controlled trial (RCT), observational combination study, or dedicated drug-drug interaction (DDI) study directly evaluates **Vitamin D3 (cholecalciferol)** co-administered with **dexmedetomidine** for preventing postoperative delirium (POD) in older adults. Neither clinically relevant pharmacokinetic interference nor established synergistic efficacy has been demonstrated at physiological vitamin D3 intakes.

### 1. Pharmacokinetic Evaluation (CYP / UGT / Absorption)
- **Dexmedetomidine clearance**: Highly selective α2-adrenoceptor agonist (α2:α1 ratio 1620:1) metabolized predominantly in the liver to inactive metabolites via direct N-glucuronidation (**UGT2B10**, **UGT1A4**) and aliphatic hydroxylation (**CYP2A6**), with substantial inter-individual PK variability in ICU patients (Weerink et al., 2017, PMID 28105598; *Front Pharmacol* 2022, PMID 35873555). In surgical patients, *CYP2A6* `rs28399433` minor C-allele carriers showed reduced metabolic efficiency, higher plasma concentrations, and greater sedation sensitivity (OR 0.27, 95% CI 0.11–0.65, p = 0.003; PMID 35873555).
- **Vitamin D3 pathway**: Activated by 25-hydroxylation and renal 1α-hydroxylation; active 1,25-dihydroxyvitamin D signals via the nuclear vitamin D receptor (VDR), which modulates **CYP3A4** expression and undergoes bidirectional CYP3A4 interplay (Wang et al., 2013, PMID 22985909).
- **Interaction likelihood**: Vitamin D3 is not an established inhibitor or inducer of CYP2A6, UGT2B10, or UGT1A4, and IV dexmedetomidine bypasses intestinal chelation or absorption pathways. **No clinically meaningful PK interaction is expected** at standard intakes.

### 2. Pharmacodynamic & Clinical Efficacy Appraisal
- **Dexmedetomidine (Rx, hospital/ICU only)**: Well-established preventive effect in older surgical cohorts. In a double-blind RCT of 700 ICU patients ≥65 years after non-cardiac surgery, low-dose IV dexmedetomidine (0.1 μg/kg/h) lowered 7-day POD from 23% (79/350) to 9% (32/350; OR 0.35, 95% CI 0.22–0.54, p < 0.0001) without excess hypotension or bradycardia at that low dose (Su et al., 2016, PMID 27542303). A meta-analysis of 16 RCTs (n = 4,534) confirmed reduced POD (RR 0.51, 95% CI 0.43–0.61, p < 0.01) while highlighting increased bradycardia and hypotension across broader protocols (Shen et al., 2020, PMID 32215933).
- **Vitamin D3 (OTC biomarker/supplementation)**: Evidence is purely indirect and inconsistent.
  - A meta-analysis of 7 cohort studies (n = 2,673) linked preoperative vitamin D deficiency (VDD) to POD/POCD (OR 1.54, 95% CI 1.21–1.97, p < 0.01; I² = 29.2%), but the 95% prediction interval crossed unity (0.89–2.67), and insufficiency was non-significant (OR 0.88, 95% CI 0.49–1.57, p = 0.66) (Hung et al., 2022, PMID 35255352).
  - UK Biobank Mendelian randomization (n = 313,121; 544 delirium admissions) supported a protective genetic association (HR 0.74 per 10 nmol/L, 95% CI 0.62–0.87, p = 0.0004; Bowman et al., 2019, PMID 30770424).
  - A 2025 TriNetX retrospective cohort (6,218 matched pairs ≥50 years, musculoskeletal surgery) associated VDD (≤20 ng/mL) with higher 30-day POD vs sufficiency (≥30 ng/mL; 1.0% vs 0.5%, OR 2.18, 95% CI 1.41–3.36, p < 0.001; Hung et al., 2025, PMID 40747334).
  - **Null counter-evidence**: In a 2024 prospective major cardiac surgery cohort (n = 390; 44% VDD), preoperative total 25(OH)D did not differ between patients with and without POD (median 20 vs 23 ng/mL, p = 0.37; Sparling et al., 2024, PMID 38553312).
  - No adequately powered RCT confirms that acute preoperative vitamin D3 supplementation reduces POD, and none tests it combined with dexmedetomidine.

### 3. Safety Considerations & Clinical Guidance
- **Dexmedetomidine risks**: Prescription-only hospital sedation requiring continuous hemodynamic monitoring for bradycardia, AV conduction slowing, and hypotension (*GABRA2* `rs279847` GG genotype linked to larger HR drops, OR 4.32, 95% CI 1.96–9.50, p = 0.00027; PMID 35873555).
- **Paradoxical Vitamin D3 overdose risk**: Excess unsupervised liquid cholecalciferol in an older adult caused severe hypercalcemia, hyponatremia, hypokalemia, hypomagnesemia, muscle weakness, and delirium (Yu et al., 2024, PMID 39969362)—directly counteracting delirium prevention and creating electrolyte vulnerability perioperatively.
- **Clinical framing**: Patients and caregivers should review all supplements with the anesthesiologist, physician, or pharmacist before elective surgery rather than self-dosing vitamin D3 as an adjunct to hospital-managed dexmedetomidine.

```json
{
  "id": "vitamin_d3_plus_dexmedetomidine_postoperative_delirium_preventio",
  "pair_a": "Vitamin D3",
  "pair_b": "Dexmedetomidine (postoperative delirium prevention in older adults)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Dexmédétomidine (prévention du delirium postopératoire)",
  "name_en": "Vitamin D3 + Dexmedetomidine (postoperative delirium prevention)",
  "subtitle_fr": "Aucune interaction pharmacocinétique significative ni synergie clinique prouvée chez le sujet âgé opéré",
  "subtitle_en": "No clinically relevant pharmacokinetic interaction or proven combined synergy in older surgical adults",
  "verdict_fr": "Classification : NEUTRE (sévérité 1/4). Aucun essai contrôlé randomisé humain n'a évalué l'association directe vitamine D3 + dexmédétomidine pour prévenir le delirium postopératoire (DPO) chez la personne âgée. Aucune interaction pharmacocinétique cliniquement significative n'est attendue aux apports nutritionnels usuels, car leurs voies métaboliques hépatiques diffèrent. La réduction démontrée du DPO repose sur la dexmédétomidine seule en milieu hospitalier, tandis que le statut vitaminique D demeure un marqueur de risque observationnel aux résultats prospectifs mitigés. Toute supplémentation périopératoire doit être discutée avec le médecin anesthésiste ou le pharmacien.",
  "verdict_en": "Classification: NEUTRAL (severity 1/4). No human randomized controlled trial has directly tested combining vitamin D3 with dexmedetomidine for postoperative delirium (POD) prevention in older adults. No clinically significant pharmacokinetic interaction is expected at standard maintenance intakes because their hepatic metabolic pathways do not substantially overlap. Established POD risk reduction comes from hospital-monitored dexmedetomidine alone, whereas vitamin D status remains an observational risk marker with mixed prospective cardiac data. Any perioperative supplementation or sedative protocol should be discussed exclusively with the anesthesiologist, physician, or pharmacist.",
  "mechanism_fr": "La dexmédétomidine est un agoniste α2-adrénergique très sélectif (ratio α2:α1 de 1620:1) induisant une sédation proche du sommeil naturel avec dépression respiratoire minime, mais exposant à une bradycardie et une hypotension (PMID 28105598). Elle est majoritairement éliminée par le foie en métabolites inactifs via N-glucuronidation (UGT2B10, UGT1A4) et hydroxylation oxydative (CYP2A6), avec une forte variabilité interindividuelle en réanimation (PMID 28105598, 35873555). La vitamine D3 active (calcitriol) agit via le récepteur nucléaire VDR, impliqué notamment dans l'expression de CYP3A4 et non de CYP2A6, UGT2B10 ou UGT1A4. Sur le plan pharmacodynamique, une synergie neuroprotectrice anti-inflammatoire reste purement hypothétique. En revanche, un surdosage en vitamine D3 entraîne hypercalcémie et troubles électrolytiques pouvant eux-mêmes déclencher un delirium.",
  "mechanism_en": "Dexmedetomidine is a highly selective α2-adrenoceptor agonist (α2:α1 ratio 1620:1) producing natural sleep-like sedation with minimal respiratory depression, alongside bradycardia and hypotension risks (PMID 28105598). It undergoes extensive hepatic clearance to inactive metabolites via direct N-glucuronidation (UGT2B10, UGT1A4) and hydroxylation (CYP2A6), with marked inter-individual variability in ICU patients (PMID 28105598, 35873555). Active vitamin D3 acts through the nuclear VDR, which regulates CYP3A4 rather than CYP2A6, UGT2B10, or UGT1A4, so meaningful CYP/UGT competition is not expected. Pharmacodynamically, additive anti-inflammatory or neuroprotective synergy remains hypothetical. Conversely, excess vitamin D3 can cause hypercalcemia and electrolyte disturbances that paradoxically trigger delirium and complicate hemodynamic stability.",
  "clinical_evidence_fr": "Aucun essai humain n'a testé l'association directe. Pour la dexmédétomidine seule en réanimation (≥65 ans, chirurgie non cardiaque), un essai randomisé (n=700) réduit le DPO à faible dose (9 % vs 23 %, OR 0,35 ; IC 95 % 0,22–0,54 ; p<0,0001 ; PMID 27542303), et une méta-analyse de 16 essais (n=4 534) confirme le gain (RR 0,51 ; IC 95 % 0,43–0,61) avec plus de bradycardies/hypotensions (PMID 32215933). Côté vitamine D3, une méta-analyse de 7 cohortes (n=2 673) lie la carence au DPO/POCD (OR 1,54 ; IC 95 % 1,21–1,97 ; IP 95 % 0,89–2,67 ; insuffisance NS ; PMID 35255352) et une randomisation mendélienne (n=313 121) montre un HR de 0,74 par 10 nmol/L (PMID 30770424). Toutefois, une cohorte cardiaque (n=390) est nulle (médiane 20 vs 23 ng/mL ; p=0,37 ; PMID 38553312). Un cas gériatrique rapporte un delirium par surdosage de D3 liquide (PMID 39969362).",
  "clinical_evidence_en": "No human trial has tested both agents combined. For dexmedetomidine alone (ICU, ≥65 yrs, non-cardiac surgery), an RCT (n=700) lowered POD at low dose (9% vs 23%; OR 0.35; 95% CI 0.22–0.54; p<0.0001; PMID 27542303). A meta-analysis of 16 RCTs (n=4,534) confirmed benefit (RR 0.51; 95% CI 0.43–0.61) with higher bradycardia and hypotension (PMID 32215933). For vitamin D3, a meta-analysis of 7 cohorts (n=2,673) linked deficiency to POD/POCD (OR 1.54; 95% CI 1.21–1.97; 95% PI 0.89–2.67; insufficiency NS; PMID 35255352), and UK Biobank Mendelian randomization (n=313,121) yielded HR 0.74 per 10 nmol/L (PMID 30770424). Yet a cardiac surgery cohort (n=390) found no link (median 20 vs 23 ng/mL; p=0.37; PMID 38553312). An elderly case report documented hypercalcemic delirium from excess liquid D3 (PMID 39969362).",
  "guidance_fr": "La dexmédétomidine est un médicament sur prescription réservé à l'hôpital sous surveillance cardiorespiratoire continue : toute décision concernant la prévention du delirium postopératoire relève exclusivement du médecin anesthésiste, du chirurgien ou du réanimateur. Ne pas modifier ni interrompre un traitement de vitamine D3 prescrit sans avis médical. Avant une chirurgie programmée chez le sujet âgé, il est pertinent de discuter avec l'équipe médicale ou le pharmacien de l'intérêt d'un dosage de 25(OH)D et de l'ensemble des compléments pris. Éviter absolument toute automédication à forte dose (notamment en gouttes liquides concentrées), car l'intoxication à la vitamine D3 provoque hypercalcémie, déséquilibres électrolytiques et delirium paradoxal (PMID 39969362). Les apports doivent rester strictement encadrés par un professionnel de santé.",
  "guidance_en": "Dexmedetomidine is a prescription-only, hospital-administered agent requiring continuous cardiorespiratory monitoring; decisions regarding postoperative delirium prevention belong solely to the anesthesiologist, surgeon, or intensivist. Do not start, stop, or alter prescribed vitamin D3 regimens without medical advice. Ahead of elective surgery in older adults, review all supplements and ask the physician or pharmacist whether checking baseline serum 25(OH)D is appropriate. Avoid unsupervised high-dose over-the-counter vitamin D3—especially concentrated liquid drops—since toxicity can cause hypercalcemia, hypokalemia, hypomagnesemia, hyponatremia, and paradoxical delirium (PMID 39969362). Any correction of deficiency should be clinically supervised rather than self-directed as an unverified adjunct to dexmedetomidine.",
  "pmids": [
    "27542303",
    "32215933",
    "28105598",
    "35873555",
    "35255352",
    "38553312",
    "30770424",
    "39969362"
  ],
  "refs": [
    {
      "label": "Su et al. (2016) Lancet — Dexmedetomidine RCT for POD prevention",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27542303/"
    },
    {
      "label": "Shen et al. (2020) Clin Exp Pharmacol Physiol — Dexmedetomidine meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32215933/"
    },
    {
      "label": "Weerink et al. (2017) Clin Pharmacokinet — Dexmedetomidine PK/PD review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28105598/"
    },
    {
      "label": "Hung et al. (2022) J Clin Anesth — Preop vitamin D deficiency meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35255352/"
    },
    {
      "label": "Sparling et al. (2024) Br J Anaesth — 25(OH)D & cardiac surgery POD cohort",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38553312/"
    },
    {
      "label": "Yu et al. (2024) Medicine — Vitamin D3 overdose delirium case report",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39969362/"
    }
  ]
}
```