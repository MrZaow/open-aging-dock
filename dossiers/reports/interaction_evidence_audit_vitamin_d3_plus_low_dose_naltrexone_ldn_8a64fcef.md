<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_low_dose_naltrexone_ldn | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Low-Dose Naltrexone (LDN)

**Classification:** `NEUTRAL` | **Severity:** `1/4` (no established drug–supplement interaction; clinical synergy unproven; standard physician/pharmacist oversight required for off-label Rx LDN)

### 1. Pharmacokinetic (PK) Evaluation
- **Naltrexone clearance (non-CYP):** Naltrexone undergoes hepatic cytosolic reduction primarily via **aldo-keto reductase 1C4 (AKR1C4)** to 6β-naltrexol rather than cytochrome P450 oxidation. In 158 human liver cytosol samples (ages 0–79 years), 6β-naltrexol formation spanned >200-fold (0.37–76.5 pmol/mg protein/min), driven partly by *AKR1C4* variants (S145C/L311V), age, and sex (PMID 34728519).
- **Vitamin D3 hepatic gene effects:** In 2D and 3D primary human hepatocyte models, active **1α,25(OH)2D3** strongly induced **CYP3A4** expression and midazolam 1'-hydroxylation via VDR, while producing only **mild changes in AKR1C4 mRNA** and no significant shifts across most other phase I/II enzymes or transporters (PMID 35184385).
- **PK conclusion:** Clinically meaningful PK interference between oral cholecalciferol and LDN is unlikely. Caution around VDR-mediated CYP3A4 induction applies mainly to co-prescribed narrow-index CYP3A4 substrates, recognizing that supraphysiologic 1α,25(OH)2D3 in hepatocyte cultures does not directly equate to routine oral vitamin D3 supplementation. No chelation, GI absorption conflict, or P-gp conflict is documented.

### 2. Pharmacodynamic (PD) Rationale vs. Reality
- **Hypothesized convergence:** Vitamin D signaling via VDR and 1α-hydroxylase in dendritic cells, macrophages, and T/B lymphocytes exhibits anti-inflammatory effects in vitro, though human intervention outcomes remain mixed (PMID 34827621). LDN (commonly compounded at 0.5–6.0 mg/day, off-label) is proposed to transiently block opioid receptors and modulate Toll-like receptor 4 / glial inflammation (PMID 42060160, PMID 40540205).
- **Evidence gap:** Theoretical overlap does **not** establish additive or synergistic efficacy in humans. No negative PD interaction (bleeding, serotonin excess, electrolyte shift, additive hepatotoxicity, or opioid interference from vitamin D3) is identified.

### 3. Human Clinical Evidence Summary
| Study | Design / Population | Intervention | Key Limitation / Result |
| :--- | :--- | :--- | :--- |
| PMID 35761946 (*Oncol Lett*, 2022) | Case series (n = 6), prostate cancer | IMM-101 + vitamin D3 correction + bromelain and/or LDN + standard therapy | PSA reductions, MRI/PET stabilization, few side effects; uncontrolled, multi-agent confounding |
| PMID 31788420 (*Respir Med Case Rep*, 2020) | Case report (n = 1), metastatic mesothelioma | IMM-101 + vitamin D3 + aspirin, bromelain, LDN (later RT & CBD/THC) | CT unchanged at 1 y, progression at 4 y; declined standard care, heavily confounded |
| PMID 25284545 (*Oral Health Dent Manag*, 2014) | Case report (n = 1), adenoid cystic tongue carcinoma | LDN (noted 3–4.5 mg/d class range) + vitamin D3 | Reported remission; single uncontrolled case, authors note lack of large trials |
| PMID 42060160 (*Adv Ther*, 2026) | Narrative review (105 LDN studies; 15 RCTs) | LDN monotherapy (0.5–6.0 mg/d, mostly 4.5 mg/d) | Early uncontrolled positives rarely replicated in RCTs; routine use not supported |
| PMID 40540205 (*Curr Pain Headache Rep*, 2025) | Meta-analysis (7 RCTs), chronic pain | LDN vs placebo / active comparators | Overall pain NS (d = -0.11, p = 0.31); fibromyalgia d = -0.34 (p = 0.0186); AEs IRR = 1.4 (p = 0.0026) vs placebo |

### 4. Safety & Clinical Discussion Points (Physician / Pharmacist Framing)
- **Rx LDN class warnings (FDA naltrexone label):** Contraindicated with opioid analgesics, opioid dependence, acute opioid withdrawal, positive opioid screen/failed naloxone challenge, and acute hepatitis or liver failure. Excessive naltrexone doses carry hepatocellular injury risk; perioperative pain plans must account for opioid blockade even at low doses.
- **Vitamin D3 ceiling:** Adult tolerable upper intake level (UL) is **100 µg/day (4,000 IU/day)** (EFSA 2023; NIH ODS). Higher intakes require physician-monitored serum 25(OH)D and calcium to avoid hypercalcemia.
- **Clinical framing:** Never substitute this pairing for standard oncology, autoimmune, or pain therapies. All LDN decisions belong strictly to the prescribing physician and pharmacist; no personal dosing advice is provided.

```json
{
  "id": "vitamin_d3_plus_low_dose_naltrexone_ldn",
  "pair_a": "Vitamin D3",
  "pair_b": "Low-Dose Naltrexone (LDN)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Naltrexone à faible dose (LDN)",
  "name_en": "Vitamin D3 + Low-Dose Naltrexone (LDN)",
  "subtitle_fr": "Aucune interaction pharmacocinétique majeure documentée ; synergie clinique non démontrée et encadrement médical requis (Rx hors AMM)",
  "subtitle_en": "No major pharmacokinetic interaction documented; clinical synergy unproven and physician oversight required (off-label Rx)",
  "verdict_fr": "Interaction classée NEUTRE (sévérité 1/4) : les données pharmacologiques ne montrent pas d'interaction pharmacocinétique ou toxique majeure entre la vitamine D3 (cholécalciférol, OTC) et la naltrexone à faible dose (LDN, prescription hors AMM). Toutefois, aucune synergie clinique n'est démontrée à ce jour : la littérature humaine directe se limite à trois rapports ou séries de cas oncologiques non contrôlés et fortement confondus. Cette association ne doit pas remplacer un traitement validé et doit toujours être discutée avec un médecin ou un pharmacien, en particulier en raison des précautions propres à la naltrexone (opioïdes, foie) et des limites de sécurité de la vitamine D3.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4): current pharmacology indicates no major pharmacokinetic or overlapping toxicity interaction between vitamin D3 (cholecalciferol, OTC) and low-dose naltrexone (LDN, off-label Rx). However, clinical synergy remains unproven: direct human literature consists only of three uncontrolled, heavily confounded oncology case reports or series. This pairing must never substitute for evidence-based therapy and requires physician or pharmacist discussion, chiefly due to naltrexone class precautions (opioids, liver status) and vitamin D3 safety limits.",
  "mechanism_fr": "Sur le plan pharmacocinétique, le risque d'interférence directe est faible : la naltrexone est surtout métabolisée par l'aldo-céto réductase cytosolique AKR1C4 en 6β-naltrexol (variabilité interindividuelle >200 fois selon la génétique et l'âge ; PMID 34728519), et non par les cytochromes P450. In vitro, dans des hépatocytes humains (2D/3D), la forme active 1α,25(OH)2D3 induit fortement le CYP3A4 via le récepteur VDR mais n'entraîne que des variations mineures de l'ARNm d'AKR1C4 et peu d'effets sur les autres enzymes de phase I/II (PMID 35184385). L'induction du CYP3A4 concerne surtout les comédicaments substrats du CYP3A4 plutôt que la LDN. Sur le plan pharmacodynamique, une complémentarité immunomodulatrice (VDR des cellules immunitaires et blocage transitoire opioïde/TLR4) est théorisée, sans validation clinique directe (PMID 34827621).",
  "mechanism_en": "Pharmacokinetically, direct interference appears unlikely: naltrexone is cleared primarily by cytosolic aldo-keto reductase AKR1C4 to 6β-naltrexol (>200-fold interindividual variability by genetics and age; PMID 34728519), with minimal cytochrome P450 involvement. In 2D/3D human hepatocyte cultures, active 1α,25(OH)2D3 strongly induces CYP3A4 via the vitamin D receptor (VDR) while causing only mild AKR1C4 mRNA changes and minimal shifts across other phase I/II enzymes or transporters (PMID 35184385). Any CYP3A4 induction concern applies primarily to CYP3A4-substrate comedications rather than LDN. Pharmacodynamically, immunomodulatory convergence (immune-cell VDR signaling alongside transient opioid/TLR4 modulation) is hypothesized but unverified clinically (PMID 34827621).",
  "clinical_evidence_fr": "Aucun ECR, étude comparative ni étude pharmacocinétique n'a évalué vitamine D3 + LDN chez l'humain. Les 3 seuls articles directs PubMed sont des cas oncologiques non contrôlés : 6 cancers de la prostate (IMM-101, vitamine D3, bromélaïne et/ou LDN avec soins standards ; PMID 35761946), 1 mésothéliome métastatique (IMM-101, D3, aspirine, bromélaïne, LDN ; PMID 31788420) et 1 carcinome adénoïde kystique de la langue (LDN + D3 ; PMID 25284545). Pour la LDN seule, une revue 2026 (105 études, 15 ECR ; 0,5–6,0 mg/j) conclut que les bénéfices initiaux sont rarement confirmés en ECR (PMID 42060160). Une méta-analyse de 7 ECR (douleur chronique) est neutre globalement (d=-0,11 ; p=0,31), avec léger gain en fibromyalgie (d=-0,34) et plus d'effets indésirables vs placebo (IRR=1,4 ; PMID 40540205).",
  "clinical_evidence_en": "No RCT, comparative cohort, or PK interaction study has tested vitamin D3 plus LDN in humans. The only 3 direct PubMed hits are uncontrolled oncology reports: 6 prostate cancer cases (IMM-101, vitamin D3, bromelain, and/or LDN with standard care; PMID 35761946), 1 metastatic mesothelioma case (IMM-101, D3, aspirin, bromelain, LDN; PMID 31788420), and 1 adenoid cystic tongue carcinoma case (LDN + D3; PMID 25284545). For LDN alone, a 2026 narrative review (105 studies, 15 RCTs; 0.5–6.0 mg/day) noted early positive findings are rarely replicated in RCTs (PMID 42060160). A 7-RCT chronic pain meta-analysis was overall neutral (d=-0.11, p=0.31), showing modest fibromyalgia benefit (d=-0.34) but higher adverse events vs placebo (IRR=1.4; PMID 40540205).",
  "guidance_fr": "Avant d'associer la vitamine D3 à la LDN, demandez toujours l'avis du médecin prescripteur ou du pharmacien (aucun conseil posologique individuel ne peut être donné ici). Points de vigilance à aborder en consultation : vérifier l'absence de traitement opioïde antalgique, de dépendance opioïde ou de chirurgie programmée (risque d'antagonisme opioïde avec la naltrexone), ainsi que l'absence d'hépatite aiguë ou d'insuffisance hépatique (contre-indications de classe FDA). Si d'autres médicaments métabolisés par le CYP3A4 sont pris, le pharmacien peut réévaluer le risque théorique d'induction par la vitamine D3 active. Pour la vitamine D3, respecter la limite supérieure de sécurité adulte de 100 µg/j (4 000 UI/j ; EFSA 2023 / NIH ODS) sauf suivi médical du 25(OH)D et de la calcémie. Ne jamais substituer cette association à un traitement oncologique ou auto-immun standard.",
  "guidance_en": "Always discuss adding vitamin D3 to LDN with the prescribing physician or pharmacist; this atlas does not provide individualized dosing advice. Key points to review during a clinical consultation include screening for opioid analgesics, opioid dependence, or upcoming surgery (opioid blockade risk with naltrexone), as well as acute hepatitis or liver failure (FDA class contraindications). Pharmacists can also review concurrent CYP3A4-substrate medications for theoretical VDR-mediated induction. For vitamin D3, avoid exceeding the adult tolerable upper intake level of 100 µg/day (4,000 IU/day; EFSA 2023 / NIH ODS) without clinician-supervised 25(OH)D and serum calcium monitoring. Never use this combination to replace standard oncology or autoimmune treatment.",
  "pmids": [
    "35761946",
    "31788420",
    "25284545",
    "34728519",
    "35184385",
    "42060160",
    "40540205",
    "34827621"
  ],
  "refs": [
    {
      "label": "Dalgleish & Liu (2022) Oncol Lett - Prostate cancer case series (IMM-101, Vit D3, LDN)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35761946/"
    },
    {
      "label": "Khan (2014) Oral Health Dent Manag - Tongue carcinoma case report (LDN + Vitamin D3)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25284545/"
    },
    {
      "label": "Stancil & Nolte (2022) Drug Metab Dispos - Naltrexone AKR1C4 metabolism & variability",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34728519/"
    },
    {
      "label": "Pavek & Dusek (2022) Mol Nutr Food Res - 1,25(OH)2D3 hepatocyte CYP3A4 vs AKR1C4",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35184385/"
    },
    {
      "label": "Gouda & Aitcheson (2026) Adv Ther - LDN narrative review (105 studies, 15 RCTs)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42060160/"
    },
    {
      "label": "Hegde & Mishra (2025) Curr Pain Headache Rep - LDN chronic pain RCT meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40540205/"
    }
  ]
}
```