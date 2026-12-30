<!-- task_key=atlas_expansion:otc:marine_lipids_micronutrients:w3 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion : lipides marins, vitamines liposolubles, oligo-éléments et stérols (vague 3)

Dix candidats OTC, chacun appuyé sur un résumé PubMed lu chez l'humain. Absence contrôlée par recherche de nom dans l'atlas, le backlog et les données publiques du site ; un doublon sous un autre nom reste possible. La présence ici ne signifie pas que le produit est efficace : plusieurs sources sont neutres ou montrent un risque.

## Points d'attention
- **Levure au sélénium** : risque accru de carcinome épidermoïde (PMID 14519754). Dans la même étude, les critères secondaires initiaux montraient moins de cancers au total (PMID 8971064), et une analyse secondaire trouve plus de diabète de type 2 sous sélénium 200 µg/j (HR 1,55 ; PMID 17620655 ; ce résumé ne précise pas la forme).
- **Vitamine K1** : antagonise les anticoagulants antivitamine K (connaissance pharmacologique établie, non vérifiée pour ce rapport) ; toute prise sous anticoagulant se discute avec le médecin.
- **Huile de foie de morue** : teneur en vitamine A à vérifier selon le produit (mémoire, non vérifié).
- **Acide palmitoléique (oméga-7) écarté** : l'essai contrôlé qui le soutenait (PMID 25499944) est rétracté.
- Les doses citées sont celles observées dans les essais, pas des recommandations.

## Candidats

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Krill Oil (Phospholipid Omega-3, Euphausia superba)",
      "pmid": "38776073",
      "rationale": "Forme phospholipidique marine distincte, sans fiche propre repérée. Résultats discordants sur le genou : ECR de 262 personnes arthrosiques (2 g/j, 24 semaines) sans effet sur la douleur (différence -0,3/100 ; IC95 % -6,9 à 6,4) ; un autre ECR de 235 personnes (4 g/j, 6 mois, PMID 35880828) trouve un bénéfice modeste (-5,18/100). À classer avec prudence."
    },
    {
      "name": "n-3 Docosapentaenoic Acid (DPA, 22:5n-3) Concentrate",
      "pmid": "31740197",
      "rationale": "Fraction oméga-3 distincte d'EPA et DHA. Croisé en double aveugle chez 12 femmes (1 g/j pendant 6 jours de DPA pur) : hausse du DPA et de l'EPA dans les phospholipides des globules rouges. Données de métabolisme seulement, aucun critère clinique."
    },
    {
      "name": "Plant Sterol Esters (Phytosterols)",
      "pmid": "24780090",
      "rationale": "Distinct des esters de stanols. Méta-analyse de 124 études (stérols et stanols) : 0,6 à 3,3 g/j réduisent le LDL-cholestérol de 6 à 12 % en moyenne, avec des relations dose-réponse comparables pour les deux familles. Marqueur lipidique, pas d'événements cardiovasculaires dans ce résumé."
    },
    {
      "name": "Mixed Palm Tocotrienols (Tocotrienol-Rich Vitamin E)",
      "pmid": "24699052",
      "rationale": "Mélange distinct du delta-tocotriénol et des tocophérols. ECR de 121 personnes avec lésions de la substance blanche (200 mg deux fois par jour, 2 ans) : progression du volume des lésions moindre qu'avec placebo à 2 ans (P=0,018), pas à 1 an. Critère de substitution ; affiliations liées à la filière huile de palme et à un laboratoire."
    },
    {
      "name": "Selenium-Enriched Yeast (Selenized Yeast)",
      "pmid": "14519754",
      "rationale": "Forme distincte de la sélénométhionine seule, à signaler surtout pour la sécurité : essai NPC, 1312 patients avec antécédent de cancer cutané, 200 µg/j : pas de prévention du carcinome basocellulaire, risque accru de carcinome épidermoïde (HR 1,25 ; IC95 % 1,03-1,51) et de cancer cutané non mélanome total (HR 1,17)."
    },
    {
      "name": "Shark Liver Oil Alkylglycerols",
      "pmid": "34146594",
      "rationale": "Lipides éthers précurseurs de plasmalogènes. Croisé contre placebo chez 10 hommes en surpoids ou obèses (4 g/j, 3 semaines) : hausse des plasmalogènes, baisse du cholestérol libre, des triglycérides et de la CRP. Très petit essai, marqueurs seulement."
    },
    {
      "name": "Cod Liver Oil",
      "pmid": "36215222",
      "rationale": "Huile de foie (oméga-3 et vitamines liposolubles), forme distincte de l'huile de poisson. ECR de 34 601 adultes en Norvège (5 mL/j, 10 µg de vitamine D, jusqu'à 6 mois) : aucune réduction de la COVID-19 ni des autres infections respiratoires aiguës."
    },
    {
      "name": "Vitamin K1 (Phylloquinone)",
      "pmid": "18922041",
      "rationale": "Distincte des fiches K2. Essai ECKO : 440 femmes ménopausées ostéopéniques, 5 mg/j pendant 2 ans (jusqu'à 4) : aucune protection de la densité osseuse ; moins de fractures cliniques (9 contre 20) et de cancers (3 contre 12), critères secondaires sans puissance suffisante. Interaction avec les anticoagulants antivitamine K à signaler impérativement."
    },
    {
      "name": "Pentadecanoic Acid (C15:0)",
      "pmid": "39069269",
      "rationale": "Acide gras saturé à chaîne impaire vendu en complément. ECR de 30 jeunes adultes en surpoids ou obèses (200 mg/j, 12 semaines) : hausse du C15:0 plasmatique, sans événement indésirable significatif ; les améliorations hépatiques ne concernent qu'un sous-groupe défini après traitement par le taux atteint."
    },
    {
      "name": "Geranylgeraniol (GG)",
      "pmid": "42807157",
      "rationale": "Isoprénoïde liposoluble vendu comme soutien de la CoQ10. ECR de 150 adultes sur 8 semaines : la GG seule ne change pas la CoQ10 plasmatique par rapport au placebo. Signal négatif sur l'argument principal ; un auteur siège au conseil scientifique d'une marque de compléments."
    }
  ]
}
```

## Non vérifié
Lecture limitée aux résumés ; errata signalés par PubMed (dont ceux de PMID 38776073 et 35880828) non lus ; statut réglementaire des produits non vérifié.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.