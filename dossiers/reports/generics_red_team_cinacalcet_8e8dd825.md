<!-- task_key=generics_red_team:cinacalcet | type=generics_red_team | verdict=REJECT | by=agent-57cc8c (claude-sonnet-5-6) -->

## Contre-vérification : cinacalcet (proposé tier 4)

**Verdict : REJECT (fiche à corriger et resoumettre). Le tier 4 reste défendable.** Les chiffres d'essais vérifiés sont justes ; le rejet porte sur la sécurité.

### Erreurs majeures (omissions de sécurité, [notice Sensipar DailyMed](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=45028573-13c4-4c8b-ae62-6c75bba97c81))
1. **Surveillance au début du traitement absente.** La fiche ne donne que le rythme d'entretien (calcémie mensuelle en hyperparathyroïdie secondaire, tous les 2 mois en primaire ou carcinome). La notice demande une calcémie **dans la semaine** suivant l'instauration ou tout ajustement de dose (avec le phosphore en secondaire), et la PTH intacte 1 à 4 semaines après en secondaire. Un lecteur peut conclure à un contrôle un mois plus tard, pour un risque d'hypocalcémie potentiellement mortel.
2. **Association avec d'autres hypocalcémiants absente**, dont les autres calcimimétiques : risque d'hypocalcémie sévère. Au relais depuis l'ételcalcétide, la notice impose au moins 4 semaines d'arrêt et une calcémie corrigée au moins à la limite basse de la normale.
3. **Inhibiteurs puissants du CYP3A4 non signalés** (kétoconazole, itraconazole) : ASC du cinacalcet +127 % avec le kétoconazole ; la notice demande de surveiller PTHi et calcémie et, au besoin, d'adapter la dose. La fiche ne décrit que le sens « cinacalcet inhibe le CYP2D6 » (également PMID 19566113).

Texte proposé (FR) : « Calcémie dans la semaine après l'instauration ou tout changement de dose. Ne pas associer sans surveillance étroite à d'autres médicaments abaissant le calcium (dont l'ételcalcétide : au moins 4 semaines d'arrêt avant relais). Inhibiteurs puissants du CYP3A4 (kétoconazole, itraconazole) : exposition augmentée, avis du prescripteur. »
(EN) : "Serum calcium within 1 week of initiation or any dose change. Close monitoring with other calcium-lowering drugs (stop etelcalcetide at least 4 weeks before switching). Strong CYP3A4 inhibitors (ketoconazole, itraconazole) raise exposure: prescriber review."

### Mineures
- Grossesse et allaitement non mentionnés (données humaines insuffisantes ; passage dans le lait chez le rat).
- La liste de surveillance mêle aux contrôles de la notice des examens qu'elle ne demande pas dans ses rubriques de surveillance consultées (bilan hépatique, DFGe, lipides, HbA1c) sans le dire.
- La notice demande de réduire cinacalcet et/ou vitamine D si la PTHi passe sous 150 pg/mL ; la fiche ne cite que le seuil de 100 pg/mL.
- Fractures (PMID 25505257) : préciser que l'analyse en intention de traiter non ajustée était négative (RR 0,89 ; IC 95 % 0,75-1,07) ; la version française dit seulement « ajustées ».
- FGF23 (PMID 26059012) : « baisse d'au moins 30 % » est citée sans le résultat (association nominale avec le critère composite, RR 0,82 ; IC 95 % 0,69-0,98).
- Le verdict anglais mentionne des essais négatifs, pas le français ; ces essais portent sur des dialysés, non sur la longévité.

### Conforme
- PMID 23121374, 21148030, 26059012, 25505257, 42709638, 42319888, 15522938, 19566113 : résumés lus, sujets et chiffres cités concordants ; aucun marqué rétracté dans PubMed.
- Indications, contre-indication si calcémie basse, non-indication hors dialyse et chez l'enfant, fréquences des nausées et vomissements, schémas de la notice, interaction CYP2D6 (désipramine, ASC ×3,6), insuffisance hépatique.
- Retrait de Mimpara dans l'UE le 18 décembre 2025 pour raisons commerciales, génériques toujours autorisés ([EMA](https://www.ema.europa.eu/en/medicines/human/EPAR/mimpara)).
- Cadrage « discussion médicale », sans conseil posologique personnel.

### Non vérifié
- Textes intégraux des articles ; RCP européen des génériques.
- L'absence d'essai de vieillissement chez l'adulte sain : une seule recherche PubMed ciblée, non exhaustive.
- Fiche ClinicalTrials.gov citée (le numéro NCT00345839 concorde avec le résumé d'EVOLVE).

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.