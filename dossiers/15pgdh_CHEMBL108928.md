# Audit IA — `CHEMBL108928` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL108928`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1c(C)c2ccc(OCc3cc(F)cc(F)c3)cc2oc1=O`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.76 kcal/mol`** (conformations : `-10.871` / `-10.649` kcal/mol)
- Dispersion inter-conformations : `0.222 kcal/mol`
- Nouveaute : Tanimoto max `0.25` · QED `0.6776`
- Contacts de poche : `17` dont `4` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A`
- MD GPU : `UNSTABLE_EJECTED` · RMSD moyen `5.459 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 316.30` · `AlogP = 4.27` · `QED = 0.68` · `PSA = 39.44` · `HBA/HBD = 3/0` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 6 mesures ChEMBL, 3 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Amine oxidase [flavin-containing] B | Rattus norvegicus | `IC50` | **`3.02 nM`** |
| Amine oxidase [flavin-containing] A | Rattus norvegicus | `IC50` | **`676.08 nM`** |
| Acetylcholinesterase | Homo sapiens | `IC50` | **`3000 nM`** |

> Hors-cible le plus puissant : **Amine oxidase [flavin-containing] B a `3.02 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL108928` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : inhibiteur de MAO-B a `3.02 nM`, selectif d'un facteur 224.**

- Monoamine oxydase B de rat : `IC50 = 3.02 nM` (ecart-type annonce < 10 %)
- Monoamine oxydase A de rat : `IC50 = 676.08 nM` — selectivite **B/A = 224**
- Acetylcholinesterase humaine : `IC50 = 3000 nM`

C'est 33 fois sous le seuil de `100 nM` du projet, avec une selectivite de sous-type qui signe une sonde pharmacologique optimisee, pas une activite parasite.

**Serie coumarine : une prediction verifiable.** Le vivier 15-PGDH contient **17 coumarines** (9.3 % des 183), identifiees par sous-structure `O=c1ccc2ccccc2o1`. Cinq d'entre elles ont ete interrogees dans ChEMBL au cours de cette session. Sur les deux qui portent une mesure de monoamine oxydase, **les deux sont des inhibiteurs nanomolaires de la MAO-B** : `CHEMBL108928` a `IC50 = 3.02 nM` et `CHEMBL107541` a `IC50 = 8.71 nM`. La coumarine substituee en 7 est un pharmacophore MAO-B etabli (PMID `19810674`, *J Med Chem* 2009, decouverte d'une classe de coumarines inhibitrices puissantes de la MAO-B ; 117 resultats PubMed sur la requete croisee coumarine x MAO-B). **Prediction testable : les 12 coumarines du vivier encore non caracterisees sont a fort risque d'inhibition MAO-B nanomolaire.** Un seul essai MAO-A/MAO-B sur ces 12 molecules trancherait, pour un cout derisoire compare au criblage deja realise.

Structure : 3,4-dimethylcoumarine substituee en 7 par un ether 3,5-difluorobenzylique — exactement la topologie des inhibiteurs MAO-B coumariniques decrits dans la litterature, ou la poche hydrophobe d'entree de la MAO-B accueille le benzyle et la cavite du substrat accueille la coumarine.

**Pourquoi c'est disqualifiant ici.** Une inhibition MAO-B chronique a `3 nM` modifie durablement le catabolisme des monoamines centrales. Le risque pratique majeur est l'interaction avec les inhibiteurs de recapture de la serotonine et avec les amines sympathomimetiques alimentaires — une population agee en prevention chronique est exactement celle qui cumule ces co-traitements. S'ajoute un biais d'interpretation propre a ce projet : la MAO-B augmente avec l'age, et un compose qui l'inhibe produira des effets comportementaux chez l'animal age qui pourraient etre attribues a tort a l'inhibition de la 15-PGDH.

Ce dernier point n'est pas une objection de securite mais une objection experimentale, et elle vaut pour les 12 autres coumarines du vivier : **tester une coumarine dans un modele de vieillissement sans mesurer la MAO-B, c'est s'exposer a un resultat positif pour la mauvaise raison.**

**Fait mesure sur tout le vivier.** Sur les 183 molecules 15-PGDH du jeu public, 50 (27 %) portent un fragment aminergique privilegie (4-benzylpiperidine, N-benzylpiperidine, arylpiperazine, benzylpiperazine), verifie par sous-structure. Parmi les 40 meilleurs scores : 19/40 (48 %) ; parmi les autres : 28/132 (21 %). Rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`. La fonction de score enrichit donc significativement en fragments a pharmacologie SNC promiscue.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*