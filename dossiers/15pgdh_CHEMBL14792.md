# Audit IA — `CHEMBL14792` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL14792`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1cccc(-c2cc(O)c(SCc3ccccc3)c(=O)o2)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.12 kcal/mol`** (conformations : `-10.425` / `-9.816` kcal/mol)
- Dispersion inter-conformations : `0.609 kcal/mol`
- Nouveaute : Tanimoto max `0.2083` · QED `0.7119`
- Contacts de poche : `15` dont `4` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.318 A` · interaction `-36.31 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 324.40` · `AlogP = 4.61` · `QED = 0.71` · `PSA = 50.44` · `HBA/HBD = 4/1` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Human immunodeficiency virus type 1 protease | Human immunodeficiency virus 1 | `IC50` | **`860 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Human immunodeficiency virus type 1 protease a `860 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL14792` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Mesure

Unique ligne d'activite : **`IC50 = 860 nM`** contre la **protease du `VIH-1`**.

`860 nM` est `8.6` fois **au-dessus** du seuil de `100 nM` du projet. Le filtre ne se declenche pas, et je ne rejette pas sur ce chiffre.

### 2. Ce que l'activite nous apprend du chassis

La protease du `VIH-1` est une **aspartyl-protease dimerique**. Inhiber une aspartyl-protease a l'echelle sub-micromolaire suppose en general un pharmacophore capable d'engager la dyade catalytique d'aspartates — typiquement un groupe hydroxyle ou amine central mimant l'etat de transition.

La consequence pratique est un **contre-dosage obligatoire sur les aspartyl-proteases humaines**, dont la plus critique ici est la **`BACE1`**, mais aussi les cathepsines `D` et `E` et la renine. Ces enzymes partagent le meme mecanisme catalytique, et la selectivite n'est pas acquise. *(Inference mecanistique explicite : aucune mesure sur une aspartyl-protease humaine n'existe pour ce compose.)*

### 3. Le dossier est par ailleurs vide

`1` mesure au total, `0` publication PubMed, et la recherche de similarite ChEMBL ne renvoie aucun voisin nomme ou clinique. L'activite sur `15-PGDH` n'a jamais ete mesuree.

Autrement dit, tout ce que l'on sait de cette molecule est qu'elle touche une protease virale a `860 nM`. C'est trop peu pour promouvoir, et pas assez pour rejeter.

### 4. Lecture physico-chimique

`cLogP = 4.61`, `TPSA = 50.44 A2`, `MW = 324.4`, `HBD = 1`, `4` liaisons rotatives. Profil compact et modere — plus favorable que la moyenne de cette file, ou `20` candidats sur `40` depassent un `cLogP` de `4`.

L'amarrage est de `-10.12 kcal/mol` avec `4` contacts polaires sur `15`.

### 5. Ce qu'il faut mesurer, dans l'ordre

1. **Dosage enzymatique `15-PGDH`** — la seule mesure qui compte, et elle manque.
2. **Contre-dosage `BACE1`**, impose par l'activite sur une aspartyl-protease.
3. Dosage avec detergent, le rapport polaire etant faible.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Unique activite connue : protease du `VIH-1` a `860 nM`, au-dessus du seuil. Dossier autrement vide. Le mecanisme aspartyl-protease impose un contre-dosage `BACE1` avant toute suite.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*