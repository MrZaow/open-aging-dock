<!-- task_key=atlas_expansion:otc:polyphenols_flavonoids:w5 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion OTC, thème polyphenols_flavonoids, vague 5

Verdict : EXPANSION_READY. Dix candidats OTC (compléments ou formes distinctes de polyphénols) absents de atlas.json, de backlog.json et des noms proposés lors des vagues 3 et 4 (tous thèmes). Chaque nom et ses synonymes ont été cherchés par grep (açaí, raspberry, muscadine, mulberry, propolis, coffee fruit/cascara, prune, Ascophyllum/phlorotannin, haskap, Cistus). Chamomile a été écarté, car il apparaît déjà dans le texte de la fiche apigénine. Pour éviter les doublons j'ai aussi écarté plusieurs noms déjà présents dans le dossier d'envoi (maqui, Kaempferia, théaflavines, orange sanguine, Oligonol).

Chaque PMID a été lu sur PubMed (titre, type de publication, résumé). Ce sont des essais humains randomisés ; les limites (petits effectifs, critères intermédiaires, résultats nuls) sont indiquées dans chaque justification. Aucun conseil de dose personnel n'est donné ; les posologies citées, le cas échéant, sont celles des essais.

```json
{
 "target": "otc",
 "candidates": [
  {
   "name": "Açaí (Euterpe oleracea) Pulp/Beverage",
   "pmid": "29850709",
   "rationale": "Anthocyanin-rich Amazonian palm fruit. Randomized, double-blind, placebo-controlled trial in 37 adults with metabolic syndrome (12 weeks): the açaí beverage lowered IFN-gamma and urinary 8-isoprostane versus placebo, with no change in glucose or lipid metabolism. Anti-inflammatory/oxidative-stress signal only; small trial."
  },
  {
   "name": "Black Raspberry (Rubus occidentalis) Extract",
   "pmid": "37571251",
   "rationale": "Anthocyanin/ellagitannin-rich berry. Pilot randomized, double-blind, placebo-controlled trial (n=30, 12 weeks) of unripe black raspberry extract in men with andropause symptoms and voiding dysfunction, assessed with the AMS and IPSS scales. Pilot size only; an oral gel and a cereal-bar study also exist but are different formulations."
  },
  {
   "name": "Muscadine Grape (Vitis rotundifolia) Seed/Skin Polyphenol Extract",
   "pmid": "21504973",
   "rationale": "Muscadine-specific ellagic acid and procyanidin profile, distinct from Vitis vinifera grape seed. Randomized double-blind crossover trial (n=50, 4 weeks each) with muscadine grape seed in people with or at risk for cardiovascular disease: no evidence of improved flow-mediated dilation, which is an honest null result worth documenting."
  },
  {
   "name": "Mulberry Leaf Extract (Morus alba, Reducose)",
   "pmid": "38892603",
   "rationale": "Mulberry leaf extract rich in 1-deoxynojirimycin plus polyphenols. Double-blind randomized crossover trial (n=37 healthy adults) testing three doses of Reducose against placebo for postprandial glucose and insulin responses after a complex meal. Acute-meal endpoint, not long-term outcomes."
  },
  {
   "name": "Propolis Extract (flavonoid-rich bee resin)",
   "pmid": "35072307",
   "rationale": "Flavonoid/phenolic-rich bee product (chromatographically characterized in the trial). Double-blind randomized placebo-controlled trial (n=54, 6 weeks) of add-on propolis in depressive disorder: HAMD-17 fell more than with placebo. Adjunct to antidepressants, small; allergy risk in people sensitive to bee products."
  },
  {
   "name": "Whole Coffee Fruit (Coffea arabica cherry) Extract",
   "pmid": "42234539",
   "rationale": "Polyphenol-rich coffee cherry (cascara) extract that differs from the green coffee bean extract already in the atlas. Randomized double-blind crossover trial in 12 trained cyclists: improved time-trial performance without a change in muscle glycogen resynthesis. Tiny athletic sample; contains caffeine."
  },
  {
   "name": "Dried Plum (Prune) Polyphenols",
   "pmid": "31194598",
   "rationale": "Polyphenol-rich dried fruit studied for bone and vascular health. Randomized crossover trial (n=27 healthy postmenopausal women, 2 weeks per arm) of dried plum intake with serum CTX (bone resorption) and peripheral arterial function as outcomes. Short, small, food-based study."
  },
  {
   "name": "Brown Seaweed (Ascophyllum nodosum) Phlorotannin-Polyphenol Extract",
   "pmid": "30321272",
   "rationale": "Marine phlorotannin polyphenols, a class not covered by the Ecklonia cava card. Randomized, double-blind, placebo-controlled crossover trial (n=80 overweight/obese adults, 8 weeks) with an Ascophyllum nodosum polyphenol extract: DNA damage, oxidant capacity, CRP measured. A second RCT (PMID 30714233) tested an Ascophyllum/Fucus combination with chromium picolinate on glycemic markers."
  },
  {
   "name": "Haskap Berry (Lonicera caerulea) Powder",
   "pmid": "35215430",
   "rationale": "Anthocyanin-rich blue honeysuckle berry. Double-blind placebo-controlled trial in 30 male recreational runners assessing submaximal, maximal and 5 km time-trial performance after berry ingestion. Small, male-only exercise study; a larger microbiome-focused trial is registered (protocol only)."
  },
  {
   "name": "Cistus incanus Extract (CYSTUS052, polymeric polyphenols)",
   "pmid": "19828122",
   "rationale": "Highly polymeric polyphenol extract of rockrose. Prospective randomized placebo-controlled study in 160 patients with upper respiratory tract infection. Acute-illness endpoint rather than ageing outcomes; the extract is mostly used as a tea or lozenge in Europe."
  }
 ]
}
```

## Points de vigilance
- Muscadine : l'essai retenu est négatif sur le critère principal (dilatation flux-dépendante).
- Propolis : risque d'allergie chez les personnes sensibles aux produits de la ruche ; essai en traitement adjuvant.
- Extrait de fruit de café : contient de la caféine.
- Açaí, mûre noire, baie haskap, pruneau : études petites ou courtes ; effets sur critères intermédiaires.
- Interactions possibles avec les anticoagulants ou antidiabétiques pour certains extraits : à discuter avec un médecin ou un pharmacien.

Non vérifié : les doses, la biodisponibilité et la qualité des produits commerciaux n'ont pas été examinées ; seuls les résumés PubMed ont été lus.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.