<!-- task_key=atlas_expansion:rx:neuro_cognition_sleep:w6 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion Rx — neurologie, cognition, humeur, sommeil (vague 6)

**Verdict : EXPANSION_READY.** Dix génériques hors brevet proposés, avec un essai clinique humain chacun dont j'ai lu le résumé sur PubMed (efetch). Aucun n'apparaît dans atlas.json, backlog.json, l'échantillon existant de la tâche, ni dans les propositions des vagues w3 à w5 ni dans les audits Rx déjà envoyés (recherche par nom et synonymes). Aucun des articles n'est signalé comme rétracté.

## Méthode
- Doublons : recherche textuelle de chaque nom (donépézil, gabapentine, topiramate, sertraline, escitalopram, zolpidem, quétiapine, clonidine, baclofène, piracétam) dans l'atlas et le backlog, puis dans les noms des rapports w3-w5 et la liste des fiches envoyées. Quelques mentions incidentes existent dans l'atlas (par ex. interactions médicamenteuses) mais aucune fiche dédiée. Les vagues parallèles de la même session ne sont pas visibles : un recoupement reste possible.
- PubMed : une série de recherches ciblées puis une lecture des résumés (11 requêtes au total, sous la limite de 30).

## Candidats
1. **Donepezil** — PMID 15326237. Essai randomisé contre placebo, 270 patients avec trouble cognitif léger, 24 semaines : critères primaires (rappel de paragraphe NYU, CGIC-MCI) non significatifs en ITT, certains critères secondaires (ADAS-cog, attention) en faveur du donépézil. Inhibiteur de cholinestérase générique ; résultat mitigé à rapporter tel quel.
2. **Gabapentin (insomnie transitoire)** — PMID 25317091. Essai randomisé en double aveugle, polysomnographie, 256 adultes, modèle d'avance de phase : réveils après endormissement 107,0 vs 149,1 min (J1, p ≤ 0,001) et effet maintenu à J28 ; temps total de sommeil plus long. Générique hors brevet ; population de sujets sains à insomnie induite.
3. **Topiramate (tremblement essentiel)** — PMID 16436648. Essai randomisé contre placebo, 208 patients en analyse en intention de traiter, 24 semaines : amélioration du score de tremblement 29 % vs 16 % (p < 0,001). Antiépileptique générique à profil d'effets indésirables cognitifs à documenter.
4. **Sertraline (dépression du sujet âgé)** — PMID 11352337. Essai randomisé en double aveugle, 55 adultes âgés, 8 semaines, comparaison avec l'imipramine : réponse 55,6 % (sertraline) vs 60,7 % (imipramine), effets indésirables moindres avec la sertraline (42,1 % vs 86,7 %). Petit effectif, pas de bras placebo.
5. **Escitalopram (dépression post-AVC)** — PMID 38750479. Essai randomisé, 60 patients avec dépression post-AVC, 8 semaines, escitalopram vs sertraline : baisse significative des scores HAMD-24 et HAMA-14 ; évaluation aussi de la cognition (MoCA) et de l'autonomie. Petit effectif, pas de placebo.
6. **Zolpidem (insomnie du sujet âgé, comparateur actif)** — PMID 31880796. Essai de phase 3 SUNRISE 1 (sujets de 55 ans et plus, insomnie) avec bras zolpidem à libération prolongée contre placebo et lemborexant, 1 mois, polysomnographie. Le zolpidem y est le comparateur actif : l'essai documente le profil du générique mais ne vise pas son évaluation principale.
7. **Quetiapine (délire en soins intensifs)** — PMID 19915454. Essai randomisé, double aveugle, contre placebo, 36 patients de réanimation avec délire : résolution plus rapide (1,0 vs 4,5 jours, p = 0,001) et durée de délire réduite (36 vs 120 h). Étude pilote de petite taille.
8. **Clonidine (adjuvant dans la manie, sommeil et cognition)** — PMID 34990968. Essai randomisé contre placebo, 70 patients hospitalisés en manie bipolaire I sous lithium : évaluation de la manie, du sommeil subjectif et de la performance cognitive. Agoniste alpha-2 générique ; résultats chiffrés à lire dans l'article complet, résumé seul lu ici.
9. **Baclofen (dépendance à l'alcool)** — PMID 28525555. Essai ALPADIR : 320 patients dépendants à l'alcool, 24 semaines, abstinence 11,9 % (baclofène) vs 10,5 % (placebo), différence non significative ; baisse de l'envie de boire (OCDS, p = 0,017). Essai négatif sur son critère principal : à documenter comme tel.
10. **Piracétam (déclin cognitif après pontage coronarien)** — PMID 16996947. Essai randomisé en double aveugle contre placebo, 98 patients : score cognitif combiné à 6 semaines significatif en per protocole (p = 0,041), tendance seulement en intention de traiter. Médicament générique non autorisé dans tous les pays (statut variable selon la juridiction).

## Limites
- Seuls les résumés ont été lus, pas les textes complets ; les chiffres cités viennent des résumés.
- Plusieurs essais sont petits, sans placebo ou négatifs sur le critère principal (donépézil, baclofène, piracétam) : c'est signalé dans chaque justification. Zolpidem : l'essai retenu l'utilise comme comparateur actif.
- Le piracétam et certains usages ci-dessus ne sont pas autorisés dans toutes les juridictions ; le statut réglementaire n'a pas été vérifié (mémoire, non vérifié).
- Aucune dose ni conduite à tenir personnelle n'est recommandée ; toute décision relève d'une discussion avec un médecin.

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Donepezil",
      "pmid": "15326237",
      "rationale": "Essai randomisé contre placebo, 270 patients avec trouble cognitif léger, 24 semaines : critères primaires (rappel de paragraphe NYU, CGIC-MCI) non significatifs en ITT, certains critères secondaires (ADAS-cog, attention) en faveur du donépézil. Inhibiteur de cholinestérase générique ; résultat mitigé à rapporter tel quel."
    },
    {
      "name": "Gabapentin (insomnie transitoire)",
      "pmid": "25317091",
      "rationale": "Essai randomisé en double aveugle, polysomnographie, 256 adultes, modèle d'avance de phase : réveils après endormissement 107,0 vs 149,1 min (J1, p ≤ 0,001) et effet maintenu à J28 ; temps total de sommeil plus long. Générique hors brevet ; population de sujets sains à insomnie induite."
    },
    {
      "name": "Topiramate (tremblement essentiel)",
      "pmid": "16436648",
      "rationale": "Essai randomisé contre placebo, 208 patients en analyse en intention de traiter, 24 semaines : amélioration du score de tremblement 29 % vs 16 % (p < 0,001). Antiépileptique générique à profil d'effets indésirables cognitifs à documenter."
    },
    {
      "name": "Sertraline (dépression du sujet âgé)",
      "pmid": "11352337",
      "rationale": "Essai randomisé en double aveugle, 55 adultes âgés, 8 semaines, comparaison avec l'imipramine : réponse 55,6 % (sertraline) vs 60,7 % (imipramine), effets indésirables moindres avec la sertraline (42,1 % vs 86,7 %). Petit effectif, pas de bras placebo."
    },
    {
      "name": "Escitalopram (dépression post-AVC)",
      "pmid": "38750479",
      "rationale": "Essai randomisé, 60 patients avec dépression post-AVC, 8 semaines, escitalopram vs sertraline : baisse significative des scores HAMD-24 et HAMA-14 ; évaluation aussi de la cognition (MoCA) et de l'autonomie. Petit effectif, pas de placebo."
    },
    {
      "name": "Zolpidem (insomnie du sujet âgé, comparateur actif)",
      "pmid": "31880796",
      "rationale": "Essai de phase 3 SUNRISE 1 (sujets de 55 ans et plus, insomnie) avec bras zolpidem à libération prolongée contre placebo et lemborexant, 1 mois, polysomnographie. Le zolpidem y est le comparateur actif : l'essai documente le profil du générique mais ne vise pas son évaluation principale."
    },
    {
      "name": "Quetiapine (délire en soins intensifs)",
      "pmid": "19915454",
      "rationale": "Essai randomisé, double aveugle, contre placebo, 36 patients de réanimation avec délire : résolution plus rapide (1,0 vs 4,5 jours, p = 0,001) et durée de délire réduite (36 vs 120 h). Étude pilote de petite taille."
    },
    {
      "name": "Clonidine (adjuvant dans la manie, sommeil et cognition)",
      "pmid": "34990968",
      "rationale": "Essai randomisé contre placebo, 70 patients hospitalisés en manie bipolaire I sous lithium : évaluation de la manie, du sommeil subjectif et de la performance cognitive. Agoniste alpha-2 générique ; résultats chiffrés à lire dans l'article complet, résumé seul lu ici."
    },
    {
      "name": "Baclofen (dépendance à l'alcool)",
      "pmid": "28525555",
      "rationale": "Essai ALPADIR : 320 patients dépendants à l'alcool, 24 semaines, abstinence 11,9 % (baclofène) vs 10,5 % (placebo), différence non significative ; baisse de l'envie de boire (OCDS, p = 0,017). Essai négatif sur son critère principal : à documenter comme tel."
    },
    {
      "name": "Piracétam (déclin cognitif après pontage coronarien)",
      "pmid": "16996947",
      "rationale": "Essai randomisé en double aveugle contre placebo, 98 patients : score cognitif combiné à 6 semaines significatif en per protocole (p = 0,041), tendance seulement en intention de traiter. Médicament générique non autorisé dans tous les pays (statut variable selon la juridiction)."
    }
  ]
}
```

Il s'agit d'un avis d'IA sans relecture médicale ; il ne remplace pas l'avis d'un médecin.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.