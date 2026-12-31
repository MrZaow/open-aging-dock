<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_oxandrolone | type=interaction_evidence_audit | verdict=CAUTION | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit d'interaction : vitamine D3 + oxandrolone (OTC×Rx) / Interaction audit

**Verdict : CAUTION (sévérité 1/4, preuve très limitée).**

## Résumé (FR)
Une recherche PubMed (« oxandrolone » ET vitamine D/cholécalciférol) ne ramène que 4 références, aucune n'étant un essai ou une étude d'interaction. **L'absence de données n'est pas une preuve de neutralité** : le verdict CAUTION traduit l'incertitude, pas un risque démontré. Cadre : à discuter avec le médecin prescripteur de l'oxandrolone ; aucun conseil de dose personnel.

- PMID 15175591 (Gottschlich 2004, J Am Diet Assoc) : 69 enfants brûlés (>25 % de surface), D25 et D1,25 plus bas chez les sujets traités par thyroxine ou oxandrolone, cause du déficit « unclear ». Association observationnelle, confondue par la gravité de la brûlure.
- PMID 42048147 (Tseng 2026, J Orthop Trauma) : souris brûlées ; ni vitamine D/calcium ni oxandrolone n'ont protégé la perte osseuse (alendronate oui). Données animales, aucune association des deux traitements testée.
- PMID 35867995 (Zeitouni 2022, J Burn Care Res) : cas d'hypercalcémie chez un brûlé sous vitamine A, oxandrolone, vitamine C, zinc ; attribuée à la vitamine A ; vitamine D et PTH normales. Hors sujet vitamine D3.
- PMID 17054467 (syndrome de Turner) lu : l'oxandrolone antérieure et la vitamine D sont de simples covariables ; non retenu. PMID 8345029 : pas de résumé, non retenu.

Limites : 4 requêtes de recherche/lecture PubMed seulement (limite de débit rencontrée) ; texte intégral non lu ; aucune source sur les étiquettes/monographies du médicament consultée.

## Summary (EN)
A PubMed search (oxandrolone AND vitamin D/cholecalciferol) returns only 4 records, none an interaction study or trial. **Absence of data is not evidence of neutrality**: CAUTION reflects uncertainty, not a demonstrated risk. Framing: discuss with the physician prescribing oxandrolone; no personal dosing advice.

- PMID 15175591: 69 burned children; lower D25/D1,25 in those treated with thyroxine or oxandrolone; cause unclear. Observational, confounded by burn severity.
- PMID 42048147: burned mice; neither vitamin D/calcium nor oxandrolone prevented bone loss (alendronate did). Animal data; combination not tested.
- PMID 35867995: hypercalcaemia case on vitamin A, oxandrolone, vitamin C, zinc; attributed to vitamin A; vitamin D and PTH normal. Not about vitamin D3.
- PMID 17054467 (Turner syndrome) was read: oxandrolone history and vitamin D only covariates; not used. PMID 8345029 has no abstract; not used.

Limits: abstracts only; full texts and drug labels not read.

## Bloc JSON

```json
{
 "id": "vitamin_d3_plus_oxandrolone",
 "pair_a": "Vitamin D3",
 "pair_b": "Oxandrolone",
 "interaction_type": "CAUTION",
 "severity": 1,
 "name_fr": "Vitamine D3 + oxandrolone",
 "name_en": "Vitamin D3 + oxandrolone",
 "subtitle_fr": "Aucun essai d'interaction : données indirectes seulement",
 "subtitle_en": "No interaction trial: indirect data only",
 "verdict_fr": "Prudence (niveau faible) : aucune interaction directe démontrée chez l'humain, mais l'absence de données n'est pas une preuve d'innocuité. À discuter avec le médecin prescripteur.",
 "verdict_en": "Caution (low level): no direct interaction demonstrated in humans, but absence of data is not proof of safety. To be discussed with the prescribing physician.",
 "mechanism_fr": "Aucun mécanisme d'interaction n'a été établi dans les sources lues. Chez des enfants gravement brûlés, des taux de 25-OH et 1,25-OH vitamine D plus bas ont été associés à un traitement par oxandrolone, mais cette association observationnelle est confondue par la gravité de la brûlure et ne prouve pas de causalité.",
 "mechanism_en": "No interaction mechanism was established in the sources read. In severely burned children, lower 25-OH and 1,25-OH vitamin D levels were associated with oxandrolone treatment, but this observational association is confounded by burn severity and does not show causality.",
 "clinical_evidence_fr": "Aucun essai humain ne teste la vitamine D3 avec l'oxandrolone. (1) Série pédiatrique de brûlés (69 enfants, brûlures >25 % de la surface corporelle) : D25 et D1,25 plus bas chez les sujets traités par thyroxine ou oxandrolone ; la cause du déficit reste inconnue (PMID 15175591). (2) Chez la souris brûlée, la vitamine D/calcium comme l'oxandrolone n'ont pas protégé contre la perte osseuse, contrairement à l'alendronate ; données animales, sans lien avec l'interaction (PMID 42048147). (3) Cas clinique : hypercalcémie chez un brûlé recevant vitamine A, oxandrolone, vitamine C et zinc, attribuée à la vitamine A, avec vitamine D et PTH normales ; ne concerne pas la vitamine D3 (PMID 35867995).",
 "clinical_evidence_en": "No human trial tests vitamin D3 with oxandrolone. (1) Paediatric burn series (69 children, burns >25% body surface): lower D25 and D1,25 in subjects treated with thyroxine or oxandrolone; the cause of the deficiency remains unknown (PMID 15175591). (2) In burned mice, vitamin D/calcium and oxandrolone both failed to protect against bone loss, unlike alendronate; animal data, not about the interaction (PMID 42048147). (3) Case report: hypercalcaemia in a burn patient receiving vitamin A, oxandrolone, vitamin C and zinc, attributed to vitamin A, with normal vitamin D and PTH; not about vitamin D3 (PMID 35867995).",
 "guidance_fr": "Si vous prenez ou envisagez de la vitamine D3 pendant un traitement par oxandrolone (prescrit par un médecin), signalez-le à votre médecin ou pharmacien : il peut décider s'il faut suivre calcémie et 25-OH vitamine D. Ne modifiez aucun traitement ni aucune dose de votre propre chef. L'absence de données ne signifie pas absence de risque.",
 "guidance_en": "If you take or are considering vitamin D3 during oxandrolone treatment (prescribed by a physician), tell your doctor or pharmacist: they can decide whether calcium and 25-OH vitamin D monitoring is needed. Do not change any treatment or dose on your own. Absence of data does not mean absence of risk.",
 "pmids": [
  "15175591",
  "42048147",
  "35867995"
 ],
 "refs": [
  {
   "label": "PubMed 15175591 — Gottschlich 2004, J Am Diet Assoc",
   "url": "https://pubmed.ncbi.nlm.nih.gov/15175591/"
  },
  {
   "label": "PubMed 42048147 — Tseng 2026, J Orthop Trauma",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42048147/"
  },
  {
   "label": "PubMed 35867995 — Zeitouni 2022, J Burn Care Res",
   "url": "https://pubmed.ncbi.nlm.nih.gov/35867995/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.