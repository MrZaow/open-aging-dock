<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_empagliflozin_sglt2_inhibitor | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Classification: NEUTRAL (Severity 1/4)

Human clinical pharmacology evidence shows **no expected pharmacokinetic interaction** between **vitamin D3 (cholecalciferol)** and **empagliflozin** (an SGLT2 inhibitor) and **no established clinical adverse event signal** with coadministration. However, SGLT2 inhibition transiently perturbs the **phosphate–FGF23–PTH–1,25-dihydroxyvitamin D axis**, warranting clinical context in diabetic chronic kidney disease (CKD) or high-dose vitamin D3/calcium use. All supplementation and monitoring decisions for Rx therapy require **physician or pharmacist discussion**.

### 1. Pharmacokinetic Profile (CYP / UGT)
- Per FDA prescribing information (DailyMed, *JARDIANCE*), empagliflozin is metabolized mainly via glucuronidation (**UGT2B7, UGT1A3, UGT1A8, UGT1A9**), with minimal CYP450 involvement.
- Empagliflozin does **not** inhibit, inactivate, or induce major CYP450 isoforms, nor inhibit **UGT1A1, UGT1A3, UGT1A8, UGT1A9, or UGT2B7**.
- No human PK coadministration study has assessed mutual AUC/Cmax changes; metabolic interference with cholecalciferol is unlikely.

### 2. Pharmacodynamic & Mineral-Bone Axis Interplay
- **Mechanism**: SGLT2 inhibition increases proximal tubular sodium availability, transiently enhancing sodium-coupled phosphate reabsorption. Rising phosphate stimulates **FGF23**, which suppresses renal **1,25-dihydroxyvitamin D (calcitriol)** synthesis and drives compensatory **PTH** elevation (Cianciolo et al., 2019, PMID 31768494).
- **Empagliflozin RCT (Rau et al., 2022, PMID 35242892)**: Double-blind trial in type 2 diabetes (n=42; 10 mg vs placebo). At day 3, empagliflozin increased phosphate (1.10 ± 0.21 to 1.25 ± 0.23 mmol/L, p=0.036), PTH (57.40 ± 30.49 to 70.23 ± 39.25 pg/mL, p=0.025), and FGF23 (77.92 ± 24.31 to 109.18 ± 58.20 pg/mL, p=0.001), while lowering 1,25-dihydroxyvitamin D (p<0.001). **All markers normalized by 3 months**, with **serum calcium, β-CTX, and osteocalcin unchanged**. *(Abstract note: day-3 1,25(OH)2D carries an apparent unit typo, "mg/L" instead of "ng/L", so only the statistically significant decline is cited.)*
- **Stage 3 CKD subgroup (Masajtis-Zagajewska et al., 2021, PMID 34946298)**: After 7 days of empagliflozin 10 mg (n=42), phosphate, PTH, and FGF23 rose significantly in **diabetic kidney disease (n=18)** but **not** non-diabetic CKD (n=24).
- **Class consistency**: Crossover RCTs confirm acute shifts with **canagliflozin** 300 mg/d × 5 days in healthy adults (Blau et al., 2018, NCT02404870, PMID 29669938: phosphate +16%, FGF23 +20%, PTH +25%, 1,25(OH)2D −10%) and **dapagliflozin** 10 mg/d × 6 weeks in early DKD (de Jong et al., 2019, PMID 30559106: phosphate +9%, PTH +16%, FGF23 +19%, 1,25(OH)2D −12% [p=0.12]; **calcium and 25(OH)D unaffected**).

### 3. Clinical Outcomes, Fractures & Synergy Appraisal
- **Vitamin D3 levels**: Adding empagliflozin 10 mg/d to metformin in T2DM with MAFLD (Pahlavan et al., 2025, PMID 40851544, n=74 completers, 12 weeks) produced no statistically significant change in vitamin D3.
- **Fracture risk**: A 117-RCT network meta-analysis (n=221,364; Zhang et al., 2021, PMID 34721294) found no statistically significant excess fracture risk for empagliflozin vs placebo.
- **Why not SYNERGY**: Open-label Mehta et al. (2021, PMID 35004028, n=150, *Cureus*, 6 months) reported greater HbA1c (−17.4%) and neuropathy symptom reductions with empagliflozin + vitamin D in patients deficient at baseline (19 ± 5 ng/mL). Because the abstract omits dosing, blinding, and a vitamin-D-only arm, it does not establish true pharmacological synergy beyond deficiency correction. Preclinical animal vascular calcification studies (including vitamin D3 overdose models) were excluded from human clinical claims.

### 4. Clinical Guidance (Physician / Pharmacist Discussion)
- Do not adjust empagliflozin or start high-dose vitamin D3 independently.
- Clinician monitoring of **calcium, phosphate, PTH, 25(OH)D, and eGFR** may be appropriate in CKD, hyperparathyroidism, nephrolithiasis, bone fragility, or concurrent calcium/high-dose vitamin D3 use.
- Interpret mineral-bone labs cautiously shortly after starting empagliflozin given transient early axis shifts.

```json
{
  "id": "vitamin_d3_plus_empagliflozin_sglt2_inhibitor",
  "pair_a": "Vitamin D3",
  "pair_b": "Empagliflozin (SGLT2 Inhibitor)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Empagliflozine (iSGLT2)",
  "name_en": "Vitamin D3 + Empagliflozin (SGLT2 Inhibitor)",
  "subtitle_fr": "Aucune interaction pharmacocinétique CYP/UGT attendue ; ajustements transitoires de l'axe phosphate–FGF23–PTH–1,25(OH)2D à discuter avec le médecin en cas de MRC ou fortes doses.",
  "subtitle_en": "No CYP/UGT pharmacokinetic interaction expected; transient phosphate–FGF23–PTH–1,25(OH)2D axis shifts warrant clinician discussion in CKD or high-dose use.",
  "verdict_fr": "Interaction cliniquement neutre (sévérité 1/4) dans les données humaines actuelles. Aucune interaction pharmacocinétique CYP450 ou UGT n'est attendue entre le cholécalciférol et l'empagliflozine. Les essais contrôlés montrent une activation transitoire de l'axe phosphate–FGF23–PTH et une baisse précoce de la 1,25-dihydroxyvitamine D active, mais ces paramètres se normalisent vers 3 mois sans modification de la calcémie ni de la 25(OH)D. Les preuves cliniques restent insuffisantes pour conclure à une synergie pharmacologique établie. Par prudence, toute supplémentation (surtout à forte dose, avec calcium ou en cas de maladie rénale chronique) doit être validée avec le médecin ou le pharmacien.",
  "verdict_en": "Clinically neutral combination (severity 1/4) based on current human evidence. No CYP450 or UGT pharmacokinetic interaction is expected between cholecalciferol and empagliflozin. Randomized trials document a transient rise in serum phosphate, FGF23, and PTH with an early dip in active 1,25-dihydroxyvitamin D, yet these markers return toward baseline by 3 months without altering serum calcium or 25(OH)D. Human evidence is insufficient to claim true pharmacological synergy. As a precaution, any concurrent supplementation—especially high-dose vitamin D3, added calcium, or use in chronic kidney disease—should be discussed with a physician or pharmacist.",
  "mechanism_fr": "Sur le plan pharmacocinétique, selon la monographie FDA (DailyMed), l'empagliflozine est principalement métabolisée par glucuronoconjugaison (UGT2B7, UGT1A3, UGT1A8, UGT1A9) et n'inhibe ni n'induit les isoformes majeures du CYP450 ni les UGT1A1, 1A3, 1A8, 1A9 et 2B7 ; aucune interférence directe avec la vitamine D3 n'est donc anticipée. Sur le plan pharmacodynamique, l'inhibition du SGLT2 augmente la disponibilité sodique tubulaire proximale, favorisant la réabsorption du phosphate. La hausse précoce de la phosphatémie stimule le FGF23, qui freine transitoirement la synthèse rénale de 1,25-dihydroxyvitamine D active et entraîne une élévation réactionnelle de la PTH, tandis que la calcémie et le stock de 25(OH)D restent généralement stables.",
  "mechanism_en": "Pharmacokinetically, FDA prescribing information (DailyMed) notes empagliflozin is primarily cleared via glucuronidation (UGT2B7, UGT1A3, UGT1A8, UGT1A9) and does not inhibit or induce major CYP450 isoforms or inhibit UGT1A1, 1A3, 1A8, 1A9, or 2B7; direct metabolic interference with vitamin D3 is therefore unlikely. Pharmacodynamically, SGLT2 inhibition increases proximal tubular sodium availability, transiently enhancing sodium-coupled phosphate reabsorption. The resulting early rise in serum phosphate stimulates FGF23, which suppresses renal 1,25-dihydroxyvitamin D synthesis and triggers a compensatory PTH elevation, while serum calcium and 25(OH)D typically remain unchanged.",
  "clinical_evidence_fr": "Aucun essai pharmacocinétique humain direct n'a évalué une modification d'exposition. Dans un ECR en double aveugle (Rau, 2022, n=42, DT2), l'empagliflozine 10 mg a haussé à J3 le phosphate (+0,15 mmol/L, p=0,036), la PTH (p=0,025) et le FGF23 (p=0,001) et abaissé la 1,25(OH)2D (p<0,001) ; tout s'est normalisé à 3 mois, sans effet sur la calcémie, β-CTX ni l'ostéocalcine. Dans la MRC stade 3 (n=42, 7 j), ces hausses n'ont touché que le groupe néphropathie diabétique (Masajtis-Zagajewska, 2021). Les essais canagliflozine (Blau, 2018) et dapagliflozine (de Jong, 2019) confirment ce profil transitoire sans baisse de 25(OH)D. Une méta-analyse (117 ECR, n=221 364 ; Zhang, 2021) ne trouve pas de surrisque fracturaire significatif. L'essai ouvert Mehta (2021, n=150, Cureus) sans bras vitamine D seule ni dose précisée ne prouve pas une synergie. Pahlavan (2025, n=74) ne note aucune variation significative de la vitamine D3 à 12 semaines.",
  "clinical_evidence_en": "No direct human PK coadministration study has tested altered systemic exposure. In a double-blind T2D RCT (Rau, 2022, n=42), empagliflozin 10 mg raised serum phosphate (p=0.036), PTH (p=0.025), and FGF23 (p=0.001) and lowered 1,25(OH)2D (p<0.001) at day 3; all normalized by 3 months with no change in calcium, β-CTX, or osteocalcin. In stage 3 CKD (n=42, 7 days), these shifts occurred in diabetic kidney disease but not non-diabetic CKD (Masajtis-Zagajewska, 2021). Class RCTs with canagliflozin (Blau, 2018) and dapagliflozin (de Jong, 2019) echo this pattern, with calcium and 25(OH)D unchanged. A 117-RCT network meta-analysis (n=221,364; Zhang, 2021) found no significant fracture excess for empagliflozin. Open-label Mehta (2021, n=150, Cureus) lacked a vitamin D-only arm and dose details, leaving synergy unproven. Pahlavan (2025, n=74) showed no significant vitamin D3 change at 12 weeks.",
  "guidance_fr": "Ne modifiez jamais votre traitement par empagliflozine ni votre supplémentation de votre propre initiative. Discutez de toute association avec votre médecin prescripteur ou votre pharmacien, particulièrement en cas de maladie rénale chronique, d'antécédent de lithiase rénale ou d'hyperparathyroïdie, de prise concomitante de calcium ou de vitamine D3 à forte dose, ou de fragilité osseuse. Le cas échéant, le clinicien pourra juger utile de contrôler la calcémie, la phosphatémie, la PTH, la 25(OH)D et la fonction rénale (DFGe), et d'interpréter un bilan phosphocalcique avec recul si l'empagliflozine vient d'être initiée. Signalez rapidement tout symptôme inhabituel évoquant un déséquilibre métabolique (soif excessive, nausées, fatigue marquée, confusion ou crampes).",
  "guidance_en": "Never start, stop, or adjust empagliflozin or prescription therapy on your own. Review any vitamin D3 supplementation with your prescribing physician or pharmacist, especially if you have chronic kidney disease, hyperparathyroidism, a history of kidney stones, bone fragility, or take concomitant calcium or high-dose vitamin D3. Your clinician can determine whether monitoring serum calcium, phosphate, PTH, 25(OH)D, or renal function (eGFR) is warranted and account for transient hormonal shifts shortly after initiating empagliflozin. Promptly report unusual symptoms suggestive of mineral or metabolic disturbance (persistent nausea, excessive thirst, marked fatigue, confusion, or muscle weakness).",
  "pmids": [
    "35242892",
    "34946298",
    "29669938",
    "30559106",
    "35004028",
    "40851544",
    "31768494",
    "34721294"
  ],
  "refs": [
    {
      "label": "FDA DailyMed — JARDIANCE (empagliflozin) prescribing information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=faf3dd6a-9cd0-39c2-0d2e-232cb3f67565"
    },
    {
      "label": "Rau et al. (2022) Bone Rep — Empagliflozin Ca/Pi/FGF23/1,25(OH)2D RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35242892/"
    },
    {
      "label": "Masajtis-Zagajewska et al. (2021) Medicina — Empagliflozin CKD3 mineral markers",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34946298/"
    },
    {
      "label": "Blau et al. (2018) JCI Insight — Canagliflozin FGF23/1,25(OH)2D/PTH trial",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29669938/"
    },
    {
      "label": "de Jong et al. (2019) CJASN — Dapagliflozin phosphate homeostasis RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30559106/"
    },
    {
      "label": "Mehta et al. (2021) Cureus — Empagliflozin + vitamin D neuropathy trial",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35004028/"
    }
  ]
}
```