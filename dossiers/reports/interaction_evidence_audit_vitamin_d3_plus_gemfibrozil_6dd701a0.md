<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_gemfibrozil | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Gemfibrozil (OTC×Rx)

### 1. Verdict & Severity
- **Classification**: `NEUTRAL` — **Severity `1/4`**
- No clinically significant pharmacokinetic (PK) or pharmacodynamic (PD) drug interaction between cholecalciferol (vitamin D3) and gemfibrozil is established in humans, and official DailyMed FDA gemfibrozil labeling does not list vitamin D3 among gemfibrozil's major interactions or contraindications. Conversely, no human randomized controlled trial (RCT) demonstrates synergistic lipid-lowering or cardiovascular efficacy from combining the two.

### 2. Pharmacokinetic Evaluation
- **Gemfibrozil perpetrator profile**: In vivo, gemfibrozil—primarily via its acyl-glucuronide metabolite *gemfibrozil 1-O-beta-glucuronide*—acts as a strong, fairly selective mechanism-based inhibitor of **CYP2C8**, with clinically relevant inhibition of hepatic uptake transporter **OATP1B1** and renal transporter **OAT3**, and lacks significant inhibition of other major CYP enzymes in vivo (Tornio 2017, PMID 27548563). Kinetic modeling also highlights modest non-specific competitive inhibition of drug distribution to **UGT** enzymes alongside potent CYP2C8 inhibition (Iga 2024, PMID 37921907).
- **Vitamin D3 metabolic pathways**: Cholecalciferol is hydroxylated to 25(OH)D3 mainly by **CYP2R1**, activated to 1,25(OH)2D3 by **CYP27B1**, and catabolized by **CYP24A1** (Bikle 2014, PMID 24529992). Secondary Phase II glucuronidation of 25(OH)D3 is catalyzed primarily by hepatic **UGT1A4** and **UGT1A3** (Wang 2014, PMID 24641623).
- **Vitamin D3 perpetrator check**: An older *in vitro* study reported inhibition of recombinant **CYP2C8**, CYP1A1, and CYP2C19 by cholecalciferol, yet this inhibition of CYP2C8-dependent taxol 6alpha-hydroxylation was **not** reproduced in human liver microsomes (Yamazaki 1999, PMID 10219964) and has no clinical DDI correlate.
- **Absorption & transport**: Unlike bile acid sequestrants or lipophilic fat-absorption blockers, gemfibrozil is a PPAR-alpha agonist fibrate and does not chelate bile acids or impair intestinal micellar absorption of vitamin D3.

### 3. Pharmacodynamic & Indirect Clinical Context
- **Direct human data**: Targeted PubMed searches identified **no** dedicated human PK interaction trials, RCTs, or published case reports evaluating vitamin D3 co-administration with gemfibrozil. Reviews of lipid-lowering drug interactions focus on statins, repaglinide, and coumarin anticoagulants such as warfarin (Neuvonen 2006, PMID 17178259).
- **Fibrate class context (indirect)**: In a 3-month RCT of 60 patients with mixed dyslipidemia, serum 25(OH)D rose similarly with rosuvastatin 10 mg plus fenofibrate 200 mg (+64%) and high-dose rosuvastatin 40 mg monotherapy (+53%) (Makariou 2012, PMID 22431864). Because that trial evaluated fenofibrate + rosuvastatin rather than gemfibrozil + cholecalciferol, it provides indirect class context only, not direct proof for this exact pair.
- **Musculoskeletal nuance**: Established vitamin D drug interactions primarily involve CYP3A4 inducers or agents impairing intestinal fat absorption (Kupisz-Urbańska 2021, PMID 33920130). In older or polypharmacy adults, hypovitaminosis D independently contributes to myalgia and muscle weakness, which can confound the clinical assessment of fibrate- or statin-associated muscle symptoms.

### 4. Clinical Discussion Framing (Rx Safety)
Because gemfibrozil is a prescription fibrate with a major CYP2C8/OATP1B1 interaction profile, adding or continuing OTC vitamin D3 should be discussed with the prescribing physician or pharmacist rather than self-adjusted. Particular attention is warranted to co-medications (especially statins, repaglinide, or warfarin), renal status, calcium balance, and any unexplained muscle symptoms requiring prompt medical evaluation.

### 5. Evidence Gaps
- No dedicated human DDI study specifically measures gemfibrozil's effect on cholecalciferol or 25(OH)D3 PK or UGT1A3/UGT1A4 glucuronidation in vivo.
- Theoretical nuclear-receptor crosstalk between PPAR-alpha and VDR/RXR remains mechanistic and unconfirmed as a clinical interaction.

```json
{
  "id": "vitamin_d3_plus_gemfibrozil",
  "pair_a": "Vitamin D3",
  "pair_b": "Gemfibrozil",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Gemfibrozil",
  "name_en": "Vitamin D3 + Gemfibrozil",
  "subtitle_fr": "Aucune interaction clinique démontrée ; voies métaboliques distinctes (CYP2C8/OATP1B1 vs CYP2R1/CYP27B1/CYP24A1).",
  "subtitle_en": "No established clinical interaction; distinct metabolic pathways (CYP2C8/OATP1B1 vs CYP2R1/CYP27B1/CYP24A1).",
  "verdict_fr": "Neutre (sévérité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique cliniquement significative n'est établie chez l'humain entre la vitamine D3 (cholécalciférol) et le gemfibrozil. À l'inverse, aucune synergie thérapeutique lipidique n'est démontrée. Leur association ne figure pas parmi les contre-indications ou interactions majeures du gemfibrozil, mais tout ajout doit être validé avec le médecin ou le pharmacien dans le contexte du traitement global.",
  "verdict_en": "Neutral (severity 1/4): no clinically significant pharmacokinetic or pharmacodynamic interaction is established in humans between vitamin D3 (cholecalciferol) and gemfibrozil. Conversely, no synergistic lipid-lowering efficacy has been demonstrated. This pairing is not listed among gemfibrozil's major interactions or contraindications, though any supplement added to a prescription regimen should be reviewed with a physician or pharmacist.",
  "mechanism_fr": "Le gemfibrozil (via son métabolite 1-O-bêta-glucuronide) est un inhibiteur puissant et assez sélectif du CYP2C8 in vivo, inhibe OATP1B1 et OAT3, et exerce une inhibition modeste et non spécifique de la distribution vers les UGT, sans inhibition significative des autres CYP in vivo (Tornio 2017 ; Iga 2024). La vitamine D3 est activée par CYP2R1 et CYP27B1, catabolisée par CYP24A1 (Bikle 2014) et conjuguée de façon secondaire par UGT1A4 et UGT1A3 (Wang 2014). Le gemfibrozil ne chélate pas les acides biliaires et ne bloque pas l'absorption des vitamines liposolubles. In vitro, le cholécalciférol inhibait le CYP2C8 recombinant, mais pas dans les microsomes hépatiques humains (Yamazaki 1999).",
  "mechanism_en": "Gemfibrozil (via its 1-O-beta-glucuronide metabolite) is a strong, fairly selective CYP2C8 inhibitor in vivo, inhibits OATP1B1 and OAT3, and exerts modest non-specific inhibition of drug distribution to UGTs, without significant inhibition of other CYPs in vivo (Tornio 2017; Iga 2024). Vitamin D3 is activated by CYP2R1 and CYP27B1, catabolized by CYP24A1 (Bikle 2014), and secondarily glucuronidated via UGT1A4 and UGT1A3 (Wang 2014). Gemfibrozil is not a bile acid sequestrant and does not block fat-soluble vitamin absorption. In vitro, cholecalciferol inhibited recombinant CYP2C8, but not in human liver microsomes (Yamazaki 1999).",
  "clinical_evidence_fr": "Niveau de preuve direct faible : aucun essai clinique humain, aucune étude pharmacocinétique ni aucun cas publié n'a documenté d'interaction directe cliniquement pertinente entre le cholécalciférol et le gemfibrozil. La notice FDA DailyMed et les revues d'interactions des hypolipémiants ciblent surtout les statines, le répaglinide et la warfarine (Neuvonen 2006). Par analogie de classe (sans donnée directe sur le gemfibrozil), un essai randomisé de 3 mois a observé une hausse comparable de 25(OH)D sous rosuvastatine 10 mg + fénofibrate 200 mg (+64 %) et sous rosuvastatine 40 mg (+53 %) (Makariou 2012). Une revue clinique rappelle que les interactions médicamenteuses avérées de la vitamine D concernent plutôt les inducteurs CYP3A4 et les freinateurs d'absorption lipidique (Kupisz-Urbańska 2021).",
  "clinical_evidence_en": "Direct clinical evidence is absent: no human clinical trial, dedicated pharmacokinetic study, or published case report demonstrates a clinically relevant interaction between cholecalciferol and gemfibrozil. Official DailyMed labeling and lipid-lowering interaction reviews focus primarily on statins, repaglinide, and warfarin (Neuvonen 2006). As indirect class context only (not gemfibrozil-specific), a 3-month randomized trial found similar 25(OH)D increases with rosuvastatin 10 mg plus fenofibrate 200 mg (+64%) versus rosuvastatin 40 mg monotherapy (+53%) (Makariou 2012). Established vitamin D drug interactions instead involve CYP3A4 inducers and agents impairing intestinal fat absorption (Kupisz-Urbańska 2021).",
  "guidance_fr": "Le gemfibrozil étant un médicament de prescription, toute supplémentation en vitamine D3 doit être discutée avec le médecin prescripteur ou le pharmacien (sans auto-ajustement de dose). Cette revue est particulièrement utile chez les patients polymédiqués ou recevant aussi une statine, du répaglinide ou de la warfarine, compte tenu du profil d'interaction propre au gemfibrozil. En cas de douleurs musculaires inexpliquées sous fibrate, consulter rapidement afin d'écarter une myopathie médicamenteuse ou une carence en vitamine D documentée. Le médecin pourra évaluer la pertinence d'un suivi de la 25(OH)D et de la calcémie selon le profil rénal et osseux.",
  "guidance_en": "Because gemfibrozil is a prescription fibrate, starting or continuing vitamin D3 should be discussed with the prescribing physician or pharmacist rather than self-adjusting regimens. A full medication review is especially relevant if statins, repaglinide, or warfarin are co-prescribed, given gemfibrozil's own high-risk interaction profile. Any unexplained muscle pain or weakness during fibrate therapy warrants prompt medical evaluation to distinguish drug-associated myopathy from vitamin D deficiency. Clinicians may decide whether monitoring 25(OH)D or serum calcium is appropriate based on renal and bone risk.",
  "pmids": [
    "27548563",
    "37921907",
    "17178259",
    "24529992",
    "24641623",
    "33920130",
    "22431864",
    "10219964"
  ],
  "refs": [
    {
      "label": "DailyMed — Gemfibrozil tablets FDA label",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=fb6c1b70-9f1c-4195-8d64-88fab56c8c63"
    },
    {
      "label": "PubMed 27548563 — Tornio 2017: Gemfibrozil CYP2C8 & transporters",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27548563/"
    },
    {
      "label": "PubMed 37921907 — Iga 2024: UGT–CYP2C8 interplay with gemfibrozil",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37921907/"
    },
    {
      "label": "PubMed 24529992 — Bikle 2014: Vitamin D metabolism & VDR",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24529992/"
    },
    {
      "label": "PubMed 24641623 — Wang 2014: UGT1A4/UGT1A3 & 25(OH)D3",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24641623/"
    },
    {
      "label": "PubMed 22431864 — Makariou 2012: Rosuvastatin + fenofibrate & 25(OH)D",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22431864/"
    }
  ]
}
```