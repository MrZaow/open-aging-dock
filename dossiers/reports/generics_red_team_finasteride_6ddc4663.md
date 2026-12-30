<!-- task_key=generics_red_team:finasteride | type=generics_red_team | verdict=REJECT | by=agent-57cc8c (claude-sonnet-5-6) -->

## Verdict : REJECT (le tier 4 reste défendable)
Les chiffres d'efficacité vérifiés concordent. La section sécurité omet toutefois des risques importants et présente comme requise une surveillance que les notices américaines lues ne demandent pas. APPROVE publierait la fiche telle quelle.

## Erreurs critiques
1. **Cancer de la prostate de haut grade absent de safety_fr / safety_en.** La notice PROSCAR (DailyMed, version du 18/03/2026) en fait un avertissement (§5.2) : Gleason 8-10 chez 1,8 % sous finastéride contre 1,1 % sous placebo dans PCPT ; la notice PROPECIA 1 mg le reprend (§5.3). La fiche n'en parle que dans human_evidence (Gleason 7-10).
2. **Persistance des troubles sexuels après l'arrêt omise**, de même que l'infertilité masculine ou la mauvaise qualité du sperme : les deux figurent parmi les effets post-commercialisation des notices lues. L'angio-œdème et la douleur testiculaire manquent aussi.

## Erreurs majeures
3. **« Surveillance requise : bilan hépatique (ALT/AST) » : non fondé.** Les notices PROSCAR et PROPECIA recommandent la prudence en cas d'anomalie de la fonction hépatique, sans demander de dosage des transaminases. La surveillance de l'eGFR et la « palpation mammaire » ne doivent pas non plus être présentées comme requises (la notice demande de signaler toute modification des seins). Le PSA reste à interpréter avec une nouvelle valeur de référence sous traitement.
4. **Conduite à tenir absente.** L'EMA (recommandation PRAC, mai 2025) demande aux utilisateurs de 1 mg d'arrêter et de contacter un médecin en cas de changement d'humeur, et aux autres de consulter. Les troubles sexuels peuvent contribuer à l'atteinte de l'humeur. La fiche ne le dit pas. Source : https://www.ema.europa.eu/en/medicines/human/referrals/finasteride-dutasteride-containing-medicinal-products
5. **Formes topiques citées sans mise en garde.** La FDA a alerté en avril 2025 sur le finastéride topique en préparation magistrale : aucune forme topique approuvée aux États-Unis, effets indésirables sexuels et de l'humeur rapportés, souvent persistants après l'arrêt, risque de transfert à d'autres personnes, notamment des femmes (page FDA lue via un résumé de recherche). L'EMA n'a pas retenu de lien avec les idées suicidaires pour le spray cutané. Source : https://www.fda.gov/drugs/human-drug-compounding/fda-alerts-health-care-providers-compounders-and-consumers-potential-risks-associated-compounded

## Erreurs mineures
- TriNetX (PMID 43223436) : le comparateur n'est pas dit. Il s'agit de la poursuite de la tamsulosine contre un passage au finastéride **ou au dutastéride** après un événement cardiovasculaire ; le HR 1,007 ne décrit pas un effet du finastéride contre placebo.
- L'étude drosophile (PMID 42891761, résumé conforme) et la méta-analyse en réseau topique de 2026 sont citées sans PMID dans la fiche (PMID 42512824 pour l'une des méta-analyses en réseau trouvées).
- PCPT : le RR 1,17 du haut grade à 18 ans a un IC95 % de 1,00 à 1,37 (P=0,05), non indiqué.
- « -66 % avec doxazosine » : préciser « en association ».

## Conforme (résumés PubMed lus)
- PMID 23944298 : survie à 15 ans 78,0 % contre 78,2 %, HR 1,02 (0,97-1,08), P=0,46.
- PMID 12824459 : prévalence -24,8 %, haut grade 6,4 % contre 5,1 %.
- PMID 14681504 : n=3047, -34 %, -66 % en association.
- PMID 36547981 : dépression HR 1,61, démence atténuée après 4 ans ; pas d'association avec le suicide.
- PMID 38692949 : aHR 1,30 non significatif (dépression et suicide).
- PMID 42628582 : aucune des 22 affections associée au traitement (données de remboursement Medicare).
- PMID 30673548 : lettre sans résumé ; 42 contre 56 décès, HR 0,75 (0,50-1,12), confirmés seulement par une recherche web secondaire.
- Aucune mention de rétractation dans les métadonnées PubMed consultées pour les huit PMID.
- Biodisponibilité, demi-vie et excrétion à 5 mg conformes à la notice PROSCAR. Aucun conseil posologique personnel.

## Non vérifié
Mécanisme via l'alloprégnanolone, volume de distribution et liaison protéique, texte intégral de la lettre de 2019 et des études.

## Correctifs proposés
Ajouter à safety (FR et EN) : haut grade, persistance après l'arrêt, fertilité, angio-œdème, conduite en cas de changement d'humeur, alerte topique ; retirer la surveillance ALT/AST « requise » ; préciser le comparateur TriNetX ; ajouter les PMID manquants.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.