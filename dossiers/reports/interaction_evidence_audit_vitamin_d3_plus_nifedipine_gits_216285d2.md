<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_nifedipine_gits | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Clinical Pharmacology Synthesis: Vitamin D3 + Nifedipine (GITS)

**Classification:** CAUTION (`severity: 2/4`). Official nifedipine prescribing information does not flag a major direct contraindication with cholecalciferol (vitamin D3) alone. However, combining OTC vitamin D3 with prescription extended-release nifedipine (GITS) warrants physician or pharmacist awareness due to modest, potentially opposing pharmacodynamic (PD) and pharmacokinetic (PK) signals—plus a distinct calcium-load caveat.

#### 1. Direct Clinical Evidence (PD Blood Pressure Effects)
- **Essential hypertension RCT (PMID 24942709, Chen et al., 2014):** Single-center, double-blind, placebo-controlled trial (n = 126, Beijing; ChiCTR-ONC-13003840) in grades I–II essential hypertension on nifedipine 30 mg/day. Add-on vitamin D (2,000 IU/day, 6 months) raised mean 25(OH)D from 19.4 ± 11.6 to 34.1 ± 12.2 ng/mL (p < 0.001) and reduced 24-h ambulatory BP vs placebo by **-6.2 mmHg SBP (95% CI -11.2 to -1.1; p < 0.001)** and **-4.2 mmHg DBP (95% CI -8.8 to -0.3; p < 0.001)**; in the <30 ng/mL subgroup (n = 113), BP fell by **7.1/5.7 mmHg** (p < 0.001), with similar tolerability. The abstract does not specify whether the 30 mg tablet used osmotic GITS technology, limiting direct extrapolation.
- **Acute preeclampsia RCT (PMID 29225576, Shi et al., 2017):** Double-blind RCT (n = 683 primigravid women, severe-feature preeclampsia) testing oral nifedipine + vitamin D vs placebo. The combination shortened time to BP control (**41.8 ± 18.3 vs 61.1 ± 15.9 min**) and lengthened time before recurrent hypertensive crisis (p = 0.013), lowering minimum doses needed while reducing TNF-α and increasing IL-10, with similar adverse events. As an acute obstetric protocol, this does not generalize directly to chronic GITS therapy.
- **Overall counterweight meta-analysis (PMID 25775274, Beveridge et al., 2015):** Systematic review of 46 RCTs (n = 4,541; IPD from 27 RCTs, n = 3,092) showed **no overall BP effect**: trial-level SBP **0.0 mmHg (95% CI -0.8 to 0.8; p = 0.97)** and DBP **-0.1 mmHg (95% CI -0.6 to 0.5; p = 0.84)**. Vitamin D3 is therefore not an established general antihypertensive synergy.

#### 2. Pharmacokinetic Mechanism (Bidirectional CYP3A4 / VDR Axis)
- **No direct GITS PK study:** No published human PK trial tested nifedipine GITS exposure with cholecalciferol. Fat-soluble, non-cationic cholecalciferol is not expected to chelate nifedipine or disrupt the osmotic GITS matrix.
- **Potential CYP3A4 induction via VDR (probe evidence):** Oral nifedipine undergoes extensive intestinal and hepatic CYP3A4 first-pass metabolism. Active 1α,25-dihydroxyvitamin D3 binds the vitamin D receptor (VDR) and transcriptionally upregulates intestinal CYP3A4. Thirumaran et al. (2012, PMID 22484315) linked VDR polymorphisms (*BsmI* rs1544410, *Cdx2*, *GATA*) and seasonal duodenal CYP3A4 mRNA variation (April–September > October–March) to oral midazolam exposure. In a 2-phase human PK study (Tuey et al., 2022, PMID 35678297; 25(OH)D <30 ng/mL), daily cholecalciferol repletion (up to 16 weeks) increased oral midazolam clearance in all **5 healthy controls (median +10.5 L/h, IQR 0.62–16.7 L/h)**, with no change in **14 CKD patients**. Though far weaker than strong CYP3A4 inducers (e.g., rifampin), a modest drop in nifedipine exposure upon deficiency correction cannot be excluded without direct PK testing.
- **Reverse axis:** CYP3A4 mediates inducible 4β-hydroxylation of 25(OH)D3 (Wang et al., 2012, PMID 22205755; shown with rifampin). Nifedipine is not a strong CYP3A4 inducer; chronic nifedipine (mean 40 mg/day, 3 years, n = 11 vs 11 controls) did not alter 25(OH)D, PTH, or BMD (Albers et al., 1991, PMID 2054235).

#### 3. Safety & Calcium Homeostasis Caveats
Nifedipine blocks L-type calcium influx **without altering serum calcium concentration**. It does not prevent hypercalcemia from excess vitamin D3, CKD, granulomatous disease, or **combined calcium + vitamin D** supplements—excess systemic calcium carries independent cardiovascular risks and can complicate BP control.

#### 4. Physician/Pharmacist Discussion Framing
All prescribing, dosing, and monitoring decisions for nifedipine (GITS) and OTC vitamin D3 belong strictly to the physician or pharmacist, including disclosing combined calcium + vitamin D products, CKD/hypercalcemia history, and assessing whether BP, 25(OH)D, or serum calcium checks are needed when starting or changing supplementation.

```json
{
  "id": "vitamin_d3_plus_nifedipine_gits",
  "pair_a": "Vitamin D3",
  "pair_b": "Nifedipine (GITS)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Nifédipine (GITS)",
  "name_en": "Vitamin D3 + Nifedipine (GITS)",
  "subtitle_fr": "Pas de contre-indication directe, mais possible modulation bidirectionnelle (tension, CYP3A4 et calcémie) à suivre avec le médecin ou le pharmacien.",
  "subtitle_en": "No direct contraindication, but potential bidirectional modulation (blood pressure, CYP3A4, and serum calcium) warranting physician or pharmacist review.",
  "verdict_fr": "Prudence modérée (niveau 2/4), sans contre-indication. Aucune interaction médicamenteuse majeure n'est signalée dans les notices officielles de la nifédipine pour la vitamine D3 seule. Cependant, les données humaines suggèrent deux effets potentiels opposés et incertains : un signal d'abaissement tensionnel additionnel chez des patients carencés en vitamine D, mais aussi une possible induction du CYP3A4 via le récepteur VDR susceptible d'accélérer légèrement la clairance de la nifédipine orale. Par ailleurs, un excès de vitamine D3 ou l'ajout de calcium peut perturber la calcémie, que la nifédipine ne corrige pas. Toute association ou modification de dose doit être discutée avec le médecin ou le pharmacien.",
  "verdict_en": "Moderate caution (severity 2/4), with no contraindication. Official nifedipine prescribing information does not flag a major direct interaction with vitamin D3 alone. However, human data indicate two modest, potentially opposing signals: additional blood pressure lowering in vitamin D-insufficient patients in small trials, alongside possible VDR-mediated CYP3A4 upregulation that could slightly increase oral nifedipine clearance. In addition, excessive vitamin D3 intake or co-formulated calcium can elevate serum calcium, which nifedipine does not counteract. Any co-use or dose change should be discussed with the prescribing physician or pharmacist.",
  "mechanism_fr": "Aucune chélation digestive ni interférence physique directe n'est attendue entre le cholécalciférol (liposoluble, non cationique) et le comprimé osmotique GITS de nifédipine. En pharmacocinétique, la nifédipine orale subit un important métabolisme de premier passage intestinal et hépatique par le CYP3A4. Or, la 1α,25-dihydroxyvitamine D3 active le récepteur VDR et peut induire la transcription intestinale du CYP3A4 (démontré chez l'humain avec la sonde midazolam), créant un risque théorique de baisse modérée de l'exposition à la nifédipine lors de la correction d'une carence. En sens inverse, le CYP3A4 participe au catabolisme en 4β,25(OH)2D3, mais la nifédipine n'est pas un inducteur fort. En pharmacodynamie, la réplétion en vitamine D pourrait moduler le tonus vasculaire et l'inflammation, mais les doses excessives augmentent l'absorption calcique, sans tampon par l'inhibiteur calcique.",
  "mechanism_en": "No luminal chelation or direct physical interference is expected between fat-soluble, non-cationic cholecalciferol and the osmotic GITS nifedipine matrix. Pharmacokinetically, oral nifedipine undergoes extensive intestinal and hepatic CYP3A4 first-pass metabolism. Active 1α,25-dihydroxyvitamin D3 binds the vitamin D receptor (VDR) and transcriptionally upregulates intestinal CYP3A4 (shown in humans using the probe substrate midazolam), creating a theoretical risk of modestly lower nifedipine exposure when correcting deficiency. Conversely, CYP3A4 mediates 4β-hydroxylation catabolism of 25(OH)D3, though nifedipine itself is not a strong inducer. Pharmacodynamically, vitamin D repletion may mildly modulate vascular tone and inflammatory signaling, whereas excess vitamin D3 or added calcium raises systemic calcium absorption without buffering by L-type channel blockade.",
  "clinical_evidence_fr": "Aucun essai PK dédié n'a testé la vitamine D3 spécifiquement avec la nifédipine GITS. Dans un essai randomisé en double aveugle (Chen et al., 2014, n=126, hypertension grades I–II sous nifédipine 30 mg/j), l'ajout de vitamine D (2 000 UI/j, 6 mois) a réduit la PA ambulatoire des 24 h de −6,2/−4,2 mmHg vs placebo (p<0,001 ; −7,1/−5,7 mmHg si 25(OH)D <30 ng/mL, n=113), avec une tolérance comparable. Dans la prééclampsie sévère (Shi et al., 2017, n=683), la vitamine D ajoutée à la nifédipine orale a raccourci le délai de contrôle tensionnel (41,8 vs 61,1 min) et prolongé le délai avant nouvelle crise (p=0,013). Toutefois, la méta-analyse de Beveridge et al. (2015, 46 essais, n=4 541) est nulle (0,0/−0,1 mmHg). Sur le plan PK, la réplétion en cholécalciférol a accru la clairance du midazolam chez 5 témoins (+10,5 L/h) mais pas dans la MRC (n=14 ; Tuey et al., 2022).",
  "clinical_evidence_en": "No dedicated PK trial tested vitamin D3 with nifedipine GITS. In a double-blind RCT (Chen et al., 2014, n=126, grades I–II hypertension on nifedipine 30 mg/day), add-on vitamin D (2,000 IU/day, 6 mo) reduced 24-h ambulatory BP by −6.2/−4.2 mmHg vs placebo (p<0.001; −7.1/−5.7 mmHg if 25(OH)D <30 ng/mL, n=113) with similar tolerability. In severe preeclampsia (Shi et al., 2017, n=683), add-on vitamin D with oral nifedipine shortened time to BP control (41.8 vs 61.1 min) and prolonged time to next crisis (p=0.013). Yet the IPD meta-analysis by Beveridge et al. (2015, 46 RCTs, n=4,541) found no overall BP effect (0.0/−0.1 mmHg). In PK probe data, cholecalciferol repletion raised oral midazolam clearance in all 5 controls (median +10.5 L/h) but not in CKD (n=14; Tuey et al., 2022). Chronic nifedipine did not alter 25(OH)D in men (Albers et al., 1991, n=22).",
  "guidance_fr": "Ne pas initier, arrêter ni ajuster la nifédipine (GITS) ou la vitamine D3 sur la base de cette fiche : tout choix thérapeutique ou dosage relève exclusivement d'une discussion avec le médecin prescripteur ou le pharmacien. Signaler toute supplémentation OTC en vitamine D3 — et en particulier les formules combinées calcium + vitamine D — ainsi que les antécédents d'insuffisance rénale ou d'hypercalcémie. Le médecin ou le pharmacien pourra évaluer l'opportunité d'un suivi de la pression artérielle (hypotension additive possible ou variation d'efficacité en cas de réplétion), de la 25(OH)D et de la calcémie, notamment lors d'un démarrage ou d'un changement de dose. Consulter rapidement en cas d'étourdissements, de céphalées inhabituelles, de faiblesse, de nausées ou de palpitations.",
  "guidance_en": "Do not start, stop, or adjust nifedipine (GITS) or vitamin D3 based on this entry; all treatment and dosing decisions must be discussed strictly with the prescribing physician or pharmacist. Disclose any OTC vitamin D3 supplement—especially combined calcium plus vitamin D products—as well as any history of chronic kidney disease or hypercalcemia. The clinician or pharmacist can decide whether blood pressure monitoring (for potential additive lowering or shifts in control during repletion), 25(OH)D testing, or serum calcium checks are appropriate, particularly when initiating or changing supplementation. Seek medical evaluation promptly for dizziness, faintness, unusual headache, weakness, nausea, or palpitations.",
  "pmids": [
    "24942709",
    "29225576",
    "25775274",
    "35678297",
    "22484315",
    "22205755",
    "2054235"
  ],
  "refs": [
    {
      "label": "Chen et al. 2014 — Atherosclerosis RCT (Vitamin D + Nifedipine, n=126)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24942709/"
    },
    {
      "label": "Shi et al. 2017 — Front Pharmacol RCT (Nifedipine + Vitamin D, Preeclampsia, n=683)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29225576/"
    },
    {
      "label": "Beveridge et al. 2015 — JAMA Intern Med IPD Meta-analysis (46 RCTs, n=4,541)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "Tuey et al. 2022 — J Clin Pharmacol (Cholecalciferol & Oral Midazolam PK)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35678297/"
    },
    {
      "label": "Thirumaran et al. 2012 — Biochem Pharmacol (VDR & Intestinal CYP3A4)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22484315/"
    },
    {
      "label": "Wang et al. 2012 — Mol Pharmacol (CYP3A4-Dependent 25OHD3 Catabolism)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22205755/"
    }
  ]
}
```