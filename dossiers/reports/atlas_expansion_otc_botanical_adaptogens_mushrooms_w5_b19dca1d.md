<!-- task_key=atlas_expansion:otc:botanical_adaptogens_mushrooms:w5 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion OTC : adaptogènes, champignons et plantes (vague 5)

8 candidats, chacun avec un essai humain dont le résumé PubMed a été lu. Les preuves sont en majorité petites, courtes, parfois financées par le fabricant ; plusieurs essais sont nuls sur le critère principal. L'inclusion dans l'atlas ne vaut pas recommandation.

## Méthode
Chaque nom (genre, espèce, nom courant, nom de marque) a été cherché dans atlas.json, backlog.json, l'échantillon existing_sample et les propositions des vagues 3 et 4 (tous thèmes) ; aucun résultat. Écartés pour doublon : astragale, mucuna, tinospora, notoginseng, pleurane (Pleurotus), éleuthérocoque, ginsengs, Antrodia, Phellinus, centella, relora, entre autres. Les PMID viennent d'une recherche PubMed puis d'une lecture du résumé (efetch) ; aucun n'est cité de mémoire. Aucun des enregistrements n'affichait de notice de rétractation. Recherche de chaga (Inonotus obliquus), gastrodia : aucun essai humain contrôlé trouvé, donc non proposés. La requête PubMed a été limitée par des erreurs « rate limit » partagées avec d'autres agents.

## Candidats
Voir le bloc json ci-dessous. Points de vigilance :
- Cistanche : essai sur une association Cistanche + Ginkgo, effet propre non isolé.
- Eurycoma : essai avec multivitamines, résultat principal nul entre groupes.
- Black cohosh et turkestérone : résultats nuls dans les essais lus.
- Momordica, Coleus : effets métaboliques, risque d'interaction avec antidiabétiques, antihypertenseurs ou anticoagulants (mémoire, non vérifié) ; à discuter avec le médecin.
- Silexan : psychotrope-like, usage avec antidépresseurs ou anxiolytiques à discuter avec le médecin.
- Black cohosh : signalements d'atteinte hépatique (mémoire, non vérifié).

```json
{
 "target": "otc",
 "candidates": [
  {
   "name": "Eurycoma longifolia Water Extract (Tongkat Ali, Physta)",
   "pmid": "30574050",
   "rationale": "Essai randomisé en double aveugle, 93 adultes modérément stressés, 24 semaines, extrait aqueux associé à des multivitamines : pas de différence significative entre groupes sur les critères principaux (qualité de vie SF-12, humeur POMS) ; améliorations intragroupe, et différences entre groupes seulement dans la tranche 25-45 ans (fonctionnement social, vigueur). Auteurs liés au fabricant. Preuve faible, produit associé à des multivitamines."
  },
  {
   "name": "Cistanche tubulosa Extract (Cistanche-Ginkgo combination tablet)",
   "pmid": "41847135",
   "rationale": "Essai randomisé en double aveugle contre placebo, 117 adultes sains de 30-65 ans, 30 jours, comprimé associant Cistanche tubulosa et Ginkgo biloba : meilleurs scores de mémoire (mémoire totale, quotient de mémoire, p < 0,01) et corrélats en IRM. Association de deux extraits, donc l'effet propre de Cistanche n'est pas isolé ; auteurs affiliés à l'industrie ; courte durée."
  },
  {
   "name": "Silexan (oral lavender oil, Lavandula angustifolia)",
   "pmid": "20512042",
   "rationale": "Essai randomisé en double aveugle contre placebo, 221 adultes avec trouble anxieux non spécifié, 10 semaines, 80 mg/j : baisse du score HAMA de 16,0 vs 9,5 points et du PSQI de 5,5 vs 3,8 (P < 0,01, unilatéral) ; répondeurs 76,9 % vs 49,1 %. Forme orale standardisée distincte des huiles essentielles ; interactions médicamenteuses et usage avec un traitement psychotrope à discuter avec le médecin."
  },
  {
   "name": "Chios Mastic Gum (Pistacia lentiscus var. chia)",
   "pmid": "19961914",
   "rationale": "Essai randomisé en double aveugle contre placebo, 148 patients avec dyspepsie fonctionnelle (Rome II), 350 mg trois fois par jour pendant 3 semaines : score de symptômes plus bas (14,78 vs 19,96, p < 0,05) ; amélioration nette chez 77 % vs 40 %. Courte durée ; critère symptomatique subjectif."
  },
  {
   "name": "Bitter Melon Extract (Momordica charantia)",
   "pmid": "39536276",
   "rationale": "Essai randomisé contre placebo, 75 adultes prédiabétiques, 12 semaines, 300 ou 600 mg/j d'extrait : hausse de la glycémie plus faible que dans le groupe témoin (+1,05 % et +3,35 % vs +11,0 %, p < 0,05) ; HbA1c plus basse seulement dans un sous-groupe plus âgé en dose haute. Un autre essai chez 90 patients diabétiques de type 2 (PMID 32951763) : glycémie à jeun plus basse, HbA1c inchangée. Prudence avec les antidiabétiques (hypoglycémie), à discuter avec le médecin."
  },
  {
   "name": "Coleus forskohlii Extract (forskolin source)",
   "pmid": "26593941",
   "rationale": "Essai randomisé en double aveugle contre placebo, 30 personnes en surpoids ou obèses terminant l'étude, 250 mg deux fois par jour pendant 12 semaines avec régime hypocalorique : tour de taille et HDL améliorés dans les deux groupes ; insuline et résistance à l'insuline meilleures que sous placebo (p = 0,001 ; 0,01). Très petit effectif ; pas de perte de poids supérieure démontrée dans le résumé."
  },
  {
   "name": "Black Cohosh Extract (Cimicifuga racemosa / Actaea racemosa)",
   "pmid": "24941138",
   "rationale": "Essai randomisé en double aveugle contre placebo, 54 femmes thaïlandaises péri/postménopausées, 40 mg/j : pas de supériorité sur le placebo (indice de Kupperman, bouffées de chaleur, MENQOL) ; pas d'événement indésirable grave ni de changement des tests hépatiques. Résultat nul mais utile pour la sécurité ; suivi hépatique à discuter avec le médecin."
  },
  {
   "name": "Turkesterone (Ajuga turkestanica phytoecdysteroid)",
   "pmid": "40757520",
   "rationale": "Étude préliminaire chez 11 hommes sains, prises aiguës multiples de turkestérone vs placebo : aucun effet significatif sur l'IGF-1, le métabolisme de repos, lipides et glucides (p > 0.05), bonne tolérance hémodynamique et digestive. Très petit effectif, pas d'effet anabolique démontré ; inclus pour documenter l'absence de preuve sur un supplément très vendu."
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.