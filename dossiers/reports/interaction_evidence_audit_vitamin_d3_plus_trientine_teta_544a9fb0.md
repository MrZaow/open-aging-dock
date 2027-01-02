<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_trientine_teta | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Trientine (TETA)

**Classification:** `CAUTION` · **Severity:** `2 / 4` (Moderate-low — dosing separation & co-formulation caution; physician/pharmacist discussion required)

### 1. Direct Human Evidence
A targeted NCBI PubMed search combining `(trientine OR triethylenetetramine)` with `("vitamin D" OR cholecalciferol OR calcitriol OR ergocalciferol OR calcifediol)` returned **0 direct human clinical trials or case reports**. Official US FDA prescribing information for both **Cuvrior** (trientine tetrahydrochloride, DailyMed `f73feeae-62ad-401e-b9f7-5cb269127750`) and **Syprine** (trientine hydrochloride, DailyMed `c34f77a7-996b-4470-b5df-d946a7fe5dbe`) lists no specific interaction with isolated cholecalciferol.

### 2. Pharmacokinetic & Formulation Assessment
- **Chelation specificity:** Trientine is a polyamine copper chelator that binds divalent/polyvalent metal cations (copper, iron, zinc, calcium, magnesium) in the GI tract. Isolated vitamin D3 (cholecalciferol) is a neutral lipophilic secosteroid and is not chemically chelated.
- **Metabolic pathway divergence:** Trientine is eliminated primarily via renal excretion and N-acetylation mediated by polyamine acetyltransferases (`SSAT1`/`SAT1` and `SSAT2`) to mono- and diacetylated metabolites (MAT, DAT) (**PMID 23024204**; Cuvrior label), rather than cytochrome P450 oxidation. No CYP-based pharmacokinetic competition with vitamin D3 hydroxylation is documented.
- **Key practical conflict — food timing & oral-drug separation:** Both FDA labels strictly instruct administering trientine **on an empty stomach** (at least 1 hour before or 2 hours after meals or milk) and **at least 1 hour apart from any other oral drug**. Conversely, vitamin D3 is absorbed more efficiently with food containing dietary fat: in healthy older adults (n = 50), a 50,000 IU dose taken with a fat-containing meal produced a 32% higher 12-hour plasma D3 peak versus a fat-free meal (**PMID 25441954**), though 30- to 90-day 25(OH)D increments did not significantly differ across fasting vs meal groups in a 62-participant study (**PMID 23427007**). Co-administering trientine with a meal-dosed supplement risks lowering trientine bioavailability and impairing copper control.
- **Hidden mineral co-formulation hazard:** Many OTC "vitamin D3" products combine cholecalciferol with **calcium, magnesium, or zinc**. The Cuvrior FDA label explicitly advises **avoiding concomitant mineral supplements** because non-copper cations can bind trientine intraluminally and reduce efficacy prior to absorption. If unavoidable, Cuvrior specifies separating iron supplements by **≥2 hours before or after**, and other mineral supplements (e.g., calcium, magnesium, zinc) by **≥1 hour before or ≥2 hours after**.

### 3. Pharmacodynamic & Disease-Context Considerations
- **Wilson's disease bone health:** Per 2025 EASL-ERN guidelines (**PMID 40089450**), trientine is a cornerstone oral chelator in Wilson's disease (**PMID 39420162**). A systematic review and meta-analysis (4 studies, n = 283; **PMID 29110062**) found high pooled prevalences of osteopenia (36.5%) and osteoporosis (27.7%) in Wilson's disease (adults: 50.0% osteopenia, 17.6% osteoporosis, 8.01% vertebral fractures). Vitamin D status is therefore frequently evaluated, meaning this combination is **not contraindicated**.
- **Preclinical context only:** Copper-laden rat experiments demonstrated impaired renal 25(OH)D 1α-hydroxylase activity (**PMID 3348368**), which may contribute biologically to bone/mineral abnormalities in copper overload, but does not prove human clinical synergy between vitamin D3 and trientine.
- **Gastrointestinal absorption risk:** Rare drug-induced colitis/hemorrhagic colitis has been reported with trientine (**PMID 26589720**), which could compromise absorption of fat-soluble vitamins and oral drugs if persistent diarrhea occurs.

### 4. Clinical Governance & Framing
Because trientine is a narrow-context prescription chelator for Wilson's disease, all supplementation decisions belong strictly to a **physician/pharmacist discussion** (never self-directed dosing). Patients and clinicians should review: (1) whether isolated vitamin D3 (free of calcium, magnesium, zinc, or iron) is appropriate; (2) how to preserve trientine's fasting and separation intervals from meals and oral supplements; and (3) whether monitoring serum 25(OH)D, calcium, iron indices, and copper parameters is indicated.

```json
{
  "id": "vitamin_d3_plus_trientine_teta",
  "pair_a": "Vitamin D3",
  "pair_b": "Trientine (TETA)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Trientine (TETA)",
  "name_en": "Vitamin D3 + Trientine (TETA)",
  "subtitle_fr": "Aucune interaction métabolique directe documentée, mais vigilance d’espacement et risque lié aux formules associées aux minéraux",
  "subtitle_en": "No direct metabolic interaction documented, but dosing-separation rules and mineral co-formulation risks require caution",
  "verdict_fr": "Prudence modérée (espacement des prises et choix de la formulation). Aucune étude clinique humaine ni notice réglementaire n’identifie d’interaction chimique ou métabolique directe entre le cholécalciférol isolé et la trientine (TETA). En revanche, les notices FDA (Syprine, Cuvrior) imposent de prendre la trientine à jeun et à distance de tout autre médicament oral, ainsi que d’éviter les minéraux concomitants (calcium, magnésium, zinc, fer), très souvent associés à la vitamine D3 en vente libre. Ce décalage d’horaire et ce risque de chélation des minéraux justifient une validation médicale et pharmaceutique.",
  "verdict_en": "Moderate caution centered on dosing separation and supplement formulation. No human clinical trial or regulatory label identifies a direct chemical or metabolic interaction between isolated cholecalciferol and trientine (TETA). However, FDA labels (Syprine, Cuvrior) require taking trientine on an empty stomach and separated from any other oral drug, and warn against concomitant mineral supplements (calcium, magnesium, zinc, iron), which are frequently co-formulated with OTC vitamin D3. Both the food-timing conflict and hidden mineral chelation risk warrant physician and pharmacist review.",
  "mechanism_fr": "Sur le plan physicochimique, la trientine est un chélateur polyaminé qui lie des cations métalliques (cuivre, fer, zinc, calcium, magnésium) dans le tube digestif. Le cholécalciférol étant un sécostéroïde lipophile neutre dépourvu de charge métallique, il n’est pas directement chélaté. Sur le plan métabolique, les voies diffèrent : la trientine subit principalement une N-acétylation (SSAT1/SAT1, SSAT2) en métabolites MAT et DAT excrétés dans l’urine (PMID 23024204 ; notice Cuvrior), tandis que la vitamine D3 est activée par hydroxylation hépatique et rénale (CYP2R1, CYP27B1), sans chevauchement CYP établi. Le principal mécanisme de prudence est pratique : la vitamine D3 s’absorbe mieux au cours d’un repas contenant des graisses (PMID 25441954), à l’opposé de la prise à jeun requise pour la trientine, et les comprimés « vitamine D3 + calcium/magnésium/zinc » réduisent l’absorption du chélateur.",
  "mechanism_en": "Physicochemically, trientine is a polyamine chelator that binds metal cations (copper, iron, zinc, calcium, magnesium) in the GI tract. Because cholecalciferol is a neutral lipophilic secosteroid lacking a metal-binding motif, direct intraluminal chelation is not expected. Metabolically, pathways diverge: trientine undergoes N-acetylation via polyamine acetyltransferases (SSAT1/SAT1 and SSAT2) to MAT and DAT with renal excretion (PMID 23024204; Cuvrior label), whereas vitamin D3 undergoes hepatic and renal hydroxylation without established CYP-based competition. The clinically relevant conflict is practical: vitamin D3 shows higher acute absorption with a fat-containing meal (PMID 25441954), opposing trientine’s fasting requirement, while combined vitamin D3 plus calcium, magnesium, or zinc products can directly impair trientine absorption through cation binding.",
  "clinical_evidence_fr": "Aucune étude clinique humaine ni aucun cas rapporté ne porte directement sur la paire trientine + vitamine D3 (cholécalciférol) dans PubMed. Les données sont indirectes : notices FDA officielles (Cuvrior, Syprine), recommandations EASL-ERN 2025 (PMID 40089450) et revue narrative sur la trientine tétrachlorhydrate (PMID 39420162). Dans la maladie de Wilson, une méta-analyse (4 études, n = 283 ; PMID 29110062) retrouve 36,5 % d’ostéopénie et 27,7 % d’ostéoporose. Un modèle de rat de surcharge en cuivre observe une 1α-hydroxylation rénale réduite de la 25(OH)D (PMID 3348368), donnée préclinique ne prouvant pas de synergie humaine. Chez l’humain, un repas gras hausse de 32 % le pic de D3 à 12 h (PMID 25441954), sans écart net de 25(OH)D à 30–90 jours (PMID 23427007). De rares colites sous trientine peuvent nuire à l’absorption orale (PMID 26589720).",
  "clinical_evidence_en": "PubMed yields zero direct human trials or case reports for trientine + vitamin D3 (cholecalciferol). Evidence is indirect: FDA labeling (Cuvrior, Syprine), 2025 EASL-ERN guidelines (PMID 40089450), and a trientine tetrahydrochloride review (PMID 39420162). In Wilson's disease, a meta-analysis (4 studies, n = 283; PMID 29110062) reports 36.5% osteopenia and 27.7% osteoporosis. A copper-laden rat model notes impaired renal 25(OH)D 1α-hydroxylation (PMID 3348368), preclinical data insufficient to prove human synergy. In older adults, dietary fat raised the 12-h D3 peak by 32% (PMID 25441954), whereas 30- to 90-day 25(OH)D gains were similar across meal conditions (PMID 23427007). Rare trientine-induced colitis may impair oral absorption (PMID 26589720).",
  "guidance_fr": "Ne jamais débuter, arrêter ou ajuster la vitamine D3 ni la trientine sans avis du médecin prescripteur (hépatologue, neurologue ou médecin traitant) ou du pharmacien. À titre informatif selon les notices FDA officielles (à valider avec votre équipe soignante) : la trientine se prend à jeun (au moins 1 h avant ou 2 h après un repas ou du lait) et à au moins 1 h de tout autre traitement oral. Si un supplément minéral (calcium, magnésium, zinc) est indispensable, Cuvrior indique un espacement d’au moins 1 h avant ou 2 h après ; pour le fer, 2 h avant ou après. Privilégier la discussion d’une vitamine D3 isolée plutôt qu’une formule combinée aux minéraux, et envisager un suivi biologique (25(OH)D, calcémie, cuivre libre/urinaire, bilan martial) selon le médecin.",
  "guidance_en": "Always discuss starting, stopping, or adjusting vitamin D3 alongside trientine with the prescribing physician (hepatologist, neurologist, or primary clinician) or pharmacist; this atlas provides no personal dosing advice. For reference from official FDA labeling (to confirm with your care team): trientine must be taken on an empty stomach (at least 1 hour before or 2 hours after meals or milk) and at least 1 hour apart from any other oral medication. Labels advise avoiding concomitant mineral supplements (calcium, magnesium, zinc, iron); if unavoidable, Cuvrior specifies at least 1 hour before or 2 hours after non-iron minerals, and at least 2 hours before or after iron. Review whether an isolated vitamin D3 product is preferable to mineral-combined formulas and whether monitoring 25(OH)D, calcium, copper, and iron markers is appropriate.",
  "pmids": [
    "40089450",
    "39420162",
    "23024204",
    "29110062",
    "25441954",
    "23427007",
    "26589720",
    "3348368"
  ],
  "refs": [
    {
      "label": "FDA Prescribing Information — Cuvrior (trientine tetrahydrochloride), DailyMed",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=f73feeae-62ad-401e-b9f7-5cb269127750"
    },
    {
      "label": "FDA Prescribing Information — Syprine (trientine hydrochloride), DailyMed",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=c34f77a7-996b-4470-b5df-d946a7fe5dbe"
    },
    {
      "label": "EASL-ERN Clinical Practice Guidelines on Wilson's disease (J Hepatol, 2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40089450/"
    },
    {
      "label": "Trientine Tetrahydrochloride Narrative Review (Drugs, 2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39420162/"
    },
    {
      "label": "TETA Metabolism by Polyamine Acetyltransferases (Drug Metab Dispos, 2013)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23024204/"
    },
    {
      "label": "Dietary Fat Increases Vitamin D3 Absorption (J Acad Nutr Diet, 2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25441954/"
    }
  ]
}
```