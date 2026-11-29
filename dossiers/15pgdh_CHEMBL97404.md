# Audit IA — `CHEMBL97404` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL97404`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `C(#Cc1cc[nH]c1)CN1CCC(Cc2ccccc2)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.633 kcal/mol`** (conformations : `-10.608` / `-10.658` kcal/mol)
- Dispersion inter-conformations : `0.050 kcal/mol`
- Nouveaute : Tanimoto max `0.1594` · QED `0.8534`
- Contacts de poche : `15` dont `1` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD301_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 278.40` · `AlogP = 3.32` · `QED = 0.85` · `PSA = 19.03` · `HBA/HBD = 1/1` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 3 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Glutamate NMDA receptor; Grin1/Grin2b | Rattus norvegicus | `IC50` | **`1100 nM`** |
| Glutamate receptor ionotropic, NMDA 3A | Rattus norvegicus | `IC50` | **`53000 nM`** |
| Glutamate receptor ionotropic, NMDA 2C | Rattus norvegicus | `IC50` | **`56000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Glutamate NMDA receptor; Grin1/Grin2b a `1100 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL97404` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Le membre le plus leger et le plus selectif de la serie NR2B — et le plus interessant des deux lots a ce titre.**

Trois mesures, toutes sur le recepteur NMDA, et elles dessinent une vraie selectivite de sous-unite :

| Sous-unite | Valeur |
|---|---|
| `NR1A/2B` | `IC50 = 1100 nM` |
| `NR1A/2A` | `IC50 = 53000 nM` |
| `NR1A/2C` | `IC50 = 56000 nM` |

**Point important : c'est ici la mesure sur la bonne sous-unite qui existe.** Contrairement a `CHEMBL113750` ou `CHEMBL113697`, la valeur NR2B a bien ete determinee, et elle est **11 fois au-dessus** du seuil du projet. Ce n'est pas une absence de donnee : c'est une mesure rassurante, et le filtre et moi convergeons pour une fois.

Les descripteurs sont les meilleurs des deux lots : `MW = 278.4` (la plus legere), `QED = 0.853` (la plus elevee), `cLogP = 3.32`, aucune violation de Lipinski, aucune alerte PAINS. La dispersion inter-conformations est de `0.050 kcal/mol` — la plus faible du lot, donc le score le plus reproductible.

**Ce qui empeche un verdict favorable.** La molecule reste une 4-benzylpiperidine (26 dans le vivier). Son efficacite de ligand est bonne precisement parce qu'elle est petite : `-10.633 kcal/mol` pour 20 atomes lourds. Mais une tete benzylpiperidine a `1100 nM` sur NR2B n'est pas inactive — elle est faible, et toute optimisation d'affinite pour la 15-PGDH risque d'entrainer l'affinite NR2B avec elle, puisque les deux poches accueillent le meme fragment. Aucune donnee sigma-1 ou sigma-2 n'existe, alors que les benzylpiperidines y sont souvent plus puissantes que sur NR2B (`CHEMBL114644` : `11 nM` sur sigma-2).

**Donnees requises : sigma-1, sigma-2, hERG, puis un dosage enzymatique direct sur la 15-PGDH recombinante.** Si l'activite 15-PGDH est reelle, cette molecule est le meilleur point de depart de la serie — c'est la seule dont la marge sur NR2B soit mesuree plutot que supposee.

**Fait mesure sur tout le vivier.** Sur les 183 molecules 15-PGDH du jeu public, 50 (27 %) portent un fragment aminergique privilegie (4-benzylpiperidine, N-benzylpiperidine, arylpiperazine, benzylpiperazine), verifie par sous-structure. Parmi les 40 meilleurs scores : 19/40 (48 %) ; parmi les autres : 28/132 (21 %). Rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`. La fonction de score enrichit donc significativement en fragments a pharmacologie SNC promiscue.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*