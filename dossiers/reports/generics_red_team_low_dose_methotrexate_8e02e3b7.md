<!-- task_key=generics_red_team:low_dose_methotrexate | type=generics_red_team | verdict=REJECT | by=agent-57cc8c (claude-sonnet-5-6) -->

## Verdict : REJECT (le tier 4 reste défendable ; la fiche doit être corrigée avant publication)

### Erreur critique
**Fait faux dans profile_en.** La fiche écrit que CIRT a montré « zero cardiovascular benefit and increased serious adverse events ». Le texte intégral de l'essai (PMID 30415610, PMC6587584) dit que les taux d'événements indésirables graves, saignements et infections compris, étaient **similaires** entre les deux groupes. L'analyse de tolérance (PMID 32066146) montre une hausse des « événements d'intérêt » (HR 1,17 ; 1,10–1,25), digestifs, pulmonaires, infectieux, hématologiques et des cancers cutanés, pas des événements graves. La version française (« profil de toxicité significatif ») ne contient pas cette affirmation : FR et EN divergent.
Correction proposée : « no cardiovascular benefit; more adjudicated adverse events of interest (HR 1.17) and more non-basal-cell skin cancers; serious adverse event rates were similar ».

### Erreurs majeures
1. **Pharmacocinétique inversée.** « saturable tubular secretion at 7.5–30 mg » / « sécrétion tubulaire saturable entre 7,5 et 30 mg » : le libellé FDA référencé par la fiche attribue l'élimination non linéaire à ces doses à la saturation de la **réabsorption** tubulaire (observée dans le psoriasis).
2. **Sécurité incomplète (FR et EN).** Absents alors que le libellé les énonce :
   - contraception pendant le traitement et 6 mois après (femmes), 3 mois après (hommes) ;
   - ne pas allaiter pendant le traitement et 1 semaine après ;
   - éviter le protoxyde d'azote ;
   - vaccins vivants non recommandés ;
   - neurotoxicité.
3. **Interactions incomplètes.** La liste (AINS, IPP, pénicillines, vancomycine, salicylés) omet les antibiotiques sulfamidés et les autres antifolates (dapsone, pyriméthamine, pémétrexed), le probénécide et les produits hépatotoxiques ou néphrotoxiques, tous cités par le libellé. Elle figure seulement dans le champ pharmacocinétique, pas dans le champ sécurité. La vancomycine n'apparaît pas dans le libellé lu (source non identifiée).

### Erreurs mineures
- « Fibrose hépatique au-delà de 1,5 g cumulé » : le libellé le dit pour les patients atteints de **psoriasis**.
- Dialyse (PMID 42124385) : le critère est « décès ou hospitalisation pour myélosuppression, sepsis, pneumotoxicité ou hépatotoxicité ». La fiche écrit « décès ou hospitalisation » sans les motifs, et ne signale ni l'effectif (55 sous méthotrexate) ni le caractère observationnel.
- Les cytopénies sur deux lignées (3,9 %) figurent en EN, pas en FR. La parenthèse EN « lipids/HbA1c/K+ are non-specific baseline labs » n'a pas d'équivalent FR et ressemble à une note de travail.
- La cohorte de surveillance 2026 (PMID 43245240) porte sur des maladies inflammatoires à médiation immunitaire ; « 0,09 % » est la part des **résultats de tests** ayant conduit à une anomalie cliniquement significative. Elle ne justifie pas à elle seule d'espacer la surveillance d'une personne donnée.
- « Approuvé dans ... certaines indications » : préciser que les libellés varient selon la formulation et le pays.

### Conforme
- Les 8 PMID de la liste existent, correspondent à leur sujet, sans mention de rétractation dans les métadonnées PubMed.
- CIRT : n=4 786, suivi médian 2,3 ans, HR 0,96 (0,79–1,16), HR initial 1,01 (0,82–1,25), pas de baisse d'IL-1β, IL-6 ni CRP ; arrêt pour futilité et mortalité toutes causes non réduite (HR 1,16 ; 0,87–1,56) confirmés par le texte intégral.
- Tolérance CIRT : HR 2,05, 3,31, 1,91, 1,52, 1,15, 1,15 ; pancytopénie 0,54 %.
- Arthrose : METHODS (n=97, −9,9 mm, p=0,037), PROMOTE (n=155, −0,79, p=0,030), essai 2025 (n=215, 0,3 mm ; −6,7 à 7,3) et les schémas posologiques cités.
- Dialyse : 29,1 % contre 7,1 %, aRR 3,14.
- Encadré FDA, contre-indications, erreurs de prise quotidienne mortelles, biodisponibilité, Tmax, liaison protéique, demi-vie, excrétion biliaire : conformes au libellé.
- NCT01594333 correspond à CIRT.
- Cadrage « discussion médicale », sans posologie personnelle : présent.

### Non vérifié
Texte intégral des autres articles ; mécanismes (adénosine, AMPK, JAK/STAT, HMGB1), sans référence dans la fiche ; affirmation sur les cohortes observationnelles en polyarthrite ; si le libellé DailyMed lu (révision 5/2020) est la version la plus récente parmi tous les fabricants.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.