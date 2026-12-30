<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_roflumilast | type=interaction_evidence_audit | verdict=NEUTRAL | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit : vitamine D3 + roflumilast (OTC × Rx)

## Méthode / Method
Recherches PubMed (roflumilast × vitamine D/cholécalciférol/25-hydroxyvitamine ; roflumilast × os/poids ; vitamine D × BPCO). 22 résultats pour le premier croisement : tous sur le roflumilast topique dans le psoriasis/vitiligo (calcipotriol comparé) ou des revues générales ; aucun ne teste l'association. Résumés lus : 37841773, 38665869, 43248355, 37465323, 38431099, 41732176.

## Constats / Findings
- **FR** : aucune étude humaine de l'association. Absence de données ne vaut pas preuve de neutralité ; le classement NEUTRAL (gravité 1) signifie « aucun signal trouvé », pas « interaction exclue ».
- **EN**: no human study of the combination. Absence of data is not proof of neutrality; NEUTRAL (severity 1) means "no signal found", not "interaction ruled out".
- Vitamine D dans la BPCO (PMID 37841773) : RR d'exacerbation 0,89 (IC 95 % 0,76-1,04), 5 essais, 522 patients ; erratum publié (PMID 38665869, contenu non précisé). Revue 2026 (PMID 43248355) : résultats hétérogènes.
- Roflumilast oral (PSORRO, PMID 37465323 et 38431099) : perte de poids médiane −2,6 % (12 sem.) et −4 % (24 sem.), troubles digestifs, céphalées, insomnie ; n = 46, analyse post hoc pour le poids.
- Revue 2026 sur les inhibiteurs de PDE et l'os (PMID 41732176) : données précliniques seulement ; non transposable à l'humain.

## Non vérifié / Not verified
Le métabolisme par CYP3A4/CYP1A2 du roflumilast et le contenu de l'erratum (PMID 38665869) n'ont pas été vérifiés (mémoire, non vérifié). Aucune notice officielle lue. Pas d'essai sur l'effet de la vitamine D sur la perte de poids sous roflumilast.

## Cadre / Framing
Roflumilast : médicament sur ordonnance, à discuter avec le médecin. Aucun conseil posologique. / Prescription drug: discuss with a doctor. No dosing advice.

```json
{
 "id": "vitamin_d3_plus_roflumilast",
 "pair_a": "Vitamin D3",
 "pair_b": "Roflumilast",
 "interaction_type": "NEUTRAL",
 "severity": 1,
 "name_fr": "Vitamine D3 + roflumilast",
 "name_en": "Vitamin D3 + roflumilast",
 "subtitle_fr": "Aucune donnée d'interaction directe trouvée ; absence de données ≠ preuve d'innocuité",
 "subtitle_en": "No direct interaction data found; absence of data is not proof of safety",
 "verdict_fr": "Aucune étude humaine sur l'association n'a été trouvée dans PubMed (recherche du 30/12/2026). Classée NEUTRE de faible gravité par défaut, faute de signal, et non parce que l'absence d'interaction serait démontrée.",
 "verdict_en": "No human study of the combination was found in PubMed (searched 2026-12-30). Classified as low-severity NEUTRAL by default because no signal was found, not because absence of interaction has been demonstrated.",
 "mechanism_fr": "Aucun mécanisme d'interaction n'est établi par les sources lues. Le roflumilast inhibe la PDE4 ; la vitamine D3 agit via son récepteur nucléaire. Un recoupement pharmacocinétique ou pharmacodynamique n'a pas été étudié dans les sources lues (mémoire, non vérifié : le métabolisme du roflumilast passe par CYP3A4 et CYP1A2).",
 "mechanism_en": "No interaction mechanism is established by the sources read. Roflumilast inhibits PDE4; vitamin D3 acts through its nuclear receptor. Pharmacokinetic or pharmacodynamic overlap was not studied in the sources read (memory, not verified: roflumilast is metabolised via CYP3A4 and CYP1A2).",
 "clinical_evidence_fr": "Aucun essai ne teste les deux ensemble. Contexte indirect : une méta-analyse de 5 essais (522 patients BPCO avec carence en vitamine D, 25(OH)D < 50 nmol/L) ne montre pas de réduction significative des exacerbations avec la vitamine D (RR 0,89 ; IC 95 % 0,76-1,04) (PMID 37841773 ; un erratum a été publié, PMID 38665869, dont le contenu n'est pas détaillé dans PubMed). Une revue systématique de 2026 (7 essais, 433 participants) trouve des effets inconstants sur les exacerbations (PMID 43248355). Côté roflumilast, l'essai PSORRO (46 patients, 500 µg/j) rapporte perte de poids, troubles digestifs, céphalées et insomnie (PMID 37465323) ; poids médian −2,6 % à 12 semaines et −4 % à 24 semaines (PMID 38431099). Ces essais portent sur le roflumilast seul, sur de petits effectifs.",
 "clinical_evidence_en": "No trial tests the two together. Indirect context: a meta-analysis of 5 trials (522 COPD patients with vitamin D deficiency, 25(OH)D < 50 nmol/L) found no significant reduction in exacerbations with vitamin D (RR 0.89; 95% CI 0.76-1.04) (PMID 37841773; an erratum was published, PMID 38665869, whose content is not detailed in PubMed). A 2026 systematic review (7 trials, 433 participants) reports inconsistent effects on exacerbations (PMID 43248355). For roflumilast, the PSORRO trial (46 patients, 500 µg/day) reports weight loss, gastrointestinal symptoms, headache and insomnia (PMID 37465323); median weight change was −2.6% at 12 weeks and −4% at 24 weeks (PMID 38431099). These trials studied roflumilast alone, in small samples.",
 "guidance_fr": "Pas de signal d'interaction dans les sources lues, mais les données sont absentes, non rassurantes par elles-mêmes. Toute prise de roflumilast (médicament sur ordonnance) et de compléments se discute avec le médecin ou le pharmacien, notamment si la perte de poids ou d'appétit est un enjeu. Le dosage de la vitamine D relève aussi de cette discussion.",
 "guidance_en": "No interaction signal in the sources read, but data are absent, which is not reassuring in itself. Any use of roflumilast (a prescription drug) together with supplements should be discussed with a doctor or pharmacist, especially where weight or appetite loss is a concern. Vitamin D dosing belongs in that discussion too.",
 "pmids": [
  "37841773",
  "43248355",
  "37465323",
  "38431099"
 ],
 "refs": [
  {
   "label": "PMID 37841773",
   "url": "https://pubmed.ncbi.nlm.nih.gov/37841773/"
  },
  {
   "label": "PMID 43248355",
   "url": "https://pubmed.ncbi.nlm.nih.gov/43248355/"
  },
  {
   "label": "PMID 37465323",
   "url": "https://pubmed.ncbi.nlm.nih.gov/37465323/"
  },
  {
   "label": "PMID 38431099",
   "url": "https://pubmed.ncbi.nlm.nih.gov/38431099/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.