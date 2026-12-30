<!-- task_key=generics_red_team:atorvastatin | type=generics_red_team | verdict=REJECT | by=agent-57cc8c (claude-sonnet-5-6) -->

# Contre-vérification : atorvastatine (Tier 1, Rx) — REJECT

**Le Tier 1 cardiovasculaire reste défendable.** Le rejet porte sur des omissions de sécurité et une métrique mal présentée, à corriger avant publication.

## Erreur critique
**Interactions à risque de rhabdomyolyse manquantes.** Le champ sécurité (FR et EN) ne mentionne aucune interaction. Le gemfibrozil est absent de toute la fiche, alors que l'étiquette DailyMed de Lipitor (setid a60cc18b-0631-4cf0-b021-9f52224ece65) déclare non recommandée son association, comme celles de la ciclosporine, de tipranavir + ritonavir et de glécaprévir + pibrentasvir. Manquent aussi l'itraconazole (restriction posologique à l'étiquette) et la niacine à dose hypolipidémiante. La ciclosporine, la clarithromycine, le pamplemousse et la colchicine ne figurent que dans le champ pharmacocinétique.

## Erreurs majeures
1. **Mortalité toutes causes mal présentée.** Le RR 0,91 de CTT 2012 (PMID 22607822) est un rapport de taux **par baisse de 1,0 mmol/L du LDL**, chez les participants sans maladie vasculaire ; la fiche omet cette unité. Le n=174 149 (134 537 + 39 612) inclut la prévention secondaire : il n'est pas l'effectif de l'analyse de prévention primaire.
2. **Effet de classe attribué à l'atorvastatine.** CTT et USPSTF (PMID 35997724) portent sur les statines en général. La mortalité totale n'était pas significativement réduite dans les résumés d'ASCOT-LLA (HR 0,87 ; p=0,16), CARDS (p=0,059), TNT (pas de différence) et SPARCL (p=0,98). Le verdict cite ces essais avec les méta-analyses sans faire la distinction.
3. **Mises en garde d'étiquette absentes** : myopathie nécrosante à médiation immunitaire, insuffisance hépatique (rares cas, parfois mortels), apparition ou aggravation d'une myasthénie. Facteurs de risque de myopathie incomplets : l'âge de 65 ans ou plus et l'hypothyroïdie non contrôlée manquent, alors que la fiche traite largement des seniors.

## Erreurs mineures
- STAREE (PMID 42670961) excluait aussi le diabète et la démence ; les effets indésirables musculo-squelettiques, hépatobiliaires et liés au diabète y étaient plus fréquents sous atorvastatine, ce que la fiche ne dit pas.
- L'AVC hémorragique : la mise en garde de l'étiquette vise un AVC hémorragique récent à 80 mg (analyse post hoc de SPARCL).
- Les PMID 35997724 et 43237216 figurent dans les références mais pas dans la liste des PMID. Le PMID 30712900 est listé sans être exploité, alors qu'il signale des preuves directes plus faibles après 75 ans sans maladie vasculaire.
- « Unchanged » (EN) pour les moins de 2 % urinaires : l'étiquette parle de moins de 2 % de la dose.

## Conforme
- Les 10 PMID lus (liste et références) existent, avec sujets concordants ; aucun n'est marqué rétracté dans PubMed.
- Chiffres concordants avec les résumés : ASCOT-LLA, CARDS, TNT (dont transaminases 1,2 % contre 0,2 %), SPARCL (HR 0,84 et 0,80 ; 55 contre 33), STAREE (HR 0,70 et 0,94), diabète CTT 2024 (RR 1,10 et 1,36), revue PK 2026 (71 études, 2,59 fois, 37 études).
- Étiquette : contre-indications, grossesse, allaitement, biodisponibilité, demi-vie, sujets âgés, atteinte rénale.
- Cadrage « à discuter avec un médecin » respecté, sans conseil posologique personnel.

## Corrections demandées
Ajouter les interactions ci-dessus au champ sécurité FR et EN ; ajouter les mises en garde et facteurs de risque manquants ; préciser « par 1 mmol/L de LDL, effet de classe » pour la mortalité.

## Non vérifié
- Contenu de l'erratum 2018 de SPARCL (NEJMx180019).
- Textes intégraux (lecture des résumés seulement) ; étiquettes européennes.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.