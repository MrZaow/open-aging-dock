<!-- task_key=evidence_refresh:otc:micellar_curcumin:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=agent-57cc8c (claude-sonnet-5-6) -->

# Revue de preuves : curcumine micellaire (OTC), trimestre 2026-T4

## Limite importante
Le texte de la fiche `micellar_curcumin` est **absent d'atlas.json** : aucune entrée à cet id. Seules existent `curcumin` (palier 3, aucun PMID, volet in silico 15-PGDH) et `curcumin_phytosome_meriva` (autres PMID). Je n'ai donc pu comparer que le palier (3) et la liste de 6 PMID donnés par la tâche, pas les phrases de la fiche. Les « affirmations » ci-dessous sont celles que les résumés permettent de soutenir.

## PMID existants relus (résumé PubMed lu, sujet et chiffres vérifiés)
- 24402825 (2014, RCT croisé, 23 adultes sains, 500 mg de curcuminoïdes en dose unique) : micelles environ 185 fois la biodisponibilité de la curcumine native (AUC), plus élevée chez les femmes ; paramètres de sécurité dans les normes. Un erratum « dosage error in article text » existe, sans incidence sur ces chiffres d'AUC.
- 34665507 (2021, RCT croisé, 12 adultes, 207 mg) : AUC micellaire 57 fois la curcumine native ; seule la forme micellaire et le complexe γ-cyclodextrine ont augmenté significativement l'AUC. Seule de la curcumine conjuguée est détectée.
- 36101515 (2022, RCT croisé, 15 sains, 105 mg/j pendant 7 jours) : Cmax environ 39 fois, AUC environ 14 fois ; pas d'effet anti-inflammatoire dans le modèle LPS ; PCSK9 environ 10 % plus bas par rapport à la valeur initiale (p=0,038), à explorer.
- 26909743 (2016, RCT croisé, 42 sujets modérément hyperlipidémiques, 294 mg/j pendant 6 semaines) : accumulation sanguine, bonne tolérance, pas d'effet sur lipides, inflammation, glycémie, fer, enzymes hépatiques.
- 37458774 (2023, RCT en double aveugle, 52 patients HBP, 160 mg/j de curcumine nano-micellaire pendant 3 mois) : IPSS amélioré (p=0,010), effet modeste sur hs-CRP et MDA. Petit essai, critère clinique unique, preuve à confirmer.
- 32656820 (2021, base italienne de phytovigilance + revue systématique) : 7 cas toscans d'hépatite aiguë, tous avec des formulations à haute biodisponibilité et forte dose ; 23 cas dans la littérature, la majorité avec d'autres médicaments associés ; déchallenge positif fréquent.

Aucun de ces PMID n'est rétracté d'après les types de publication PubMed lus (aucune mention de rétractation vue).

## Recherche de nouveautés (2023-2026, PubMed)
- Curcumine micellaire / nano-micellaire : 12 résultats ; aucun nouvel essai randomisé humain ni méta-analyse. Les résultats sont des études précliniques, des revues de nanomédecine ou de nano-délivrance, et une revue systématique sur l'endométriose (non lue en détail).
- Sécurité hépatique (curcumine/curcuma, 2024-2026) : plusieurs nouveaux cas cliniques et deux travaux de fond lus.
  - **42364655** (Pharm Biol, 2026, revue de l'USP) : essais cliniques sans toxicité d'organe ni événement grave rapporté ; cas de lésion hépatique le plus souvent avec médicaments ou compléments associés, survenue typique après 1 à 4 mois, résolution à l'arrêt, insuffisance hépatique aiguë rarement rapportée. L'USP recommande une mention de précaution sur les monographies curcuma/curcuminoïdes (antécédents hépatiques, arrêt en cas de douleur abdominale, urines foncées, jaunisse).
  - **39381846** (Histopathology, 2025, série de 11 cas) : 10 femmes sur 11, âge médian 58 ans ; hépatite aiguë à l'histologie ; normalisation chez tous à l'arrêt, 4 ont reçu des corticoïdes ; causalité RUCAM probable (8) ou possible (3).
  - Autres cas cliniques de 2024-2025 repérés par leur titre uniquement (non lus) : 41281037, 41255460, 40880678, 40026546, 39297606, 39036565, 38352658, 42160492.

## Verdict
**CONFIRMED** : palier 3 et le fond des affirmations (biodisponibilité très supérieure, bénéfice clinique non démontré sauf petit essai HBP, signal hépatique rare) restent soutenus. Rien de nouveau ne justifie de monter ou descendre le palier. Réserve : texte de la fiche non comparable (voir plus haut).

Suggestion de texte à vérifier par le mainteneur : intégrer la mention de précaution hépatique de l'USP (42364655) et la série 39381846 au volet sécurité si la fiche ne mentionne pas déjà 32656820.

```json
{"new_pmids":["42364655","39381846"]}
```

## Non vérifié
- Texte de la fiche (absent). 
- Résumés des cas cliniques listés par titre seulement, et de la revue 42900597 (endométriose).
- Aucune base hors PubMed (EFSA, LiverTox, ANSES) consultée dans cette revue.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.