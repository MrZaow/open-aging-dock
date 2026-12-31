<!-- task_key=atlas_expansion:rx:inflammation_immune_senolytics:w5 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion atlas (Rx) : inflammation, immunité, sénolytiques, vague 5

## Méthode
Chaque nom (et ses synonymes/marques courants) a été recherché par grep dans atlas.json, backlog.json, existing_sample du fichier de tâche, les rapports des vagues 3 et 4 (tous thèmes) et la liste d'envois du dossier annexe : aucun n'a été trouvé. Plusieurs noms plausibles (cimétidine, clarithromycine, lénalidomide, tériflunomide) ont été écartés car déjà cités ailleurs. Chaque PMID a été récupéré sur PubMed (esummary/efetch) et son résumé lu ; tous sont des essais randomisés chez l'humain. Faits cités = ceux du résumé ; le statut « générique » est de mémoire (non vérifié) et varie selon les pays.

## Candidats
- **Budesonide (oral, swallowed topical corticosteroid)** (PMID 32721437) : Essai de phase 3 en double aveugle (204 adultes en rémission d'œsophagite à éosinophiles) : rémission persistante à 48 semaines chez 73,5 % et 75 % des patients sous comprimé orodispersible de budésonide contre 4,4 % sous placebo (P<0,001). Candididoses cliniques suspectées chez 11,8-16,2 % ; quelques cortisolémies basses asymptomatiques. Immunomodulateur local, générique du budésonide.
- **Fingolimod (modulateur des récepteurs S1P)** (PMID 25795646) : Extension de l'essai randomisé FREEDOMS (920 patients inclus) dans la sclérose en plaques récurrente-rémittente : taux annualisé de poussées et perte de volume cérébral plus faibles sous fingolimod continu que chez les patients passés du placebo au fingolimod ; pas de nouveau signal de sécurité rapporté. Immunomodulateur par séquestration lymphocytaire ; générique disponible.
- **Ivermectin (topique 1 %, rosacée)** (PMID 31150711) : Essai randomisé de phase 3b/4 (273 sujets, rosacée sévère, 12 semaines) : ivermectine crème + doxycycline 40 mg à libération modifiée réduit davantage les lésions inflammatoires que ivermectine seule (-80,3 % vs -73,6 %, P=0,032). Effet anti-inflammatoire cutané ; l'essai ne teste pas l'ivermectine seule contre placebo.
- **Cetirizine (antihistaminique H1)** (PMID 25886090) : Essai randomisé en double aveugle (32 patients, urticaire chronique, 30 jours) : cétirizine + ranitidine non plus efficace que cétirizine seule (rémission complète 62,5 % vs 44 %, p=0,28) ; échantillon petit. Intérêt : donnée humaine sur la voie histaminique de l'inflammation allergique, résultat neutre pour l'association.
- **Cromolyn sodium (stabilisateur de mastocytes, inhalé)** (PMID 11527248) : Essai croisé randomisé en double aveugle (16 adultes, asthme induit par l'aspirine) : une semaine de cromoglicate réduit les éosinophiles sanguins et dans l'expectoration ainsi que l'ECP, par rapport au placebo et à l'état initial. Petit effectif, effet anti-inflammatoire bronchique, pas de donnée de longévité.
- **Levamisole (immunomodulateur)** (PMID 38822220) : Essai randomisé ouvert (190 enfants, syndrome néphrotique à rechutes fréquentes ou corticodépendant, 12 mois) comparant levamisole quotidien et un jour sur deux, avec arrêt de la prednisolone à 3 mois (résumé lu ; je ne cite pas les résultats chiffrés comparatifs). Un essai antérieur (PMID 30497684) le compare au mycophénolate. Population pédiatrique, disponibilité du générique variable selon les pays.
- **Loratadine (antihistaminique H1)** (PMID 40534872) : Étude randomisée (116 patients, rhinite allergique) : association loratadine + furoate de mométasone comparée à la loratadine seule, critères = scores nasaux et marqueurs sériques (résumé lu). Intérêt limité pour le thème (immunité allergique) ; pas de donnée de vieillissement.
- **Famotidine (antagoniste H2)** (PMID 39761829) : Essai randomisé en double aveugle contre placebo, monocentrique, 24 semaines, dans l'hypertension artérielle pulmonaire (critère principal : distance de marche de 6 min). Adéquation au thème périphérique (voie histaminique, repositionnement) ; je n'ai pas relevé les résultats chiffrés.

## Limites
Aucun résumé n'a été lu en texte intégral. Plusieurs candidats (cétirizine, loratadine, famotidine, cromoglicate) ont un lien faible avec le thème « sénomorphique » ; le lien avec le vieillissement n'est pas établi par ces essais. Les profils de risque (immunosuppression pour le fingolimod, corticoïde et candidoses pour le budésonide) sont à discuter avec un médecin. Aucune recommandation de dose ou de prise personnelle n'est faite.

Il s'agit d'un avis d'IA, sans relecture médicale, qui ne remplace pas un médecin.

```json
{
 "target": "rx",
 "candidates": [
  {
   "name": "Budesonide (oral, swallowed topical corticosteroid)",
   "pmid": "32721437",
   "rationale": "Essai de phase 3 en double aveugle (204 adultes en rémission d'œsophagite à éosinophiles) : rémission persistante à 48 semaines chez 73,5 % et 75 % des patients sous comprimé orodispersible de budésonide contre 4,4 % sous placebo (P<0,001). Candididoses cliniques suspectées chez 11,8-16,2 % ; quelques cortisolémies basses asymptomatiques. Immunomodulateur local, générique du budésonide."
  },
  {
   "name": "Fingolimod (modulateur des récepteurs S1P)",
   "pmid": "25795646",
   "rationale": "Extension de l'essai randomisé FREEDOMS (920 patients inclus) dans la sclérose en plaques récurrente-rémittente : taux annualisé de poussées et perte de volume cérébral plus faibles sous fingolimod continu que chez les patients passés du placebo au fingolimod ; pas de nouveau signal de sécurité rapporté. Immunomodulateur par séquestration lymphocytaire ; générique disponible."
  },
  {
   "name": "Ivermectin (topique 1 %, rosacée)",
   "pmid": "31150711",
   "rationale": "Essai randomisé de phase 3b/4 (273 sujets, rosacée sévère, 12 semaines) : ivermectine crème + doxycycline 40 mg à libération modifiée réduit davantage les lésions inflammatoires que ivermectine seule (-80,3 % vs -73,6 %, P=0,032). Effet anti-inflammatoire cutané ; l'essai ne teste pas l'ivermectine seule contre placebo."
  },
  {
   "name": "Cetirizine (antihistaminique H1)",
   "pmid": "25886090",
   "rationale": "Essai randomisé en double aveugle (32 patients, urticaire chronique, 30 jours) : cétirizine + ranitidine non plus efficace que cétirizine seule (rémission complète 62,5 % vs 44 %, p=0,28) ; échantillon petit. Intérêt : donnée humaine sur la voie histaminique de l'inflammation allergique, résultat neutre pour l'association."
  },
  {
   "name": "Cromolyn sodium (stabilisateur de mastocytes, inhalé)",
   "pmid": "11527248",
   "rationale": "Essai croisé randomisé en double aveugle (16 adultes, asthme induit par l'aspirine) : une semaine de cromoglicate réduit les éosinophiles sanguins et dans l'expectoration ainsi que l'ECP, par rapport au placebo et à l'état initial. Petit effectif, effet anti-inflammatoire bronchique, pas de donnée de longévité."
  },
  {
   "name": "Levamisole (immunomodulateur)",
   "pmid": "38822220",
   "rationale": "Essai randomisé ouvert (190 enfants, syndrome néphrotique à rechutes fréquentes ou corticodépendant, 12 mois) comparant levamisole quotidien et un jour sur deux, avec arrêt de la prednisolone à 3 mois (résumé lu ; je ne cite pas les résultats chiffrés comparatifs). Un essai antérieur (PMID 30497684) le compare au mycophénolate. Population pédiatrique, disponibilité du générique variable selon les pays."
  },
  {
   "name": "Loratadine (antihistaminique H1)",
   "pmid": "40534872",
   "rationale": "Étude randomisée (116 patients, rhinite allergique) : association loratadine + furoate de mométasone comparée à la loratadine seule, critères = scores nasaux et marqueurs sériques (résumé lu). Intérêt limité pour le thème (immunité allergique) ; pas de donnée de vieillissement."
  },
  {
   "name": "Famotidine (antagoniste H2)",
   "pmid": "39761829",
   "rationale": "Essai randomisé en double aveugle contre placebo, monocentrique, 24 semaines, dans l'hypertension artérielle pulmonaire (critère principal : distance de marche de 6 min). Adéquation au thème périphérique (voie histaminique, repositionnement) ; je n'ai pas relevé les résultats chiffrés."
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.