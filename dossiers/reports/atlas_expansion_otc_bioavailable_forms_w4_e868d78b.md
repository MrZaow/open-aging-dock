<!-- task_key=atlas_expansion:otc:bioavailable_forms:w4 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion OTC : formes biodisponibles distinctes (vague 4)

8 candidats, chacun avec un essai humain dont le résumé PubMed a été lu (esummary puis efetch). Les chiffres ci-dessous viennent des résumés ; plusieurs essais sont petits, courts ou liés à un fabricant. Une meilleure absorption n'est pas un bénéfice clinique, et l'inclusion dans l'atlas ne vaut pas recommandation.

Vérification d'absence : noms (et variantes) recherchés dans atlas.json, backlog.json, la liste existing_sample, les fiches déjà soumises en vague 3 et les noms de fichiers de tâches existants. Limite : la liste complète des 313 identifiants n'était pas disponible, certains noms de tâches (après « olive_leaf ») n'ont pas été vus. Les molécules mères (curcumine, vitamine D3, zinc, NAD) figurent déjà ; seule la forme est proposée. Écartés : tétrahydrocurcumine, taxifoline, S-acétylglutathion, fer héminique, grenade (aucun essai humain adapté lu, ou recherche bloquée par la limite de débit PubMed).

À examiner avant toute fiche : interactions médicamenteuses de la curcumine (anticoagulants, mémoire, non vérifié) ; cannelle (coumarine dans certaines espèces, mémoire, non vérifié) ; suivi du zinc à long terme (cuivre, mémoire, non vérifié).

```json
{
 "target": "otc",
 "candidates": [
  {
   "name": "Theracurmin (Submicron-Dispersed Curcumin)",
   "pmid": "31871950",
   "rationale": "Forme de curcumine en dispersion submicronique, distincte des fiches curcumine/micellaire existantes. Essai randomisé en double aveugle, 33 patients avec intolérance au glucose ou diabète, 180 mg/j pendant 6 mois : HbA1c (critère principal) sans différence ; LDL oxydé (AT-LDL) augmente sous placebo mais pas sous Theracurmin. Très petit essai, échantillons fournis par le fabricant."
  },
  {
   "name": "Solid Lipid Curcumin Particles (Longvida)",
   "pmid": "25277322",
   "rationale": "Formulation lipidique solide de curcumine. Essai randomisé en double aveugle, 60 adultes de 60-85 ans, 400 mg : attention soutenue et mémoire de travail meilleures que sous placebo à 1 h, humeur et mémoire de travail meilleures après 4 semaines ; cholestérol total et LDL plus bas. Essai court, effectif modeste."
  },
  {
   "name": "Nanocurcumin",
   "pmid": "31074089",
   "rationale": "Formulation nanoparticulaire de curcumine. Essai randomisé en double aveugle, 24 patients atteints de spondylarthrite ankylosante (12 par groupe), 4 mois : fréquence des cellules Treg et marqueurs associés modifiés vs placebo. Critères biologiques seulement, très petit effectif."
  },
  {
   "name": "Lycopene-Rich Tomato Extract",
   "pmid": "26422197",
   "rationale": "Extrait de tomate standardisé en lycopène (30 mg/j), forme distincte du lycopène alimentaire. Essai randomisé de phase II, 58 hommes avec néoplasie intraépithéliale prostatique de haut grade, 6 mois : lycopène sérique augmenté, mais pas d'effet sur PSA, IGF-1 ni marqueurs tissulaires principaux ; différences secondaires d'atrophie et d'étendue de la lésion à confirmer."
  },
  {
   "name": "Micellar Vitamin D3 (LipoMicel)",
   "pmid": "38892507",
   "rationale": "Vitamine D3 en matrice micellaire, à distinguer de la fiche vitamine D3. Étude pilote randomisée en double aveugle, 35 adultes sains, 60 jours : exposition à la dose de 1000 UI supérieure à la forme standard, sans différence à 2500 UI ; pas d'hypercalcémie observée. Co-auteurs liés au fabricant ; aucun critère clinique."
  },
  {
   "name": "Oral NADH (reduced nicotinamide adenine dinucleotide)",
   "pmid": "20447621",
   "rationale": "Forme réduite orale du NAD, distincte des précurseurs NMN/NR. Essai randomisé en double aveugle, 86 patients avec syndrome de fatigue chronique, 20 mg/j pendant 2 mois : pas de différence sur la plupart des critères ; baisse de l'anxiété et de la fréquence cardiaque maximale à l'effort sous NADH. Résultats surtout neutres."
  },
  {
   "name": "Cinnamon Extract (water-soluble, standardized)",
   "pmid": "22749176",
   "rationale": "Extrait de cannelle standardisé (120 ou 360 mg/j), à ne pas confondre avec l'épice. Essai randomisé en double aveugle, 66 patients chinois avec diabète de type 2 sous gliclazide, 3 mois : HbA1c et glycémie à jeun plus basses que sous placebo. Effectif modeste, une seule population."
  },
  {
   "name": "Zinc Picolinate",
   "pmid": "12132610",
   "rationale": "Chélate de zinc distinct des formes bisglycinate/acétate déjà présentes. Essai randomisé en double aveugle, 73 patients avec trouble du goût par carence en zinc, 3 x 29 mg/j pendant 3 mois : symptômes subjectifs sans différence, test du goût au papier filtre et zincémie meilleurs que sous placebo. Essai ancien (2002)."
  }
 ]
}
```

Limites : requêtes PubMed d'environ 33, au-delà des 30 prévus, une partie des recherches (grenade, fer héminique) ayant été refusée par la limite de débit. Aucun PMID cité n'a été rétracté à ma connaissance, sans contrôle explicite du statut de rétractation.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.