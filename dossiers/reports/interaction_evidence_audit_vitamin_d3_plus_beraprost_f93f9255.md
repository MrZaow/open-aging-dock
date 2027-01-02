<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_beraprost | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Verdict
**NEUTRAL — Severity 1/4.** No published human clinical studies, case reports, or regulatory interaction warnings establish a pharmacokinetic (PK) or pharmacodynamic (PD) interaction between over-the-counter **vitamin D3 (cholecalciferol)** and prescription **beraprost sodium**. Neither harm nor proven clinical synergy can be asserted for the combination itself. Because beraprost is a prescription prostacyclin analogue used for serious vascular conditions (notably pulmonary arterial hypertension [PAH] and chronic arterial occlusive disease in approved markets such as Japan), supplementation decisions and monitoring remain strictly a **physician/pharmacist discussion**.

### Evidence Search & Direct Clinical Data
- **Direct pair query (PubMed):** `beraprost AND ("vitamin D" OR cholecalciferol OR calcitriol OR calcifediol OR ergocalciferol OR alfacalcidol)` returned **0 records**.
- **Beraprost clinical context:** A 12-month double-blind RCT in 116 WHO functional class II/III PAH patients (Barst et al., 2003, PMID 12821234) demonstrated reduced disease progression and improved 6-minute walk distance at 3–6 months (attenuated by 9–12 months), with adverse events reflecting expected prostacyclin effects. Comparative safety review confirms sustained efficacy in PAH has not been demonstrated for oral beraprost (O'Connell et al., 2016, PMID 26748508).
- **Beraprost DDI signal:** A randomized, double-blind crossover trial in 12 healthy male volunteers (Warot et al., 2000, PMID 15602800) showed oral beraprost 40 µg three times daily for 3 days did not alter fluindione (vitamin K antagonist) pharmacokinetics, prothrombin time, or INR.
- **Vitamin D in pulmonary hypertension (indirect):** An uncontrolled prospective longitudinal study of 22 vitamin D-deficient pulmonary hypertension patients (Mirdamadi & Moshkdar, 2016, PMID 27999642) reported improved 6-minute walk distance and right ventricular size after 3 months of cholecalciferol 50,000 IU weekly plus daily multinutrient (magnesium, zinc, 400 IU vitamin D) alongside standard therapy, with a nonsignificant reduction in mean pulmonary artery pressure. This small, uncontrolled study did not evaluate beraprost specifically and cannot support a `SYNERGY` classification. A 2026 narrative review (Gulino et al., 2026, PMID 42869318) confirms that vitamin D deficiency is common in PAH and notes experimental links to prostacyclin, nitric oxide, and endothelin pathways, while emphasizing that clinical supplementation evidence remains limited and largely observational or uncontrolled.

### Pharmacokinetic Assessment
- **Absorption & chelation:** Beraprost sodium (ATC `B01AC19`, PubChem CID `6917951`) exhibits 50–70% oral bioavailability and a biological half-life of 35–40 minutes. No gastrointestinal chelation or absorption interference with fat-soluble cholecalciferol is known.
- **Transporters & metabolism:** In vitro assays using transporter-expressing cell lines and membrane vesicles confirmed beraprost sodium is a substrate for **P-gp (ABCB1), BCRP (ABCG2), OAT3 (SLC22A8), OATP1B1 (SLCO1B1), OATP1B3 (SLCO1B3), and MRP2 (ABCC2)** (Oshida et al., 2017, PMID 26961540). No clinical evidence indicates that standard-dose vitamin D3 meaningfully inhibits or induces these transporters or alters beraprost exposure.

### Pharmacodynamic & Safety Assessment
- **Intracellular vs. serum calcium:** Beraprost activates prostacyclin (IP) membrane receptors to inhibit intracellular Ca2+ release, yielding vasodilation, antiplatelet, and cytoprotective effects (Melian & Goa, 2002, PMID 11790158). This intracellular signaling pathway is distinct from systemic serum calcium regulation by vitamin D3; however, **excessive vitamin D3 dosing** independently causes hypercalcemia (toxicity typically associated with serum 25(OH)D > 150 ng/mL [375 nmol/L]; Marcinowska-Suchowierska et al., 2018, PMID 30294301).
- **Antiplatelet / bleeding context:** PubChem flags avoiding concomitant herbs or supplements with established antiplatelet or anticoagulant activity (e.g., garlic, ginger, ginkgo biloba, danshen) with beraprost. Standard vitamin D3 is not classified among those high-risk bleeding botanicals, though patients should disclose all supplements to their clinician.

### Clinical Guidance (Physician/Pharmacist Discussion Only)
- Review vitamin D3 use, individualized target serum 25(OH)D, and serum calcium monitoring with the prescribing physician or pharmacist—especially for patients with PAH, peripheral arterial disease, or renal impairment.
- Avoid unsupervised megadose vitamin D3 supplementation; no dosing schedule separation from beraprost is required by current evidence.
- Verify all concurrent OTC agents and botanicals with potential antiplatelet or vasodilatory effects before adding them to beraprost therapy.

```json
{
  "id": "vitamin_d3_plus_beraprost",
  "pair_a": "Vitamin D3",
  "pair_b": "Beraprost",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 (cholécalciférol) + Béraprost",
  "name_en": "Vitamin D3 (Cholecalciferol) + Beraprost",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou clinique établie ; réévaluation médicale recommandée en cas d'HTAP ou de fortes doses.",
  "subtitle_en": "No established pharmacokinetic or clinical interaction; physician review advised in PAH or with high-dose supplementation.",
  "verdict_fr": "Interaction jugée neutre (sévérité 1/4) faute de preuve clinique d'interférence pharmacocinétique ou pharmacodynamique directe entre la vitamine D3 (cholécalciférol) en vente libre et le béraprost sodique. Aucune étude humaine publiée sur PubMed n'évalue directement cette association, et aucun signal de contre-indication ou de toxicité additive n'est documenté aux apports standards. À l'inverse, aucune synergie clinique prouvée ne peut être revendiquée en l'absence d'essai contrôlé dédié. Comme le béraprost est un traitement de prescription pour des pathologies vasculaires sérieuses, tout ajout ou ajustement de vitamine D3 doit être discuté avec le médecin prescripteur ou le pharmacien.",
  "verdict_en": "Classified as neutral (severity 1/4) based on the absence of established pharmacokinetic or pharmacodynamic interaction between over-the-counter vitamin D3 (cholecalciferol) and prescription beraprost sodium. No published human study on PubMed directly evaluates this combination, and no contraindication or additive toxicity is documented at standard vitamin D3 intakes. Conversely, no clinically proven synergy can be claimed without dedicated controlled combination trials. Because beraprost is a prescription prostacyclin analogue used for serious vascular conditions, initiating or adjusting vitamin D3 should be discussed with the prescribing physician or pharmacist.",
  "mechanism_fr": "Le béraprost est un analogue oral stable de la prostacycline (PGI2, code ATC B01AC19) qui se lie aux récepteurs IP, inhibe la libération intracellulaire de calcium (Ca2+) et induit une vasodilatation ainsi qu'une inhibition plaquettaire. Sa biodisponibilité orale est de 50 à 70 % et sa demi-vie d'environ 35 à 40 minutes. In vitro, il est substrat des transporteurs P-gp, BCRP, OAT3, OATP1B1, OATP1B3 et MRP2 (PMID 26961540), sans donnée suggérant une inhibition de ces voies par le cholécalciférol. Il n'existe ni chélation ni trouble d'absorption connu entre ces molécules. Le signal de calcium intracellulaire modulé par le récepteur IP est distinct de l'homéostasie calcique sérique régulée par la vitamine D, mais des apports excessifs de vitamine D3 peuvent entraîner une hypercalcémie (PMID 30294301).",
  "mechanism_en": "Beraprost is a stable oral prostacyclin (PGI2) analogue (ATC B01AC19) that activates IP receptors, inhibiting intracellular Ca2+ release to produce vasodilation, antiplatelet activity, and cytoprotective effects. It has 50–70% oral bioavailability and a biological half-life of roughly 35–40 minutes. In vitro, beraprost sodium is a substrate of P-gp, BCRP, OAT3, OATP1B1, OATP1B3, and MRP2 (PMID 26961540), with no evidence that standard-dose cholecalciferol meaningfully inhibits or induces these transporters. No absorption interference or chelation occurs. IP-receptor-mediated intracellular Ca2+ signaling is mechanistically distinct from systemic serum calcium homeostasis, though excessive vitamin D3 intake can cause hypercalcemia (PMID 30294301).",
  "clinical_evidence_fr": "La recherche ciblée sur PubMed ne retrouve aucun essai clinique ni rapport de cas évaluant directement l'association vitamine D3 + béraprost. L'essai randomisé sur 12 mois chez 116 patients atteints d'HTAP (PMID 12821234) montre un bénéfice précoce du béraprost à 3 et 6 mois qui s'atténue ensuite, avec des effets indésirables typiques des prostacyclines, et un essai croisé chez 12 volontaires sains (PMID 15602800) n'observe aucune interaction pharmacocinétique avec la fluindione. Côté vitamine D, une étude prospective non contrôlée chez 22 patients déficitaires atteints d'hypertension pulmonaire (PMID 27999642) rapporte une amélioration du test de marche de 6 minutes et de la taille du ventricule droit sous traitement standard, sans cibler le béraprost ni prouver de causalité. Une revue de 2026 (PMID 42869318) souligne que les preuves cliniques de supplémentation dans l'HTAP restent limitées.",
  "clinical_evidence_en": "Targeted PubMed searches retrieve zero human clinical trials or case reports directly assessing cholecalciferol plus beraprost. A 12-month double-blind RCT of beraprost in 116 PAH patients (PMID 12821234) found early functional benefit at 3–6 months that attenuated by 9–12 months with expected prostacyclin adverse effects, while a crossover study in 12 healthy men (PMID 15602800) found no PK interaction between beraprost and the vitamin K antagonist fluindione. For vitamin D, an uncontrolled prospective study in 22 vitamin D-deficient pulmonary hypertension patients (PMID 27999642) reported improved 6-minute walk distance and right ventricular size alongside standard therapy, without isolating beraprost. A 2026 narrative review (PMID 42869318) concludes that clinical evidence for vitamin D supplementation in PAH remains limited and mostly observational or uncontrolled.",
  "guidance_fr": "Cette évaluation est informative et ne constitue pas un conseil posologique individuel. Avant d'associer de la vitamine D3 au béraprost, demandez l'avis du médecin prescripteur ou du pharmacien, notamment en cas d'hypertension artérielle pulmonaire, d'artériopathie oblitérante ou d'insuffisance rénale chronique. Il n'est pas nécessaire d'espacer les prises selon les données actuelles, mais évitez toute auto-supplémentation à fortes doses en raison du risque d'hypercalcémie (marqué notamment par une 25-hydroxyvitamine D > 150 ng/mL ou 375 nmol/L en cas de surdosage, PMID 30294301). Signalez également à votre médecin tout autre complément à effet antiplaquettaire ou anticoagulant, par précaution liée au béraprost.",
  "guidance_en": "This audit is informational only and does not provide personal dosing advice. Discuss adding or continuing vitamin D3 alongside beraprost with the prescribing physician or pharmacist, especially in pulmonary arterial hypertension, peripheral arterial disease, or chronic kidney disease. Available evidence does not indicate a need to separate administration times, but unsupervised high-dose vitamin D3 should be avoided because excessive intake can trigger hypercalcemia (toxicity typically associated with serum 25(OH)D > 150 ng/mL or 375 nmol/L, PMID 30294301). Ask your clinician to monitor serum 25(OH)D and calcium when clinically indicated, and disclose any concomitant antiplatelet or anticoagulant herbs or supplements relevant to beraprost therapy.",
  "pmids": [
    "26961540",
    "11790158",
    "12821234",
    "15602800",
    "26748508",
    "42869318",
    "27999642",
    "30294301"
  ],
  "refs": [
    {
      "label": "PubMed 26961540 — Beraprost Transporters In Vitro (2017)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26961540/"
    },
    {
      "label": "PubMed 11790158 — Beraprost Pharmacology & Clinical Review (2002)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11790158/"
    },
    {
      "label": "PubMed 12821234 — Beraprost 12-Month RCT in PAH (2003)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12821234/"
    },
    {
      "label": "PubMed 42869318 — Vitamin D in Pulmonary Arterial Hypertension (2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42869318/"
    },
    {
      "label": "PubMed 30294301 — Vitamin D Toxicity & Hypercalcemia Review (2018)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30294301/"
    },
    {
      "label": "PubChem CID 6917951 — Beraprost Compound Profile",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/Beraprost"
    }
  ]
}
```