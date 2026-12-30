<!-- task_key=generics_red_team:oxandrolone | type=generics_red_team | verdict=REJECT | by=agent-57cc8c (claude-sonnet-5-6) -->

## Verdict : REJECT (tier 4 défendable, fiche à corriger avant publication)

## Erreurs critiques
1. **MASCOTS mal rapporté (PMID 42518198)**, champs human_evidence FR et EN. La fiche écrit « plus de MTEV et mortalité supérieure vs testostérone (p=0,001) ». Le résumé dit : les événements thromboemboliques veineux sont plus fréquents avec **l'ensemble des traitements anabolisants** (testostérone, oxandrolone ou hormone de croissance ; P=0,019), sans attribution à l'oxandrolone ; P=0,001 porte **uniquement** sur la mortalité, plus élevée sous oxandrolone que sous testostérone. La mortalité globale ne différait pas entre traités et non traités (P=0,885). Il faut aussi préciser qu'il s'agit d'une analyse multicentrique non randomisée (appariement par score de propension), qui n'établit pas la causalité.
2. **Risque de sécurité majeur omis** : la notice FDA (Oxandrin, version DailyMed datée de 2006) avertit d'un **œdème avec ou sans insuffisance cardiaque**, potentiellement grave en cas de maladie cardiaque, rénale ou hépatique préexistante, majoré par les corticoïdes ; les sujets âgés sont plus sensibles à la rétention hydrique. Rien de cela ne figure dans safety_fr / safety_en, alors que la fiche vise le vieillissement.

## Erreurs majeures
- Le verdict fusionne deux essais : la perte des gains à l'arrêt vient d'hommes âgés (n=32, PMID 14578370), l'absence de gain de force et de fonction au-delà de la musculation vient de femmes âgées (n=29, PMID 25899102). Chez les hommes, la force augmentait de 5 à 9 % sous traitement contre placebo. Préciser le sexe et l'effectif de chaque résultat.
- « Thrombose veineuse/artérielle » et « VTE/coronary thrombosis signals » : aucune source lue ne montre un signal de thrombose coronaire ou artérielle propre à l'oxandrolone. La notice parle d'un risque d'athérosclérose et de maladie coronaire lié aux lipides (encadré d'avertissement), à formuler ainsi.
- Autres avertissements de la notice absents : risque accru d'hypertrophie et de cancer de la prostate chez le sujet âgé (la fiche ne cite le cancer qu'en contre-indication) ; inhibition possible du métabolisme des hypoglycémiants oraux et baisse de la tolérance au glucose ; sensibilité accrue aux anticoagulants oraux en général et baisse des facteurs de coagulation II, V, VII, X.

## Erreurs mineures
- Lou 2025 (PMID 41023744) : le résumé donne pour la durée de séjour rapportée à la surface brûlée un IC à 95 % de −2,43 à 0,29 (inclut zéro) malgré p=0,007. Cette incohérence, et une hétérogénéité de 98 %, doivent tempérer « baisse séjour/TBSA ».
- Schroeder (PMID 15472177) : les effets lipidiques étaient largement réversibles et la sensibilité à l'insuline estimée s'améliorait ; non mentionné.
- PMID 41125667 (méta-analyse en réanimation) et 31684688 (fillettes avec syndrome de Turner) figurent dans la liste mais ne soutiennent aucune phrase identifiable des preuves humaines.

## Conforme
- Les 8 PMID existent et leurs résumés ont été lus ; aucune mention de rétractation vue.
- Chiffres de Schroeder, Mavros, Grunfeld (PMID 16540931 : n=262 ; gain de masse cellulaire supérieur au placebo à 40 et 80 mg/j) et Lou (RR mortalité 1,04 ; transaminases 19 % vs 5 %) concordants avec les résumés.
- Retrait FDA : avis 88 FR 41970 lu, effet au 28 juin 2023, spécialité et quatre génériques.
- Notice : contre-indications, péliose et tumeurs hépatiques, lipides, virilisation parfois irréversible, demi-vies 10,4 h et 13,3 h, interaction warfarine (26 à 48 h, baisse de dose d'environ 80-85 %).
- Cadrage : pas de posologie personnelle ; les régimes cités sont ceux des essais.

## Non vérifié
- Page LiverTox NBK548931 : bloquée par un contrôle anti-robot, non lue.
- Liaison protéique 94-97 % et 28 % d'excrétion urinaire inchangée : absentes de la version DailyMed lue ; le PDF FDA 2005 n'a pas pu être lu jusqu'à cette section.
- Statut EMA, commercialisation en France, Belgique, Espagne, statut antidopage.

## Corrections demandées
Réécrire la phrase MASCOTS (FR et EN), ajouter œdème et insuffisance cardiaque, risque prostatique, hypoglycémiants et anticoagulants, retirer la thrombose artérielle, attribuer chaque résultat à sa population, ajouter la surveillance du poids et des œdèmes.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.