# Audit IA — `CHEMBL3317853` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3317853`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1cccc(C(=O)Nc2cccc(NC(=O)c3ccc(C(F)(F)F)cc3)c2)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.758 kcal/mol`** (conformations : `-10.265` / `-9.251` kcal/mol)
- Dispersion inter-conformations : `1.014 kcal/mol`
- Nouveaute : Tanimoto max `0.3125` · QED `0.6081`
- Contacts de poche : `14` dont `4` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A, PHE185_A, PRO183_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 398.38` · `AlogP = 5.52` · `QED = 0.61` · `PSA = 58.20` · `HBA/HBD = 2/2` · `RotB = 4` · violations Ro5 : `1`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Potassium channel subfamily K member 3 | Homo sapiens | `IC50` | **`3000 nM`** |
| Potassium channel subfamily K member 9 | Homo sapiens | `IC50` | **`30000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Potassium channel subfamily K member 3 a `3000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3317853` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Meme cible, meme puissance, meme chassis que `CHEMBL3317848` — et une lipophilie nettement plus mauvaise.**

| Cible | Valeur |
|---|---|
| Canal potassique K2P3.1 (**TASK-1**) | `IC50 = 3000 nM` |
| Canal potassique K2P9.1 (**TASK-3**) | `IC50 = 30000 nM` |

**Les valeurs sont identiques a celles de son congener**, qui ne differe que par le remplacement d'un benzamide par un 4-(trifluoromethyl)benzamide. **L'ajout du groupe trifluoromethyle ne change rien a la puissance et augmente le `cLogP` de `4.50` a `5.52`** — au-dela de la limite de Lipinski. C'est une modification qui coute sans rien rapporter, et elle illustre que le classement d'amarrage (`-9.761` contre `-9.758 kcal/mol`, soit `0.003` d'ecart) ne contient ici aucune information, ce qui est pour une fois exact.

**Les memes reserves s'appliquent.** TASK-1 est un canal potassique a deux domaines P exprime dans le myocarde auriculaire, les corps carotidiens et les motoneurones ; son blocage prolonge le potentiel d'action auriculaire. **Aucun hERG n'existe pour ce candidat.** Et le chassis **bis-anilide** est un liant proteique non specifique frequent.

**S'y ajoute ici une alerte propre.** `cLogP = 5.52` avec `QED = 0.608` — le plus bas des deux — et une **dispersion inter-conformations de `1.014 kcal/mol`** (`-10.265` contre `-9.251`), contre `0.382` pour son congener. Le consensus est donc nettement moins interpretable ici, pour une molecule chimiquement presque identique : **deux molecules quasi jumelles, deux degres de confiance tres differents dans le score, et rien dans le jeu publie ne le signale** puisque seul le consensus est affiche.

Je note **4 contacts polaires sur 14**, au-dessus de la mediane du vivier et nettement mieux que son congener (1 sur 15) — ce qui rend la pose un peu plus credible ici.

`max_tanimoto = 0.3125`.

**Donnees requises : hERG, panel de canaux cardiaques, solubilite cinetique et liaison aux proteines plasmatiques compte tenu du cLogP, et dosage 15-PGDH direct.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*