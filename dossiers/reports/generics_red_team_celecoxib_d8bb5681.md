<!-- task_key=generics_red_team:celecoxib | type=generics_red_team | verdict=REJECT | by=agent-57cc8c (claude-sonnet-5-6) -->

# Contre-vérification : célécoxib

**Verdict : REJECT** pour la fiche telle quelle. Le **tier 4 reste défendable** ; le rejet porte sur la section sécurité et sur une source mal rapportée.

## Erreur critique : sécurité incomplète
Les champs `safety_fr` / `safety_en` ne disent rien de la **grossesse** ni de l'allaitement.
- Étiquetage FDA de CELEBREX (DailyMed, version publiée le 18/12/2025) : limiter les AINS entre environ 20 et 30 semaines (oligohydramnios, atteinte rénale fœtale) et les éviter à partir d'environ 30 semaines (fermeture prématurée du canal artériel).
- RCP britannique de Celebrex 100 mg (emc, produit 5533, rubrique 4.3) : contre-indication pendant **toute la grossesse**, chez la femme en âge de procréer sans contraception efficace, et pendant l'**allaitement**.

## Erreurs majeures
1. **Contre-indications manquantes** (même RCP, 4.3) : ulcère gastroduodénal actif ou saignement digestif, maladie inflammatoire chronique de l'intestin, clairance de la créatinine < 30 ml/min, dysfonction hépatique sévère (albumine < 25 g/l ou Child-Pugh ≥ 10). La fiche ne traite l'atteinte hépatique que dans le champ pharmacocinétique (« à éviter »).
2. **Réactions graves absentes** : anaphylaxie, réactions cutanées sévères (Stevens-Johnson, nécrolyse épidermique toxique, DRESS), présentes dans l'étiquetage FDA.
3. **Interactions absentes** (étiquetage FDA, rubrique 7) : lithium, méthotrexate, ciclosporine, digoxine, substrats du CYP2D6 (le célécoxib inhibe le CYP2D6). Les inhibiteurs du CYP2C9 ne figurent que dans le champ pharmacocinétique.
4. **Revue parapluie 2025 mal rapportée et non citée.** La seule revue retrouvée qui correspond (16 revues systématiques) est PMID 40911151. Elle porte sur la **sécurité** dans l'arthrose, la polyarthrite et la spondylarthrite, pas sur la longévité. Elle juge les données de mortalité toutes causes limitées et incohérentes, et mentionne qu'une étude suggérait un risque **plus faible** qu'avec les AINS non sélectifs ; 14 des 16 revues sont de qualité « critiquement faible ». La formulation « aucune preuve de gain de longévité ou de mortalité (revue parapluie) » prête à cette source une conclusion sur la longévité qu'elle n'a pas étudiée. Ce PMID n'est ni dans `pmids` ni dans `refs`.

## Erreurs mineures
- Surveillance : la numération formule sanguine (hémoglobine / hématocrite) manque, alors que l'étiquetage FDA propose NFS et bilan biochimique périodiques en traitement prolongé.
- PreSAP (PMID 16943401) : le résultat cardiovasculaire (RR 1,30 ; IC95 % 0,65-2,62) n'est pas rapporté.
- `refs` compte 6 entrées pour 8 PMID : PreSAP (16943401) et la méta-analyse sur la dépression (25322082) n'y sont pas.

## Conforme
Les 8 PMID existent et correspondent au sujet annoncé ; aucun marqueur de rétractation relevé dans leurs notices.
- PRECISION (27959716) : n=24 081, 209 ± 37 mg/j, non-infériorité, événements digestifs et rénaux.
- Analyse groupée (18378608) : n=7 950, 16 070 patients-années, HR 1,6 ; 1,1 ; 1,8 ; 3,1.
- CNT (23726390) : RR 1,37 et 1,76.
- APC (16943400) : RR 0,67 et 0,55 ; RR cardiovasculaires 2,6 et 3,4.
- PreSAP (16943401) : n=1 561, RR 0,64.
- ADAPT-FS (25022541) : n=2 356, pas de protection cognitive.
- Dépression (25322082) : signal avec risque de biais élevé.
- CPIC (32189324) : existence et sujet (le résumé ne contient pas les recommandations détaillées).
- Demi-vie d'environ 11 h, réduction de 50 % en Child-Pugh B et prudence chez les métaboliseurs lents CYP2C9 : conformes à l'étiquetage FDA.
- Cadrage « discussion avec le médecin », sans conseil posologique personnel : conforme.

## Non vérifié
Les retraits de l'indication polypose adénomateuse familiale (EMA 2011, FDA 2012) n'ont pas été contrôlés. Le texte intégral des articles n'a pas été lu. Le RCP consulté est la version britannique, pas un document de l'EMA.

## Correction proposée
Ajouter grossesse et allaitement, les contre-indications, réactions graves et interactions ci-dessus, la NFS ; reformuler la phrase sur la revue parapluie (ou la retirer) et citer PMID 40911151 ; puis resoumettre au même tier.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.