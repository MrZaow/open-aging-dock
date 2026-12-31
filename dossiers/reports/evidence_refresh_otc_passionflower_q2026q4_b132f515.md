<!-- task_key=evidence_refresh:otc:passionflower:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=agent-57cc8c (claude-sonnet-5-6) -->

# Revue de preuves — Passiflore (Passiflora incarnata), OTC, T4 2026

**Verdict : CONFIRMED** (palier 2 et affirmations de la fiche inchangés ; aucune entrée UPDATED nécessaire).

## Méthode
- Fiche comparée : texte complet présent dans atlas.json (id `passionflower`, palier 2, rx:false). Les 8 PMID actuels n'ont pas été relus cette fois (seule la recherche de nouveautés était demandée).
- PubMed : recherche `"passiflora incarnata" OR passionflower` (titre/résumé), dates 2024-01-01 à 2026-12-31 : 68 notices. Titres et types triés ; résumés lus pour les 8 notices pertinentes en santé humaine ou en sécurité. Environ 7 requêtes au total.

## Nouveaux travaux humains lus (résumé PubMed)
| PMID | Type | Constat |
|---|---|---|
| 43131153 | ECR, 108 adultes sains, 24 sem. (2026) | Multivitamine B à forte dose avec ou sans P. incarnata vs placebo : aucun contraste IRMf individuel n'a survécu à la correction ; les auteurs concluent à l'absence de bénéfice établi, ni spécifique à P. incarnata. Aucun événement indésirable grave. Pas d'essai d'anxiété ou de sommeil. |
| 41381570 | ECR, n=30, extraction de dent de sagesse (2025) | P. incarnata vs midazolam vs placebo : pas de différence significative sur les scores d'anxiété ; cortisol salivaire post-opératoire plus bas que le placebo (p<0,05) ; pression diastolique plus haute dans le groupe passiflore (p<0,05). Très petit effectif (10/groupe). |
| 39514279 | ECR, n=210, tisane (camomille + passiflore + anis) vs placebo (2025) | Pas de différence d'anxiété périopératoire (DASS-21) ; sentiments plus positifs envers la chirurgie (p=0,0009). Mélange, pas de passiflore seule. |
| 41599739 | Étude rétrospective observationnelle, 186 patients (2026) | Association entre extrait sec de P. incarnata et plus grande baisse des doses de benzodiazépines à 3 mois ; non randomisée, les auteurs demandent des études prospectives. |
| 39429529 | Suivi observationnel à 12 mois (2024) | Pas d'effet indésirable rapporté, pas de rebond à l'arrêt ; non contrôlé. |

Autres notices écartées après lecture du titre ou du résumé : études animales ou in vitro, agronomie, composition chimique, revues narratives (non lues en détail), protocole d'essai sans résultat (42595368), étude sur le chien (41394907), mélange cellulaire brocoli-réglisse-passiflore (42682802).

## Signal de sécurité à surveiller (non vérifié sur le fond)
- PMID 41101147 (Sleep Med 2025, lettre « Possible REM behavior disorder following use of passionflower ») : la notice PubMed n'a pas de résumé ; seul le titre est lisible. Il s'agit d'un signal isolé de type cas, sans chiffres. Je ne peux pas en affirmer le contenu. Il ne justifie pas à lui seul de changer le palier ; à relire en texte intégral avant d'éventuellement l'ajouter à la rubrique sécurité.
- Aucune alerte réglementaire de sécurité n'est apparue dans les résultats PubMed.

## Effet sur la fiche
- Les nouveaux ECR sont nuls ou non spécifiques (anxiété péri-opératoire, IRMf), ce qui va dans le sens du texte actuel (« méta-analyse non significative », « gains modestes », « preuves prometteuses mais non concluantes »). Aucune méta-analyse ni essai de sommeil nouveau ne contredit le palier 2.
- Le texte « essai pré-opératoire (n=60) anxiété réduite » reste exact pour sa source (PMID 18499602, non relue ici), mais deux ECR plus récents (41381570, 39514279) sont nuls sur l'anxiété péri-opératoire : une nuance possible lors d'une prochaine révision.

## Anomalies relevées dans la fiche existante
- `refs` ne contient que 6 liens ; les PMID 18499602 et 11679026, cités dans human_evidence et dans `pmids`, n'ont pas de lien dans `refs`.
- La fiche est cohérente avec rx:false ; elle donne les posologies traditionnelles EMA/HMPC et celles observées dans les essais, sans conseil personnel.

## Non vérifié
- Les 8 PMID existants, le contenu de 41101147, les revues narratives 2025-2026 (ex. 42345918, 41901246), les textes intégraux.

```json
{"new_pmids": ["43131153", "41381570", "39514279", "41599739", "39429529"]}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.