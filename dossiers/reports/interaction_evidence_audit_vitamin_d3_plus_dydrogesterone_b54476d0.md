<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_dydrogesterone | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Interaction Overview: Vitamin D3 + Dydrogesterone

**Classification:** `NEUTRAL` | **Severity:** `1/4` (no clinically established interaction)

Dydrogesterone is a prescription retro-progesterone used in obstetric and gynecological care (e.g., threatened miscarriage, recurrent pregnancy loss, luteal support, postmenopausal HRT). Vitamin D3 (cholecalciferol) is an OTC fat-soluble secosteroid taken for vitamin D sufficiency and bone health. Current human pharmacology and clinical data show **no established clinically relevant interaction**, though dedicated human pharmacokinetic drug–drug interaction (DDI) trials are lacking.

### 1. Pharmacokinetic Analysis (AKR1C & CYP3A4/VDR)
- **Dydrogesterone metabolism (PMID 26796435):** In human liver cytosol (HLC) vs microsomes (HLM), dydrogesterone clearance is markedly higher in cytosol. Its main active metabolite, **20α-dihydrodydrogesterone (20α-DHD)**, is formed exclusively by cytosolic **aldo-keto reductase 1C (AKR1C)**. Microsomal oxidative metabolism via **CYP3A4** is **secondary**, and CYP2C19 plays a minor, clinically negligible role.
- **Vitamin D3 and VDR–CYP3A4 signaling (PMID 22484315):** Active 1α,25-dihydroxyvitamin D3 binds the vitamin D receptor (VDR) and transcriptionally regulates **intestinal CYP3A4**. In humans, VDR polymorphisms and seasonal UV/vitamin D shifts associate with duodenal/jejunal CYP3A4 expression and trends in oral midazolam exposure.
- **Clinical translation:** Despite this theoretical CYP3A4 overlap, vitamin D3 at standard nutritional doses is not classified as a potent CYP3A4 inducer like carbamazepine, phenytoin, rifampicin, or St. John's wort. With cytosolic AKR1C dominating clearance and no human clinical report establishing breakthrough bleeding or treatment failure attributable to vitamin D3, clinical relevance appears low. No chelation or absorption conflict is established.

### 2. Human Clinical Evidence
- **Real-world co-use (PMID 38765536):** Across 817 Indian centers, a retrospective study of 7,287 women (mean age 29.55 ± 4.84 years) prescribed dydrogesterone (chiefly threatened abortion, 46.9%, and recurrent pregnancy loss) found **25.5%** concurrently took **calcium and vitamin D3 supplements** (alongside folic acid 45.1% and iron 30.3%). No interaction warning was noted in the abstract, though PK and formal DDI safety endpoints were not studied.
- **Postmenopausal HRT & 1,25(OH)2D (PMID 7895179):** A 2-year prospective study (n = 23) of 17β-estradiol plus dydrogesterone showed serum 1,25(OH)2D rose from 130.5 pmol/L to 152.7, 170.8, and 155.2 pmol/L at 6, 12, and 24 months (P ≤ 0.005). Estrogen-only and combined estrogen-dydrogesterone phases did not differ significantly, indicating dydrogesterone did not alter estrogen-associated 1,25(OH)2D increases.
- **PMS comparative RCT (PMID 19232611):** A double-blind placebo-controlled trial (n = 180) compared separate arms—dydrogesterone (5 mg twice daily), calcium plus vitamin D, or placebo (cycle days 15–24, 2 cycles). Symptom severity fell similarly with dydrogesterone (4.64%) and calcium plus vitamin D (4.20%) vs placebo (3.42%). Because agents were not co-administered, this trial does **not** prove combination synergy.

### 3. Safety & Medical Framing
No additive bleeding, serotonin, hepatic, renal, or electrolyte toxicity is linked to combining vitamin D3 and dydrogesterone. Independently, excessive unsupervised vitamin D3—especially alongside calcium—carries a risk of **hypercalcemia**. Because dydrogesterone is a prescription hormone commonly used in pregnancy or HRT, patients should **consult their physician or pharmacist** before starting, adjusting, or stopping vitamin D3 or calcium, with serum 25(OH)D monitoring when clinically indicated. No personal dosing advice is given.

### 4. Key Gaps
- No randomized human PK DDI trial has measured plasma dydrogesterone or 20α-DHD AUC/Cmax before and after vitamin D3 supplementation.
- Available human data are observational utilization records, separate-arm comparisons, or estrogen-progestogen HRT studies rather than dedicated vitamin D3 plus dydrogesterone trials.

```json
{
  "id": "vitamin_d3_plus_dydrogesterone",
  "pair_a": "Vitamin D3",
  "pair_b": "Dydrogesterone",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Dydrogestérone",
  "name_en": "Vitamin D3 + Dydrogesterone",
  "subtitle_fr": "Aucune interaction clinique établie ; recoupement théorique mineur via CYP3A4 et usage fréquent en pratique",
  "subtitle_en": "No established clinical interaction; minor theoretical CYP3A4 overlap and frequent real-world co-use",
  "verdict_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique cliniquement significative n'est établie entre la vitamine D3 (cholécalciférol, OTC) et la dydrogestérone (médicament sur ordonnance). Les données cliniques ne montrent pas non plus de synergie démontrée propre à l'association. Leur prise conjointe est très fréquente en pratique obstétricale et gynécologique (25,5 % d'une cohorte de 7 287 patientes), mais en l'absence d'étude dédiée d'interaction pharmacocinétique chez l'humain, toute supplémentation reste à valider avec le médecin ou le pharmacien.",
  "verdict_en": "No clinically significant pharmacokinetic or pharmacodynamic interaction is established between over-the-counter vitamin D3 (cholecalciferol) and prescription dydrogesterone. Clinical data likewise do not establish proven synergy unique to the combination. Concurrent use is common in obstetric and gynecological practice (25.5% of a 7,287-patient cohort), but because dedicated human pharmacokinetic interaction trials are lacking, any supplementation should be confirmed with a physician or pharmacist.",
  "mechanism_fr": "La clairance hépatique de la dydrogestérone repose principalement sur les enzymes cytosoliques AKR1C, qui génèrent son métabolite actif majeur (20α-dihydrodydrogestérone), et seulement secondairement sur le CYP3A4 microsomique (contribution très mineure du CYP2C19). Chez l'humain, le métabolite actif 1α,25(OH)2D3 active le récepteur VDR et module la transcription du CYP3A4 intestinal (variations saisonnières et polymorphismes VDR corrélés à l'exposition du midazolam). Ce recoupement enzymatique reste toutefois théorique et non comparable aux inducteurs puissants du CYP3A4. Aucune interférence d'absorption, de chélation ou de toxicité pharmacodynamique additive (saignement, rein, foie, électrolytes) n'est documentée.",
  "mechanism_en": "Hepatic clearance of dydrogesterone relies predominantly on cytosolic AKR1C enzymes—exclusively generating its major active metabolite (20α-dihydrodydrogesterone)—and only secondarily on microsomal CYP3A4 (with clinically negligible CYP2C19 involvement). In humans, active 1α,25(OH)2D3 binds the vitamin D receptor (VDR) and transcriptionally modulates intestinal CYP3A4 expression (VDR polymorphisms and seasonal UV/vitamin D shifts correlate with midazolam exposure trends). However, this enzymatic overlap remains theoretical and is distinct from potent CYP3A4 inducers. No absorption chelation or additive pharmacodynamic toxicity (bleeding, renal, hepatic, or electrolyte) is documented.",
  "clinical_evidence_fr": "Aucune étude humaine d'interaction pharmacocinétique dédiée n'évalue l'effet de la vitamine D3 sur l'exposition à la dydrogestérone ou au 20α-DHD. Une étude rétrospective multicentrique chez 7 287 femmes traitées par dydrogestérone (menace de fausse couche 46,9 %) rapporte une co-prescription fréquente de calcium et vitamine D3 (25,5 %), sans signal d'interaction signalé dans le résumé, mais sans critère pharmacocinétique. Une étude prospective sur 2 ans (n = 23) sous THM estradiol + dydrogestérone a observé une hausse du 1,25(OH)2D sérique (130,5 à 155,2 pmol/L, p ≤ 0,005), attribuable à l'estrogène sans effet distinct de la dydrogestérone. Un essai randomisé dans le SPM sévère (n = 180) comparait les deux interventions en bras séparés (-4,64 % vs -4,20 % ; placebo -3,42 %) et ne teste pas leur association.",
  "clinical_evidence_en": "No dedicated human pharmacokinetic drug–drug interaction trial has measured dydrogesterone or 20α-DHD exposure during vitamin D3 supplementation. A multicenter retrospective study of 7,287 women receiving dydrogesterone (threatened abortion 46.9%) documented frequent concomitant calcium and vitamin D3 use (25.5%), with no interaction warning reported in the abstract, though PK outcomes were not assessed. A 2-year prospective HRT study (n = 23) on 17β-estradiol plus dydrogesterone showed rising serum 1,25(OH)2D (130.5 to 155.2 pmol/L, P ≤ 0.005), with no significant difference between estrogen-only and combined phases. A double-blind RCT in severe PMS (n = 180) compared separate arms (-4.64% vs -4.20%; placebo -3.42%) rather than co-administration.",
  "guidance_fr": "Cadre strictement informatif : la dydrogestérone est un médicament sur ordonnance. Avant d'ajouter, d'ajuster ou d'interrompre de la vitamine D3 (ou du calcium), discutez-en avec votre médecin ou votre pharmacien, particulièrement en cas de grossesse, de parcours PMA, de traitement hormonal substitutif ou de prise d'autres médicaments agissant sur le CYP3A4. Un excès de vitamine D3 non supervisé expose indépendamment à un risque d'hypercalcémie, surtout associé au calcium ; un dosage sanguin de la 25(OH)D peut être envisagé par le prescripteur selon votre situation. Ne jamais modifier la posologie de la dydrogestérone sans avis médical.",
  "guidance_en": "Informational framing only: dydrogesterone is a prescription medication. Before starting, adjusting, or stopping vitamin D3 (or calcium) supplements, discuss it with your physician or pharmacist—especially during pregnancy, fertility/luteal support, hormone replacement therapy, or concurrent use of CYP3A4-modulating medications. Unsupervised high-dose vitamin D3 independently carries a risk of hypercalcemia, particularly when paired with calcium; clinicians may consider serum 25(OH)D monitoring where appropriate. Never adjust prescription dydrogesterone dosing without medical supervision.",
  "pmids": [
    "38765536",
    "26796435",
    "7895179",
    "19232611",
    "22484315"
  ],
  "refs": [
    {
      "label": "PubMed 38765536 — Dydrogesterone real-world utilization cohort (n=7,287, 25.5% Ca/Vit D3 co-use, 2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38765536/"
    },
    {
      "label": "PubMed 26796435 — Dydrogesterone metabolism by human liver AKR1C and CYP3A4 (Xenobiotica, 2016)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26796435/"
    },
    {
      "label": "PubMed 7895179 — 17β-estradiol + dydrogesterone HRT and serum 1,25(OH)2D (Calcif Tissue Int, 1994)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7895179/"
    },
    {
      "label": "PubMed 19232611 — RCT comparing dydrogesterone vs calcium + vitamin D in PMS (Int J Gynaecol Obstet, 2009)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19232611/"
    },
    {
      "label": "PubMed 22484315 — VDR polymorphisms, seasonal vitamin D, intestinal CYP3A4 & midazolam PK (2012)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22484315/"
    }
  ]
}
```