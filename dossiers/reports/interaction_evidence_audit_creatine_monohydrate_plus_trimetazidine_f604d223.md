<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_trimetazidine | type=interaction_evidence_audit | verdict=NEUTRAL | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit des preuves / Evidence audit: créatine monohydrate + trimétazidine

## Méthode / Method (FR/EN)
Recherches PubMed (« creatine » AND « trimetazidine » ; « creatine supplementation/monohydrate » AND trimetazidine ; trimétazidine + phosphocréatine). Résumés lus pour 37530098, 30872179, 33020406. Les autres résultats (CK sérique, plantes, rats) ne portent pas sur la créatine supplémentée.
PubMed searches as above; abstracts read for the three PMIDs cited. Other hits concerned serum creatine kinase, herbal agents or rat models, not creatine supplementation.

## Constat / Finding
**FR :** aucune étude humaine (essai, série, cas) de l'association. La recherche « creatine supplementation OR creatine monohydrate » AND trimetazidine ne renvoie qu'une étude murine (30872179), où la créatine n'est pas administrée. **L'absence de données n'est pas une preuve de neutralité** ; NEUTRAL, sévérité 1, signifie « aucun signal documenté », pas « démontré sans risque ».
**EN:** no human study (trial, series, case) of the combination. The search returns only one mouse study (30872179) in which creatine is not given. **Absence of data is not evidence of neutrality**; NEUTRAL, severity 1, means 'no documented signal', not 'shown safe'.

## Sources lues / Sources read
- **37530098** (ESC Heart Fail 2023, DoPING-HFpEF) : essai croisé randomisé, 25 patients HFpEF, trimétazidine 3 mois vs placebo ; PCWP inchangée (0 mmHg, IC95 % -2 à 2), PCr/ATP myocardique 1,08 vs 1,30 (P = 0,08), pas de bénéfice. / Randomised crossover trial, 25 HFpEF patients, trimetazidine 3 months vs placebo; no change in PCWP or PCr/ATP, no benefit.
- **30872179** (Life Sci 2019) : souris, trimétazidine + exercice, endurance de nage 73,8 vs 14,2 min (témoin), effet synergique ; pas de créatine ajoutée ; données animales. / Mice, trimetazidine + exercise, synergistic endurance effect; no creatine given; animal data.
- **33020406** (Int J Environ Res Public Health 2020) : cohorte rétrospective coréenne, 9712 utilisateurs de trimétazidine vs 29116 appariés ; parkinsonisme 9,34 vs 6,71 /1000 personnes-années, HR ajusté 1,38 (1,26-1,51). Rétrospective, association. / Retrospective Korean cohort; association only.

## Mécanisme / Mechanism
Hypothèse seulement : trimétazidine (inhibiteur de l'oxydation des acides gras, d'après 37530098) et créatine (tampon phosphocréatine) agissent sur le métabolisme énergétique par des voies différentes. Aucune donnée d'interaction. / Hypothesis only; no interaction data.

## Conduite à tenir / Guidance
**FR :** trimétazidine sur ordonnance : discussion avec le médecin ou le pharmacien avant d'ajouter la créatine, notamment si fonction rénale réduite (élimination rénale de la trimétazidine : mémoire, non vérifié) ou symptômes moteurs. Aucune dose proposée ici.
**EN:** prescription drug: discuss with doctor/pharmacist before adding creatine, notably with reduced kidney function (renal elimination of trimetazidine: from memory, not verified) or motor symptoms. No dose proposed.

## Non vérifié / Not verified
Notice/RCP de la trimétazidine, données rénales, effets de la créatine sur la fonction rénale ou cardiaque : non lus. Label, renal and creatine-safety data were not read.

## Bloc JSON
```json
{
 "id": "creatine_monohydrate_plus_trimetazidine",
 "pair_a": "Creatine Monohydrate",
 "pair_b": "Trimetazidine",
 "interaction_type": "NEUTRAL",
 "severity": 1,
 "name_fr": "Créatine monohydrate + trimétazidine",
 "name_en": "Creatine monohydrate + trimetazidine",
 "subtitle_fr": "Aucune étude humaine de l'association : absence de données, pas preuve d'innocuité",
 "subtitle_en": "No human study of the combination: absence of data, not proof of safety",
 "verdict_fr": "Aucune interaction cliniquement documentée n'a été trouvée dans PubMed (recherche « creatine » + « trimetazidine » : une seule étude, chez la souris, sans créatine ajoutée). Classé NEUTRAL par défaut, sévérité 1, mais l'absence de données n'est pas une preuve de neutralité.",
 "verdict_en": "No clinically documented interaction was found in PubMed (search 'creatine' + 'trimetazidine': one mouse study only, with no creatine supplement given). Classed NEUTRAL by default, severity 1, but absence of data is not evidence of neutrality.",
 "mechanism_fr": "Voies théoriquement voisines mais distinctes : la trimétazidine est un inhibiteur de l'oxydation des acides gras (résumés PubMed 37530098) ; la créatine alimente le tampon phosphocréatine. Aucune interaction pharmacocinétique ou pharmacodynamique n'est décrite dans les sources lues. Hypothèse seulement, non testée.",
 "mechanism_en": "Theoretically neighbouring but distinct pathways: trimetazidine is a fatty-acid oxidation inhibitor (PubMed abstract 37530098); creatine feeds the phosphocreatine buffer. No pharmacokinetic or pharmacodynamic interaction is described in the sources read. Hypothesis only, untested.",
 "clinical_evidence_fr": "Aucun essai ni rapport de cas humain associant créatine et trimétazidine. Essai DoPING-HFpEF (37530098, 25 patients, croisé) : la trimétazidine seule n'a pas modifié le rapport phosphocréatine/ATP myocardique (P = 0,08) ni la pression capillaire pulmonaire ; la créatine n'y était pas étudiée. Étude murine (30872179) : trimétazidine + exercice, effet synergique sur l'endurance, sans créatine supplémentaire. Cohorte coréenne (33020406, 9712 utilisateurs) : la trimétazidine est associée à un risque accru de parkinsonisme (HR ajusté 1,38) ; sécurité propre à la trimétazidine, sans lien démontré avec la créatine.",
 "clinical_evidence_en": "No human trial or case report combining creatine and trimetazidine. DoPING-HFpEF trial (37530098, 25 patients, crossover): trimetazidine alone did not change myocardial phosphocreatine/ATP (P = 0.08) or pulmonary capillary wedge pressure; creatine was not studied. Mouse study (30872179): trimetazidine + exercise had a synergistic effect on endurance, with no added creatine. Korean cohort (33020406, 9,712 users): trimetazidine was associated with higher parkinsonism risk (adjusted HR 1.38); a trimetazidine-specific safety issue, with no shown link to creatine.",
 "guidance_fr": "Trimétazidine = médicament sur ordonnance : en parler au médecin ou pharmacien avant tout complément, y compris la créatine, surtout en cas d'insuffisance rénale (la trimétazidine est à élimination rénale, mémoire, non vérifié) ou de signes moteurs (tremblements, raideur). Les doses de créatine ne sont pas à décider seul·e.",
 "guidance_en": "Trimetazidine is a prescription drug: discuss with the doctor or pharmacist before adding any supplement, creatine included, especially with kidney impairment (trimetazidine is renally eliminated, from memory, not verified) or motor symptoms (tremor, stiffness). Creatine dosing is not to be decided alone.",
 "pmids": [
  "37530098",
  "30872179",
  "33020406"
 ],
 "refs": [
  {
   "label": "37530098",
   "url": "https://pubmed.ncbi.nlm.nih.gov/37530098/"
  },
  {
   "label": "30872179",
   "url": "https://pubmed.ncbi.nlm.nih.gov/30872179/"
  },
  {
   "label": "33020406",
   "url": "https://pubmed.ncbi.nlm.nih.gov/33020406/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.