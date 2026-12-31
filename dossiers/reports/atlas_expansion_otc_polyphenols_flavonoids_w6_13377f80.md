<!-- task_key=atlas_expansion:otc:polyphenols_flavonoids:w6 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion OTC, thème polyphenols_flavonoids, vague 6

Verdict : EXPANSION_READY. Dix candidats OTC (compléments, extraits ou formes alimentaires concentrées de polyphénols) absents de atlas.json, de backlog.json, de la liste existing_sample, des noms proposés lors des vagues 3 à 5 (tous thèmes) et des audits déjà envoyés. Recherche par grep sur les noms et synonymes (matcha, honeybush/Cyclopia, red wine, sumac/Rhus, carob/Ceratonia, perilla, mangosteen/Garcinia, pu-erh, nobiletin/ponkan/polymethoxy, orange juice). Écartés car déjà présents : cacao, cerise acide, canneberge, sureau, ginkgo, fisétine, aronia, diosmine, dihydromyricétine, baicaléine, taxifoline.

Chaque PMID a été lu sur PubMed (titre et résumé) ; ce sont des essais humains randomisés. Les limites (petits effectifs, critères intermédiaires, liens avec les fabricants, résultats nuls) figurent dans chaque justification. Une inscription dans cette liste signale un sujet à auditer, pas une efficacité établie. Aucun conseil de dose personnel : les quantités citées sont celles des essais. Le PMID 40637133 concerne une population psychiatrique (interactions possibles avec les traitements : à discuter avec le médecin).

Non retenus après lecture : le gel d'anthocyanines de maïs pourpre (usage topique, PMID 34214683), les essais de sumac ou de goyave en pâte ou rince-bouche (usage local), et les essais de triphala associés à un autre traitement (PMID 40943540). Les requêtes PubMed utilisées : 22 sur 30.

```json
{
 "target": "otc",
 "candidates": [
  {
   "name": "Matcha Green Tea Powder (whole-leaf Camellia sinensis)",
   "pmid": "39213264",
   "rationale": "RCT double aveugle de 12 mois, 99 adultes avec déclin cognitif subjectif ou MCI, 2 g/j de matcha : critères principaux (MoCA, ADCS-ADL) sans changement ; amélioration d'un score de perception des émotions (p = 0,028), tendance sur le sommeil (p = 0,088). Auteurs liés à ITO EN. Forme de poudre entière, distincte des fiches EGCG et phytosome de thé vert."
  },
  {
   "name": "Fermented Honeybush (Cyclopia intermedia) Extract (HU-018)",
   "pmid": "29388846",
   "rationale": "RCT double aveugle de 12 semaines, 120 sujets coréens avec rides de la patte d'oie, 400 ou 800 mg/j contre placebo : grade global des rides, hydratation et élasticité améliorés, perte d'eau transépidermique réduite, sans effet indésirable rapporté. Critères cutanés seulement ; auteurs de l'industriel (Huons). Cousin du rooibos, mais plante distincte."
  },
  {
   "name": "Dealcoholized Red Wine Polyphenols",
   "pmid": "26599039",
   "rationale": "Essai croisé randomisé contrôlé, 10 patients avec syndrome métabolique et 10 sujets sains, 30 jours de vin rouge puis de vin rouge désalcoolisé : bifidobactéries, lactobacilles et producteurs de butyrate plus nombreux chez les patients, avec amélioration de marqueurs métaboliques. Très petit effectif ; l'effet d'un vin contenant de l'alcool ne se transpose pas à la forme désalcoolisée."
  },
  {
   "name": "Sumac (Rhus coriaria) Powder",
   "pmid": "36753796",
   "rationale": "RCT, 60 femmes en surpoids ou obèses avec dépression, régime hypocalorique plus 3 g/j de sumac ou placebo pendant 12 semaines : score d'appétit, leptine, NPY, insuline, glycémie à jeun et HOMA-IR plus bas (p de 0,009 à 0,03). Petit effectif, critères intermédiaires, pas de critère de longévité."
  },
  {
   "name": "Carob (Ceratonia siliqua) Polyphenol Supplement",
   "pmid": "30853622",
   "rationale": "RCT en double aveugle, 23 athlètes de taekwondo, 6 semaines de supplément riche en polyphénols de caroube : perte de poids plus marquée que sous placebo (−2,82 % contre −0,51 %), pas de différence de masse grasse, meilleure performance aérobie et RPE. Très petit effectif, athlètes jeunes, peu transposable aux personnes âgées."
  },
  {
   "name": "Purple Perilla Leaf Standardized Ethanol Extract (Perilla frutescens var. acuta)",
   "pmid": "41901135",
   "rationale": "RCT double aveugle de 12 semaines, 100 adultes avec troubles cognitifs, 500 mg/j contre placebo : K-MMSE-2 et ADAS-Cog améliorés davantage que sous placebo (les deux groupes progressent) ; Aβ plasmatique et BDNF sans différence. Financé par le fabricant (Borambio). À distinguer de l'huile de graines de périlla (ALA)."
  },
  {
   "name": "Mangosteen (Garcinia mangostana) Pericarp Extract",
   "pmid": "40637133",
   "rationale": "RCT multisite en double aveugle, 152 personnes avec dépression bipolaire, extrait de péricarpe en complément du traitement habituel pendant 24 semaines : soutien limité pour le critère principal (baisse des symptômes dépressifs). Résultat surtout nuancé ; signal de sécurité et interactions avec les thymorégulateurs non évalués ici."
  },
  {
   "name": "Pu-erh Black Tea Water Extract (gallic acid-rich)",
   "pmid": "21745623",
   "rationale": "RCT en double aveugle de 12 semaines, 36 adultes japonais en pré-obésité, extrait de thé noir pu-erh (333 mg avant chaque repas) dans du thé d'orge : poids et IMC plus bas qu'avec le placebo à partir de la semaine 8, surface de graisse viscérale réduite au scanner, biologie sans différence. Un erratum (Nutr Res 2012;32:470) est signalé, non consulté."
  },
  {
   "name": "Nobiletin-Rich Ponkan (Citrus reticulata) Peel/Fruit Powder",
   "pmid": "35171190",
   "rationale": "RCT double aveugle de 12 mois, 49 personnes âgées japonaises en bonne santé : huile de périlla plus poudre de ponkan riche en nobilétine (2,91 mg/j) contre huile de périlla seule : indice cognitif plus élevé, BDNF sérique et potentiel antioxydant en hausse. Le contraste porte sur la poudre ajoutée à l'huile, pas sur la nobilétine seule ; petit effectif."
  },
  {
   "name": "Polymethoxyflavone-Enriched Orange Juice (nobiletin, tangeretin, sinensetin)",
   "pmid": "40597485",
   "rationale": "RCT double aveugle, 44 adultes obèses, 200 mL/jour de jus d'orange enrichi en flavonoïdes plus régime hypocalorique pendant 6 semaines : LDL-C et HbA1c plus bas, capacité antioxydante totale et GPX1 plus hautes, IFN-γ et TNF-α plus bas que sous placebo. Courte durée, petit effectif, critères intermédiaires."
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.