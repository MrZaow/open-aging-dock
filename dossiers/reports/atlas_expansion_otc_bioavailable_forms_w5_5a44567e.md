<!-- task_key=atlas_expansion:otc:bioavailable_forms:w5 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion OTC : formes biodisponibles distinctes (vague 5)

8 candidats, chacun avec un PMID dont le résumé PubMed a été lu (esummary pour le sujet, efetch pour le texte). Les chiffres viennent des résumés ; le texte intégral n'a pas été lu.

**Méthode anti-doublon** : recherche des noms et synonymes (BCM-95, CurQfen, heme iron, hydroxyapatite/MCHC, Polypodium/Fernblock, nicotinamide/niacinamide, fucoidan, colostrum, Cissus, mulberry, Ester-C, S-acetyl glutathione) dans atlas.json, backlog.json, existing_sample, et les noms des vagues 3 et 4 (champ report_md de tous les thèmes OTC et Rx) ainsi que les fichiers déjà envoyés. Écartés car déjà cités ou traités : S-acétyl-glutathion (mentionné dans la fiche glutathion liposomal), Ester-C (cité dans les fiches vitamine C liposomale), curcumine cyclodextrine (cité dans la fiche curcumine micellaire). Écarté faute de preuve solide : Cissus quadrangularis (seulement des associations), extrait de feuille de mûrier (seulement des matrices lait + maïs).

```json
{
 "target": "otc",
 "candidates": [
  {
   "name": "Curcumin-Essential Oil Complex (BCM-95 / Biocurcumax)",
   "pmid": "20046768",
   "rationale": "Curcuminoïdes reconstitués avec les huiles essentielles de curcuma, forme distincte de la curcumine micellaire, phytosome, Theracurmin, Longvida et nanocurcumine déjà couverts. Étude pilote croisée chez des volontaires humains : biodisponibilité relative d'environ 6,93 fois celle de la curcumine standard et 6,3 fois celle de la formule curcumine-lécithine-pipérine. Effectif très faible, fabricant auteur, paramètre pharmacocinétique seulement."
  },
  {
   "name": "Curcumin-Galactomannan Complex (CurQfen)",
   "pmid": "39081970",
   "rationale": "Curcumine formulée avec un galactomannane de fenugrec, forme distincte des autres curcumines de l'atlas. Essai randomisé en double aveugle, 3 bras, 48 adultes atteints de démence modérée d'origine Alzheimer, 6 mois : MMSE, échelle locomotrice GLFS et biomarqueurs (BDNF, Aβ42, tau, IL-6, TNF-α) améliorés versus placebo et curcumine standard. Petit effectif, auteurs salariés du fabricant, une seule équipe."
  },
  {
   "name": "Heme Iron Polypeptide (HIP)",
   "pmid": "40803493",
   "rationale": "Fer héminique, voie d'absorption distincte du bisglycinate ferreux et du fer sucrosomial déjà dans l'atlas. Essai randomisé, 208 nourrissons gambiens anémiques, 84 jours, HIP versus sulfate ferreux : hémoglobine et ferritine sans différence, mais fer sérique, saturation de la transferrine et récepteur soluble de la transferrine meilleurs sous HIP (critères secondaires). Population pédiatrique : extrapolation aux adultes âgés non établie."
  },
  {
   "name": "Microcrystalline Hydroxyapatite (MCH/MCHC, calcium)",
   "pmid": "25274192",
   "rationale": "Calcium sous forme d'hydroxyapatite microcristalline, distinct du calcium générique de l'atlas. Essai randomisé, 100 femmes ménopausées (âge moyen 71 ans), 3 mois : la calcémie ionisée augmente moins qu'avec citrate ou carbonate, tandis que la baisse des marqueurs de remodelage osseux (CTX, P1NP) est comparable. Critères intermédiaires, pas de fractures ; hausse du phosphate et du produit calcium-phosphate à surveiller."
  },
  {
   "name": "Polypodium leucotomos Extract (oral photoprotection)",
   "pmid": "41182568",
   "rationale": "Extrait standardisé de fougère, photoprotection orale, absent de l'atlas (une simple mention dans une fiche d'orange sanguine). Essai intra-individuel non randomisé, 47 volontaires sains, 30 jours : dose érythémale minimale +29 % (p = 0,00018) sous PL, sans effet mesurable sur les dimères de thymine ; la nicotinamide testée dans la même étude n'a pas protégé contre l'érythème. Non randomisé, UVB à bande étroite uniquement."
  },
  {
   "name": "Nicotinamide (niacinamide, vitamin B3 amide)",
   "pmid": "26488693",
   "rationale": "Forme amide de la vitamine B3, distincte de NMN/NR et de la niacine. Essai de phase 3 randomisé en double aveugle, 386 adultes à haut risque de cancers cutanés non mélanocytaires, 12 mois : nouveaux cancers cutanés non mélanocytaires −23 % (IC95 % 4 à 38 ; p = 0,02), kératoses actiniques réduites, aucun bénéfice après l'arrêt. Population sélectionnée ; un essai de photoprotection chez volontaires sains (PMID 41182568) n'a pas retrouvé d'effet sur l'érythème."
  },
  {
   "name": "Oligo-Fucoidan (low-molecular-weight brown seaweed fucoidan)",
   "pmid": "41124892",
   "rationale": "Polysaccharide sulfaté d'algue brune, absent de l'atlas (seul le fucoxanthine est au backlog, molécule différente). Essai randomisé en double aveugle, 60 adultes de 60 ans et plus, 12 semaines : force de préhension et test de marche de 6 minutes améliorés versus placebo, sans changement de masse musculaire. Petit effectif, financement partiel du fabricant, durée courte."
  },
  {
   "name": "Bovine Colostrum Protein Fraction (MaolactinGI)",
   "pmid": "43030189",
   "rationale": "Fraction protéique de colostrum bovin, absente de l'atlas. Essai randomisé en double aveugle, 3 bras, 90 adultes avec gêne digestive haute, 8 semaines d'intervention : score GSRS total et qualité de vie digestive (DQLQ) améliorés avec la dose haute versus placebo, richesse microbienne préservée (Chao1). Adultes de tous âges, produit propriétaire, critères symptomatiques."
  }
 ]
}
```

Limites : environ 20 requêtes PubMed ; trois n'ont rien renvoyé (limite de débit ou syntaxe) et ont été relancées ou abandonnées. Rétractation non contrôlée explicitement. Plusieurs essais sont financés ou rédigés par le fabricant ou portent sur de petits effectifs ; aucun conseil de dose n'est donné ici, les régimes cités sont ceux des essais.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.