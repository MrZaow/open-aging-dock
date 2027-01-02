<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_low_dose_mirtazapine | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Verdict: NEUTRAL (Severity 1/4)

A live NCBI PubMed audit and pharmacology review found **no established direct clinical, pharmacokinetic, or pharmacodynamic interaction** between **vitamin D3 (cholecalciferol)** and **low-dose mirtazapine**. Because no human trial has evaluated the two agents in combination, the pairing is classified as **NEUTRAL** (severity `1`) rather than `SYNERGY`, with no contraindication or additive toxicity signal. Standard drug-interaction checks likewise report no significant interaction warning.

### Pharmacokinetic Assessment

- **Mirtazapine as victim/perpetrator:** Mirtazapine undergoes gut-wall and hepatic first-pass metabolism (~50% absolute oral bioavailability), exhibits ~85% nonspecific plasma protein binding, has a 20–40 h elimination half-life, and is metabolized mainly by **CYP2D6 and CYP3A4** (PMID 10885584). In vitro and clinical reviews classify mirtazapine as a weak or negligible inhibitor of CYP isoenzymes, meaning it is unlikely to disrupt vitamin D3 bioactivation (PMID 10885584, 18691982). Food slows the rate slightly without reducing total absorption.
- **CYP2D6 variability and organ clearance:** Population PK modeling in 65 depressed inpatients showed 26% lower mirtazapine clearance in CYP2D6 intermediate versus extensive metabolizers (PMID 15289959). Hepatic or moderate renal impairment lowers oral mirtazapine clearance by ~30%, and severe renal impairment by ~50% (PMID 10885584).
- **Vitamin D3 and CYP3A4 evidence:** In an 8-week randomized trial (n = 44, NCT01497132), oral cholecalciferol (30,000 IU weekly) increased serum 25(OH)D3 from 46 to 85 nmol/L without changing the hepatic CYP3A4 biomarker ratio 4β-hydroxycholesterol:cholesterol versus placebo (difference −0.0010, 95% CI −0.0093 to 0.0072; p = 0.80; PMID 25835492). However, the authors noted that an effect on *intestinal* first-pass metabolism could not be ruled out. Consistent with that nuance, a 2-phase PK study using oral midazolam (2 mg) reported a median clearance rise of +10.5 L/h (IQR 0.62–16.7 L/h) after up to 16 weeks of cholecalciferol repletion in non-CKD controls (n = 5), with no PK change in chronic kidney disease patients (n = 14; PMID 35678297). Whether this small probe effect applies at all to mirtazapine—which relies on multiple metabolic pathways—is unstudied and likely overshadowed by CYP2D6 variability and organ function.

### Pharmacodynamic & Separate Clinical Evidence

- **No overlapping toxicity:** Vitamin D3 does not share mirtazapine's histaminergic (H1) sedation, noradrenergic/serotonergic signaling, or QT/bleeding pathways; no additive CNS depression, serotonin syndrome, or electrolyte hazard is documented.
- **Sleep outcomes (separate, not combined):** Two 2025 placebo-controlled trials assessed low-dose mirtazapine for insomnia. In MIRAGE (n = 60, adults ≥65 y, 7.5 mg for 28 days), mean ISI improved by −6.5 vs −2.9 with placebo (p = 0.003), though 6 vs 1 participants discontinued due to mild adverse events (PMID 40135470). In DREAMING (n = 80, 7.5–15 mg for 16 weeks), ISI improved at week 6 (mean difference −6.0, 95% CI −9.0 to −3.0), but differences were no longer statistically significant from week 12 onward (PMID 39814428). Separately, a systematic review and meta-analysis of vitamin D supplementation (19 studies; 3 RCTs pooled) reported a PSQI reduction of −2.33 points (95% CI −3.09 to −1.57; p < 0.001; I² = 0%; moderate certainty), though effects on sleep quantity and diagnosed disorders remain inconclusive (PMID 35268051). Because no study evaluated co-administration, additive or synergistic sleep benefit remains unproven.

### Clinical Safety Framing (Physician / Pharmacist Discussion Only)

Because mirtazapine is a prescription medication, this evidence audit does **not** constitute personal dosing or treatment advice. Patients considering or taking both agents should review them with their physician or pharmacist, particularly in the presence of chronic kidney or liver disease, a history of hypercalcemia, or concurrent strong CYP3A4/CYP2D6 inducers or inhibitors. Prescribers can also advise whether serum 25(OH)D testing is appropriate before supplementation and periodically reassess the duration, benefit, and fall/sedation tolerability of off-label low-dose mirtazapine for insomnia.

```json
{
  "id": "vitamin_d3_plus_low_dose_mirtazapine",
  "pair_a": "Vitamin D3",
  "pair_b": "Low-Dose Mirtazapine",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Mirtazapine à faible dose",
  "name_en": "Vitamin D3 + Low-Dose Mirtazapine",
  "subtitle_fr": "Aucune interaction clinique directe établie ; voie CYP3A4 intestinale théorique non démontrée pour cette paire",
  "subtitle_en": "No established direct clinical interaction; theoretical intestinal CYP3A4 nuance unproven for this pair",
  "verdict_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique cliniquement significative n'est établie entre la vitamine D3 (cholécalciférol) et la mirtazapine à faible dose. En l'absence d'essai clinique humain testant directement l'association, elle est classée neutre (gravité 1) plutôt que synergique, sans contre-indication ni alerte de toxicité additive connue. Les études de référence ne montrent ni sédation majorée, ni risque sérotoninergique ou électrolytique cumulé. Cette évaluation reste informative : toute association incluant un médicament sur ordonnance doit être validée avec un médecin ou un pharmacien.",
  "verdict_en": "No clinically significant pharmacokinetic or pharmacodynamic interaction is established between vitamin D3 (cholecalciferol) and low-dose mirtazapine. Because no human clinical trial has directly evaluated the combination, it is classified as neutral (severity 1) rather than synergistic, with no known contraindication or additive toxicity signal. Reference studies do not indicate increased sedation, serotonergic burden, or overlapping electrolyte hazards. This audit is informational only: any combination involving a prescription drug should be reviewed with a physician or pharmacist.",
  "mechanism_fr": "La mirtazapine est éliminée principalement par CYP2D6 et CYP3A4 avec un premier passage intestinal et hépatique (~50 % de biodisponibilité), une demi-vie de 20 à 40 h et une inhibition négligeable des CYP (PMID 10885584, 18691982). La vitamine D3 ne modifie pas la liaison protéique ni la résorption digestive de la mirtazapine (la prise alimentaire ralentit légèrement le pic sans réduire l'exposition). Sur le plan enzymatique, un essai randomisé montre que le cholécalciférol n'induit pas substantiellement le CYP3A4 hépatique (ratio 4β-OHC/cholestérol, p = 0,80 ; PMID 25835492). Une modulation mineure du CYP3A4 intestinal lors de la correction d'une carence reste théorique (PMID 35678297) et n'a pas été testée avec la mirtazapine, tandis que le polymorphisme CYP2D6 pèse déjà davantage sur sa clairance (PMID 15289959). Aucun chevauchement pharmacodynamique antagoniste ou toxique n'est décrit.",
  "mechanism_en": "Mirtazapine is cleared mainly via CYP2D6 and CYP3A4 with gut-wall and hepatic first-pass metabolism (~50% bioavailability), a 20–40 h elimination half-life, and weak or negligible CYP inhibition (PMID 10885584, 18691982). Vitamin D3 does not impair mirtazapine absorption or protein binding (food mildly slows the rate without reducing extent of absorption). Enzymatically, a randomized trial found no substantial hepatic CYP3A4 induction by cholecalciferol on the 4β-OHC:cholesterol biomarker (p = 0.80; PMID 25835492). Minor intestinal/first-pass CYP3A4 modulation during deficiency repletion remains theoretical (PMID 35678297) and has never been tested with mirtazapine, whereas CYP2D6 status already drives meaningful clearance variation (PMID 15289959). No antagonistic or toxic pharmacodynamic overlap is established.",
  "clinical_evidence_fr": "Aucun essai contrôlé ni rapport de cas ne teste directement l'association vitamine D3 + mirtazapine à faible dose. Les données reposent sur des études indirectes : (1) pharmacocinétique de la mirtazapine montrant une clairance réduite de 30 à 50 % en cas d'insuffisance hépatique ou rénale et un faible potentiel inhibiteur CYP (PMID 10885584, 18691982) ; (2) CYP3A4 humain sous cholécalciférol : aucun effet hépatique dans un essai (n = 44, p = 0,80 ; PMID 25835492), mais hausse médiane de +10,5 L/h de la clairance du midazolam oral chez 5 témoins sains contre aucun changement en maladie rénale chronique (n = 14 ; PMID 35678297) ; (3) sommeil pris séparément : la mirtazapine 7,5–15 mg améliore transitoirement l'ISI (MIRAGE n = 60, DREAMING n = 80 ; PMID 40135470, 39814428) et la vitamine D abaisse le score PSQI (méta-analyse, −2,33 pts ; PMID 35268051), sans preuve de synergie combinée.",
  "clinical_evidence_en": "No controlled trial or case report directly tests vitamin D3 plus low-dose mirtazapine together. Evidence comes from adjacent human studies: (1) mirtazapine PK studies showing 30–50% lower clearance in hepatic or renal impairment and negligible CYP inhibition (PMID 10885584, 18691982); (2) human CYP3A4 probe studies showing no hepatic induction by cholecalciferol (n = 44, p = 0.80; PMID 25835492), alongside a median +10.5 L/h oral midazolam clearance rise after repletion in 5 non-CKD controls versus no change in CKD patients (n = 14; PMID 35678297); (3) separate sleep outcomes: low-dose mirtazapine (7.5–15 mg in protocols) improved ISI at 4–6 weeks but not ≥12 weeks (MIRAGE n = 60, DREAMING n = 80; PMID 40135470, 39814428), and vitamin D reduced PSQI (meta-analysis, −2.33 pts; PMID 35268051), with no evidence of combined synergy.",
  "guidance_fr": "Discutez systématiquement de cette association avec votre médecin ou pharmacien avant d'initier, d'ajuster ou d'arrêter l'un ou l'autre produit : la mirtazapine est un médicament soumis à prescription et ce bilan ne constitue pas un conseil posologique personnel. Mentionnez toute pathologie hépatique ou rénale chronique (où l'élimination de la mirtazapine peut ralentir), tout antécédent d'hypercalcémie, ainsi que les autres médicaments inducteurs ou inhibiteurs des CYP3A4/CYP2D6. Un dosage sanguin de la 25(OH)D peut être évoqué avec le prescripteur pour objectiver un éventuel déficit avant supplémentation, tout comme la durée prévue d'un traitement hors AMM par mirtazapine à faible dose dans l'insomnie et sa tolérance clinique.",
  "guidance_en": "Discuss this combination with your physician or pharmacist before starting, adjusting, or stopping either product: mirtazapine is a prescription medication and this audit does not provide personal dosing advice. Flag hepatic or chronic kidney disease (which can slow mirtazapine clearance), any history of hypercalcemia, and concurrent CYP3A4/CYP2D6 inducers or inhibitors. Asking the prescriber whether serum 25(OH)D testing is warranted before supplementing, and reviewing the intended duration and tolerability of any off-label low-dose mirtazapine regimen for insomnia, supports safe individualized care.",
  "pmids": [
    "10885584",
    "18691982",
    "15289959",
    "25835492",
    "35678297",
    "40135470",
    "39814428",
    "35268051"
  ],
  "refs": [
    {
      "label": "Clin Pharmacokinet (2000) - Clinical PK of mirtazapine (PMID 10885584)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10885584/"
    },
    {
      "label": "Clin Ther (2008) - PK drug interactions of newer antidepressants (PMID 18691982)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18691982/"
    },
    {
      "label": "PLoS One (2015) - Vitamin D3 and hepatic CYP3A4 biomarker RCT (PMID 25835492)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25835492/"
    },
    {
      "label": "J Clin Pharmacol (2022) - Cholecalciferol and oral midazolam PK (PMID 35678297)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35678297/"
    },
    {
      "label": "Age Ageing (2025) - MIRAGE low-dose mirtazapine insomnia RCT (PMID 40135470)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40135470/"
    },
    {
      "label": "Nutrients (2022) - Vitamin D supplementation and sleep meta-analysis (PMID 35268051)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35268051/"
    }
  ]
}
```