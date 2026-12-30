<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_nicorandil | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Clinical Verdict
**Classification:** NEUTRAL | **Severity:** 1/4 (benign / no documented direct interaction)

There is **no documented direct pharmacokinetic or pharmacodynamic interaction** between **vitamin D3 (cholecalciferol)** and **nicorandil** across PubMed literature and reviewed UK/EU regulatory summaries (NHS/EMA SmPC context). A live PubMed search combining vitamin D/cholecalciferol/calcifediol/calcitriol with nicorandil returned only one record (PMID 41481605), which is an unrelated phenome-wide genetic screening study on bipolar disorder rather than a clinical drug–supplement interaction study.

### Pharmacokinetic Assessment (CYP / Transporters / Clearance)
- **Nicorandil:** Rapidly and nearly completely absorbed orally (absolute bioavailability 75–100%), low plasma protein binding (~25%), linear kinetics from 5 to 40 mg, and short apparent elimination half-life (~1 h). Crucially, it undergoes **minimal hepatic CYP450 metabolism** and no significant first-pass effect; its major route of biotransformation is denitration to the pharmacologically inactive metabolite **2-nicotinamidoethanol**, which enters the endogenous nicotinamide/nicotinic acid (NAD/NADP) pool (Frydman, 1992, PMID 1282174). Its disposition is unaffected by classic enzyme inducers/inhibitors, and total clearance does not vary significantly across renal impairment tiers, with only ~0.4% excreted unchanged in urine (Molinaro et al., 1992, PMID 1535591).
- **Vitamin D3 (cholecalciferol):** Fat-soluble prohormone hydroxylated in liver and kidney and inactivated primarily by CYP24A1 and secondarily by CYP3A4. Activated calcitriol binds the vitamin D receptor (VDR), which can crosstalk with PXR/CAR to regulate CYP3A4, SULT2A1, and transporters such as MDR1 and MRPs (Noh et al., 2022, PMID 35650371). Because nicorandil does not depend clinically on CYP3A4 or P-gp clearance, a clinically meaningful PK interaction is mechanistically unlikely.

### Pharmacodynamic & Clinical Evidence Assessment
- **Nicorandil clinical profile:** Dual nitric oxide donor (elevating intracellular cGMP) and ATP-sensitive potassium (K-ATP) channel opener used as second-line therapy for stable angina. In the IONA trial (n = 5,126; mean follow-up 1.6 years), nicorandil 20 mg twice daily reduced the primary composite coronary endpoint versus placebo (13.1% vs 15.5%; HR 0.83, 95% CI 0.72–0.97; p = 0.014; PMID 11965271). Its well-established severe hazards involve **contraindicated vasodilators** (PDE5 inhibitors, riociguat), **potassium-raising agents** (hyperkalemia), and **ulcerogenic co-therapies** (aspirin, NSAIDs, corticosteroids), noting that oral nicorandil independently raises skin ulcer risk (PS-adjusted HR 1.85, 95% CI 1.27–2.69; Lee et al., 2015, PMID 25939634).
- **Vitamin D3 cardiovascular evidence:** Large randomized trials do not justify calling the combination a cardiovascular **SYNERGY**. In VITAL (n = 25,871; 2,000 IU/day cholecalciferol), major cardiovascular events were neutral vs placebo (HR 0.97, 95% CI 0.85–1.12; p = 0.69; PMID 30415629), with no excess hypercalcemia. In D-Health (n = 21,315; 60,000 IU/month), major cardiovascular events showed HR 0.91 (95% CI 0.81–1.01; PMID 37380191), leaving the confidence interval crossing null.
- **Safety boundary:** Physiological vitamin D3 supplementation does not directly trigger vasodilation/hypotension, GI ulceration, or hyperkalemia. Only excess vitamin D causing frank hypercalcemia could theoretically promote vascular calcification or adverse cardiovascular strain.

### Practical Physician / Pharmacist Guidance (Rx Context)
- **Prescription oversight:** Because nicorandil is a prescription second-line anti-anginal medicine, patients should discuss initiating or altering vitamin D3 with their **physician or pharmacist** rather than self-adjusting.
- **Check combined supplement labels:** Patients taking nicorandil are advised to avoid potassium supplements or potassium-based salt substitutes; verify that vitamin D products do not contain undisclosed potassium salts or interacting botanicals.
- **Screen co-prescribed background therapy:** Angina patients commonly receive polypharmacy—corticosteroids, thiazide diuretics, statins, bile acid sequestrants, or other agents recognized to affect vitamin D status or calcium balance (Wakeman, 2021, PMID 34421316).
- **Evidence limits:** Absence of direct DDI trials reflects lack of predicted mechanistic risk rather than dedicated human PK interaction testing between these two agents. Report any new oral, cutaneous, ocular, or gastrointestinal ulceration or symptomatic dizziness/hypotension promptly to a clinician.

```json
{
  "id": "vitamin_d3_plus_nicorandil",
  "pair_a": "Vitamin D3",
  "pair_b": "Nicorandil",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Nicorandil",
  "name_en": "Vitamin D3 + Nicorandil",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique directe documentée entre cholécalciférol et nicorandil.",
  "subtitle_en": "No documented direct pharmacokinetic or pharmacodynamic interaction between cholecalciferol and nicorandil.",
  "verdict_fr": "Combinaison neutre (sévérité 1/4) : aucune interaction clinique directe n'est documentée entre la vitamine D3 (cholécalciférol) et le nicorandil dans PubMed ni dans les fiches réglementaires consultées. Leurs voies métaboliques et leurs cibles pharmacologiques étant distinctes, aucun ajustement spécifique n'est décrit pour ce duo seul, mais toute supplémentation chez un patient traité par nicorandil doit rester validée par le médecin ou le pharmacien dans le contexte global de son ordonnance.",
  "verdict_en": "Neutral combination (severity 1/4): no direct clinical interaction is documented between vitamin D3 (cholecalciferol) and nicorandil in PubMed or reviewed regulatory monographs. Because their metabolic pathways and pharmacological targets are distinct, no pair-specific adjustment is described, though any supplementation alongside prescription nicorandil should still be reviewed with a physician or pharmacist within the patient's overall regimen.",
  "mechanism_fr": "Le nicorandil est absorbé rapidement (biodisponibilité 75–100 %, liaison protéique ~25 %, demi-vie d'élimination apparente ~1 h) et éliminé surtout par dénitration en 2-nicotinamidoéthanol via la voie nicotinamide/NAD-NADP, sans dépendance majeure au cytochrome P450 hépatique ni à la fonction rénale (seulement 0,4 % excrété inchangé). Son profil cinétique n'est pas modifié par les inducteurs ou inhibiteurs enzymatiques. La vitamine D3 est activée par hydroxylation puis inactivée surtout par CYP24A1 et secondairement CYP3A4 ; le récepteur VDR module CYP3A4 et certains transporteurs (MDR1, MRP), sans interférence connue avec la dénitration du nicorandil. Sur le plan pharmacodynamique, le nicorandil (donneur de NO et ouvreur des canaux K-ATP) n'a pas de chevauchement direct connu avec la signalisation phosphocalcique physiologique de la vitamine D3.",
  "mechanism_en": "Nicorandil is rapidly absorbed (75–100% bioavailability, ~25% protein binding, ~1 h apparent elimination half-life) and primarily cleared via denitration to inactive 2-nicotinamidoethanol entering the nicotinamide/NAD-NADP pool, with minimal hepatic CYP450 reliance and unchanged clearance across renal function levels (~0.4% excreted unchanged). Its disposition is unaffected by enzyme inducers or inhibitors. Vitamin D3 undergoes hydroxylation and catabolism mainly via CYP24A1 and secondarily CYP3A4; VDR nuclear receptor crosstalk regulates CYP3A4 and transporters (MDR1, MRP), with no established effect on nicorandil denitration. Pharmacodynamically, nicorandil's dual nitric oxide donor and K-ATP channel-opening actions have no known direct overlap with physiological vitamin D3 calcium-phosphate signaling.",
  "clinical_evidence_fr": "Aucun essai clinique ni rapport de cas humain n'évalue directement l'interaction vitamine D3 + nicorandil (la seule notice PubMed contenant les deux termes, PMID 41481605, est une étude génétique hors sujet sur le trouble bipolaire). Les preuves reposent donc sur les données de classe et de pharmacocinétique : absence d'effet des modulateurs enzymatiques sur le nicorandil (Frydman 1992 ; Molinaro 1992) et profil de sécurité axé sur les ulcérations cutanéo-muqueuses ou digestives (HR ajusté 1,85 pour les ulcères cutanés, Lee 2015) et l'hypotension. Dans l'essai IONA (n=5 126), le nicorandil réduisait les événements coronariens (HR 0,83). À l'inverse, ni VITAL (n=25 871, 2 000 UI/j, HR 0,97) ni D-Health (n=21 315, 60 000 UI/mois, HR 0,91) n'ont établi de synergie cardiovasculaire majeure pour la vitamine D3.",
  "clinical_evidence_en": "No human clinical trial or case report directly evaluates a vitamin D3 plus nicorandil interaction (the sole PubMed record matching both terms, PMID 41481605, is an unrelated genetic study of bipolar disorder). Assessment therefore relies on class and pharmacokinetic evidence: enzyme modulators do not alter nicorandil disposition (Frydman 1992; Molinaro 1992), and nicorandil safety concerns center on mucocutaneous/gastrointestinal ulceration (PS-adjusted HR 1.85 for skin ulcers, Lee 2015) and hypotension. In IONA (n=5,126), nicorandil lowered coronary events (HR 0.83). Conversely, neither VITAL (n=25,871, 2,000 IU/day, MACE HR 0.97) nor D-Health (n=21,315, 60,000 IU/month, MACE HR 0.91) established proven major cardiovascular prevention synergy for vitamin D3.",
  "guidance_fr": "Discuter de toute prise de vitamine D3 avec le médecin prescripteur ou le pharmacien avant initiation ou modification, le nicorandil étant un médicament de prescription réservé à l'angor stable de seconde intention. Vérifier la composition complète du complément afin d'écarter tout excipient ou minéral ajouté (notamment sels de potassium, déconseillés sous nicorandil). Surveiller l'ensemble des co-prescriptions fréquentes chez le patient coronarien (corticoïdes, diurétiques thiazidiques, statines, résines), certaines modifiant le statut en vitamine D ou le risque d'hypercalcémie, et signaler sans délai tout signe d'alerte lié au nicorandil (ulcération buccale, cutanée, oculaire ou digestive, hypotension).",
  "guidance_en": "Discuss starting or modifying vitamin D3 with the prescribing physician or pharmacist, as nicorandil is a prescription second-line anti-anginal therapy. Review full supplement labels to avoid hidden added ingredients (notably potassium salts, which warrant caution with nicorandil). Account for frequent co-medications in coronary patients (such as corticosteroids, thiazide diuretics, statins, or bile acid sequestrants) that can influence vitamin D status or hypercalcemia risk, and promptly report any nicorandil warning signs—such as oral, skin, ocular, or gastrointestinal ulceration, or symptomatic hypotension—to a clinician.",
  "pmids": [
    "1282174",
    "1535591",
    "11965271",
    "25939634",
    "35650371",
    "34421316",
    "30415629",
    "37380191"
  ],
  "refs": [
    {
      "label": "PubMed — Frydman (1992) Nicorandil human PK overview",
      "url": "https://pubmed.ncbi.nlm.nih.gov/1282174/"
    },
    {
      "label": "PubMed — IONA Study Group (2002) Lancet RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11965271/"
    },
    {
      "label": "PubMed — Noh et al. (2022) VDR, CYP3A4 & transporters",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35650371/"
    },
    {
      "label": "PubMed — Manson et al. (2019) VITAL Vitamin D3 trial",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30415629/"
    },
    {
      "label": "PubMed — Thompson et al. (2023) D-Health trial",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37380191/"
    },
    {
      "label": "NHS — Nicorandil medicines guide & interactions",
      "url": "https://www.nhs.uk/medicines/nicorandil/"
    }
  ]
}
```