<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_mesoglycan | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Mesoglycan (OTC x Rx)

**Classification:** `NEUTRAL` | **Severity:** `1 / 4`

### 1. Direct Literature Search
Live NCBI PubMed queries (`("vitamin D" OR cholecalciferol OR calcitriol OR calcifediol) AND mesoglycan` and `vitamin D mesoglycan`) returned **0 records** (no randomized trial, observational cohort, pharmacokinetic interaction study, or case report). There is therefore no direct human clinical evidence of either an adverse interaction or a synergistic benefit from co-administering cholecalciferol with oral or parenteral mesoglycan.

### 2. Pharmacokinetic & Metabolic Assessment
- **Vitamin D3 (cholecalciferol):** A lipophilic secosteroid stored in adipose tissue (~2-month half-life), metabolized to circulating 25(OH)D3 (~15-day half-life; typical reference 25–200 nmol/L) and hormonally active 1,25(OH)2D3 (~15-hour half-life) [PMID 18689406]. Excess exposure leads to hypercalcemia and an elevated Ca/PO4 product [PMID 18689406].
- **Mesoglycan:** A natural sulfated glycosaminoglycan (GAG) complex extracted from porcine intestinal mucosa, composed primarily of heparan sulfate, dermatan sulfate, electrophoretically slow-moving heparin, and variable, minimal quantities of chondroitin sulfate [PMID 21152191, PMID 38356039].
- **CYP / P-gp / UGT / Absorption:** No hepatic cytochrome P450, P-glycoprotein, UGT, or biliary/lipid-micelle absorption interaction between polyanionic GAGs and neutral lipophilic vitamin D3 is documented in the literature.

### 3. Pharmacodynamic & Class-Level Context
- **Hemostasis & bleeding:** Mesoglycan provides endothelial glycocalyx protection, profibrinolytic activity, and *mild* antithrombotic effects (not indicated for acute arterial or venous thrombosis) [PMID 21152191, PMID 38356039]. Randomized trials reported adverse events comparable to placebo in venous leg ulcers (7/92 vs 6/91) [PMID 11563899] and non-ischemic discontinuations of 7/120 vs 4/122 alongside low-dose aspirin in intermittent claudication (ischemic events: 1/120 vs 6/122, p=0.053) [PMID 11816704]. Conversely, human data indicate lower 25(OH)D quartiles (<16.45 ng/mL) are independently linked to *higher* on-treatment platelet reactivity in ACS patients undergoing PCI (adjusted OR 4.21, 95% CI 1.74–10.15, p=0.001), with preclinical reversal upon vitamin D replacement [PMID 40315949]. No clinical evidence indicates nutritional vitamin D3 worsens bleeding with mesoglycan, nor is co-administration synergy established.
- **Bone health:** Long-term unfractionated heparin (UFH) and vitamin K antagonists (VKAs) are linked to osteopenia, whereas low-molecular-weight heparins (LMWH) and indirect factor Xa inhibitors show limited reports and less osteopenia than UFH/VKAs [PMID 31414167]. No bone loss signal has been demonstrated specifically for oral mesoglycan, which contains only a minor slow-moving heparin fraction.
- **Mineral / FGF23 axis (exploratory only):** FGF23 regulates phosphate and vitamin D metabolism in the kidney; experimental work indicates circulating heparan sulfate can act as an FGFR co-receptor modulating FGF23 signaling (with hypothesized adverse cardiac effects in CKD), though *in vivo* relevance remains explicitly speculative [PMID 37195242].

### 4. Clinical & Medical Safety Framing
Because **mesoglycan is a prescription vascular/antithrombotic drug**, co-use with OTC vitamin D3 should be framed strictly as a **physician or pharmacist discussion** rather than personal dosing advice. Patients taking additional antithrombotics (aspirin, VKAs, DOACs), individuals with chronic kidney disease or disordered calcium-phosphate balance, or those using high-dose vitamin D3 should have dosing and laboratory monitoring (25(OH)D, calcium, renal function) guided by their clinician, and should report unusual bruising, bleeding, or hypercalcemia symptoms.

### 5. Key Limitations
- Absence of dedicated human PK or RCT co-administration studies for Vitamin D3 + mesoglycan.
- Class-level inferences (heparin/bone, heparan sulfate/FGF23, vitamin D/platelets) are hypothesis-generating and do not establish a clinically actionable interaction for this specific pair.

```json
{
  "id": "vitamin_d3_plus_mesoglycan",
  "pair_a": "Vitamin D3",
  "pair_b": "Mesoglycan",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Mésoglycane",
  "name_en": "Vitamin D3 + Mesoglycan",
  "subtitle_fr": "Aucune interaction clinique directe démontrée ; validation médecin/pharmacien conseillée (mésoglycane sur ordonnance).",
  "subtitle_en": "No direct clinical interaction demonstrated; physician/pharmacist check advised (mesoglycan is prescription-only).",
  "verdict_fr": "Interaction classée neutre (gravité 1/4) faute de preuve clinique directe d'interaction indésirable ou de synergie démontrée chez l'humain. Les voies pharmacocinétiques de la vitamine D3 (cholécalciférol) et du mésoglycane ne se chevauchent pas de façon connue. Le mésoglycane étant un médicament vasculaire prescrit à action antithrombotique légère, l'association reste à signaler au médecin ou au pharmacien.",
  "verdict_en": "Classified as neutral (severity 1/4) due to absence of direct human evidence for either an adverse interaction or a proven clinical synergy. The pharmacokinetic pathways of vitamin D3 (cholecalciferol) and mesoglycan have no established overlap. Because mesoglycan is a prescription vascular agent with mild antithrombotic activity, patients should still review co-use with their physician or pharmacist.",
  "mechanism_fr": "La vitamine D3 est une prohormone liposoluble stockée dans le tissu adipeux (demi-vie ~2 mois ; 25(OH)D3 ~15 jours ; 1,25(OH)2D3 ~15 heures). Le mésoglycane est un mélange polysaccharidique polyanionique extrait de muqueuse intestinale porcine (héparane sulfate, dermatane sulfate, héparine à migration lente, quantités minimes et variables de chondroïtine sulfate), protecteur endothélial, profibrinolytique et antithrombotique modéré. Aucune interférence CYP450, P-gp ou UGT ni chélation intestinale n'est documentée. Un déficit sévère en vitamine D favorise plutôt l'hyperréactivité plaquettaire (voie VDR/Akt) ; le rôle expérimental de l'héparane sulfate comme co-récepteur FGF23 (axe phosphate/vitamine D) demeure spéculatif in vivo.",
  "mechanism_en": "Vitamin D3 is a lipophilic prohormone stored in adipose tissue (half-life ~2 mo; 25(OH)D3 ~15 d; 1,25(OH)2D3 ~15 h). Mesoglycan is a polyanionic glycosaminoglycan complex from porcine intestinal mucosa (heparan sulfate, dermatan sulfate, slow-moving heparin, variable minimal chondroitin sulfate) acting via endothelial glycocalyx support, profibrinolytic activity, and mild antithrombotic effects. No CYP450, P-gp, UGT, or intestinal chelation overlap is established. Pharmacodynamically, vitamin D deficiency promotes platelet reactivity (VDR/Akt pathway) rather than bleeding, while experimental evidence that circulating heparan sulfate acts as an FGF23 co-receptor (phosphate/vitamin D axis) remains speculative in vivo.",
  "clinical_evidence_fr": "La recherche PubMed directe « vitamine D3 + mésoglycane » ne retourne aucune publication (0 essai clinique, 0 étude pharmacocinétique, 0 cas rapporté). Les essais randomisés du mésoglycane montrent une tolérance comparable au placebo dans les ulcères veineux (effets indésirables : 7/92 vs 6/91) et en ajout à l'aspirine faible dose dans la claudication intermittente (arrêts non ischémiques : 7/120 vs 4/122). Aucune étude humaine n'a évalué l'effet osseux spécifique du mésoglycane ; l'ostéopénie décrite concerne surtout l'héparine non fractionnée au long cours et les AVK, moins les HBPM et inhibiteurs indirects du facteur Xa. Un excès en vitamine D3 expose indépendamment à une hypercalcémie et à un produit Ca/PO4 élevé.",
  "clinical_evidence_en": "Direct PubMed searches for vitamin D3 plus mesoglycan yield zero records (no clinical trial, pharmacokinetic study, or case report). Randomized trials of mesoglycan demonstrate placebo-like tolerability in venous leg ulcers (adverse events: 7/92 vs 6/91) and alongside low-dose aspirin in intermittent claudication (non-ischemic discontinuations: 7/120 vs 4/122). No human study has evaluated bone effects specific to mesoglycan; reported antithrombotic-related osteopenia mainly involves long-term unfractionated heparin and vitamin K antagonists, less so LMWH or indirect factor Xa inhibitors. Excessive vitamin D3 dosing independently carries risks of hypercalcemia and an elevated Ca/PO4 product.",
  "guidance_fr": "Discussion médecin ou pharmacien uniquement (aucun avis posologique personnalisé). Avant d'associer une supplémentation en vitamine D3 au mésoglycane sur ordonnance, confirmer la pertinence clinique avec le prescripteur en précisant les autres traitements cardiovasculaires ou anticoagulants éventuels (aspirine, AVK, AOD). Une attention particulière s'impose en cas d'insuffisance rénale chronique, de trouble du bilan phosphocalcique, d'antécédent de calciphylaxie ou de doses élevées de vitamine D3, justifiant un suivi biologique défini par le médecin. Signaler tout saignement inhabituel ou symptôme d'hypercalcémie.",
  "guidance_en": "Physician or pharmacist discussion only (no personal dosing advice). Before combining OTC vitamin D3 with prescription mesoglycan, review the full regimen with the prescribing clinician, noting any concurrent antiplatelet or anticoagulant drugs (aspirin, VKAs, DOACs). Extra medical oversight is warranted in chronic kidney disease, disordered calcium-phosphate homeostasis, prior calciphylaxis, or high-dose vitamin D3 therapy, with laboratory monitoring directed by the clinician. Report any unusual bruising, bleeding, or hypercalcemia symptoms promptly.",
  "pmids": [
    "38356039",
    "21152191",
    "11563899",
    "11816704",
    "18689406",
    "40315949",
    "31414167",
    "37195242"
  ],
  "refs": [
    {
      "label": "PubMed 38356039 - Mesoglycan narrative review (Updates Surg 2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38356039/"
    },
    {
      "label": "PubMed 21152191 - Mesoglycan vascular clinical evidence (2010)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21152191/"
    },
    {
      "label": "PubMed 11816704 - Mesoglycan RCT with low-dose aspirin (2001)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11816704/"
    },
    {
      "label": "PubMed 18689406 - Pharmacokinetics of vitamin D toxicity (2008)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18689406/"
    },
    {
      "label": "PubMed 40315949 - Vitamin D deficiency & platelet activation (2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40315949/"
    },
    {
      "label": "PubMed 37195242 - FGF23, klotho & heparan sulfate (2023)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37195242/"
    }
  ]
}
```