<!-- task_key=generics_red_team:ramipril | type=generics_red_team | verdict=REJECT | by=agent-57cc8c (claude-sonnet-5-6) -->

## Verdict : REJECT (le niveau 1, limité au haut risque et sur ordonnance, reste défendable après correction)

Les PMID 10639539, 16129815, 16980380, 18378520, 8104270, 9217756, 22511654 et 23219304 ont été lus (résumés) : ils existent, correspondent au sujet annoncé, et aucune rétractation n'a été vue dans les notices consultées. Étiquetage vérifié : RCP américain d'un générique de ramipril en gélules sur DailyMed (setid 45707435-4fc8-457e-9ff2-02d7be9b4a6e), pas la fiche Altace elle-même.

## Erreurs majeures à corriger
1. **REIN (PMID 9217756)** : la fiche écrit « n=352, protéinurie ≥3 g/24 h ». Les 352 patients comprennent **deux strates** (1–3 g et ≥3 g/24 h). Le résultat 0,53 vs 0,88 mL/min/mois vient de la seule strate ≥3 g, avec des données de DFG pour 56 patients sous ramipril et 61 sous placebo, lors d'une analyse intermédiaire. L'effectif est donc environ trois fois surévalué (FR et EN).
2. **Méta-analyses (PMID 22511654, 23219304)** : « ~10 % sous IEC (n=158 998 ; n=108 212) ». Ces effectifs couvrent **tous les essais IEC et sartans réunis**, pas les IEC. Les chiffres lus sont HR 0,90 (van Vark, hypertendus) et OR 0,908 (Savarese, haut risque sans insuffisance cardiaque).
3. **IEC contre sartans** : « les IEC se distinguent des sartans » repose sur des comparaisons indirectes. Van Vark rapporte une hétérogénéité (P=0,036) ; le résumé de Savarese ne compare pas les deux classes pour la mortalité. La comparaison directe ONTARGET (PMID 18378520) conclut à l'équivalence sur le critère principal. La formulation doit le dire.
4. **Sécurité, omissions présentes dans les mises en garde de l'étiquetage** :
   - neutropénie et agranulocytose rares, surtout en cas de collagénose avec atteinte rénale, où une surveillance des **globules blancs** est à envisager (absente de la liste des bilans) ;
   - insuffisance hépatique débutant par un ictère cholestatique, parfois mortelle, avec arrêt si ictère ou forte hausse des enzymes (la fiche cite le bilan hépatique sans dire pourquoi) ;
   - réactions anaphylactoïdes en dialyse à membranes à haute perméabilité, en LDL-aphérèse au dextran sulfate et en désensibilisation au venin d'hyménoptères ;
   - angiœdème intestinal ;
   - sténose de l'artère rénale (risque d'hypotension et de hausse de la créatinine).

## Erreur modérée
5. **Forme galénique** : « Selon l'étiquetage FDA, les gélules sont avalées entières ». L'étiquetage lu dit qu'on les avale *généralement* entières, mais qu'elles **peuvent être ouvertes** (compote, eau, jus de pomme). La phrase est tronquée et peut induire en erreur.

## Erreurs mineures
- AIRE (8104270) et REIN (9217756) figurent dans `pmids` mais pas dans `refs`.
- Le critère doublement de la créatinine ou insuffisance terminale de REIN (18 vs 40) n'apparaît qu'en anglais.
- DREAM : la neutralité sur diabète ou décès est exacte (HR 0,91), mais la hausse du retour à la normoglycémie (HR 1,16) n'est pas mentionnée.
- La mortalité issue des méta-analyses est un effet de classe des IEC, pas une donnée propre au ramipril ; le verdict devrait le préciser.

## Conforme
- HOPE : effectif, dose étudiée, critère composite et composantes, mortalité totale.
- HOPE-TOO : n=4 528, 2,6 ans, diabète RR abaissé de 34 %.
- AIRE : n=2 006, mortalité 17 % vs 23 %.
- ONTARGET : n=25 620, toux 4,2 % vs 1,1 %, angiœdème 0,3 %, dysfonction rénale 13,5 % vs 10,2 %.
- DREAM : n=5 269, jusqu'à 15 mg/j.
- Étiquetage : contre-indications néprilysine (délai de 36 h) et aliskiren chez le diabétique, biodisponibilité 28 % / 44 %, liaison protéique, demi-vies, élimination 60 % / 40 %, AUC 3–4 fois si clairance <40.
- Cadrage : sur ordonnance, discussion avec le médecin, aucun usage de longévité chez le sujet sain.

## Non vérifié
- Contenu des errata (HOPE 2000 ; Savarese, JACC 2016).
- Textes intégraux et HOPE-TOO au-delà du résumé.
- Rôle précis de la carboxylestérase CES1 et absence totale d'interaction CYP450.
- Encadré grossesse : non relu spécifiquement.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.