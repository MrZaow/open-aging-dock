# Audit IA — `CHEMBL111748` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL111748`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `COc1ccc2cccc(CCNC(=O)CCc3ccccc3)c2c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.261 kcal/mol`** (conformations : `-10.56` / `-9.961` kcal/mol)
- Dispersion inter-conformations : `0.599 kcal/mol`
- Nouveaute : Tanimoto max `0.2254` · QED `0.7056`
- Contacts de poche : `15` dont `4` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.098 A` · interaction `-37.2 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 333.43` · `AlogP = 4.14` · `QED = 0.71` · `PSA = 38.33` · `HBA/HBD = 2/1` · `RotB = 7` · violations Ro5 : `0`

## 3. Bioactivites annotees — 5 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Melatonin receptor | Homo sapiens | `IC50` | **`2610 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Melatonin receptor a `2610 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL111748` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Une septieme variante de l'angle mort des unites, et la plus sournoise

Le dossier automatique annonce `5` mesures mais une seule cible quantifiee. Voici pourquoi.

La mesure la plus informative de ce compose est :

> `Kd = 9.62E-7` — **unite : `None`**, affinite sur le recepteur de la melatonine, membranes de pars tuberalis ovine.

La valeur est ecrite en **notation scientifique et sans unite**. Lue correctement, `9.62E-7` **molaire** vaut **`962 nM`**. Un filtre qui exige `standard_units == "nM"` l'ignore purement et simplement.

Ce n'est pas la meme faille que les `microg/mL` ou les `mg/kg` que j'ai documentes : ici l'unite n'est pas *autre*, elle est **absente**, alors que la grandeur est bien une affinite. C'est le cas le plus difficile a detecter automatiquement.

La seconde mesure, elle, est correctement annotee : `IC50 = 2610 nM` sur le meme recepteur.

### 2. Ce que fait reellement la molecule

Deux essais fonctionnels tranchent le sens de l'activite :

- *Indice d'activite `AMPc`* = `0.0` : **aucune activite intrinseque**.
- *Blocage de l'effet inhibiteur de la melatonine a `1 nM`* : le compose **s'oppose** a l'agoniste naturel.
- *Activite intrinseque a `10 microM`* : `no activity`.

C'est donc un **antagoniste du recepteur de la melatonine**, avec une affinite de `962` a `2610 nM`.

### 3. Verdict et reserve

`962 nM` est **au-dessus** du seuil de `100 nM` du projet : le candidat passe, et je ne le rejette pas sur ce chiffre.

Mais il faut mesurer ce que signifie un antagoniste melatoninergique dans un programme de longevite. La melatonine structure le rythme circadien, et la perturbation circadienne est elle-meme un facteur reconnu du vieillissement. Un antagoniste, meme micromolaire, pris chroniquement, agit contre un systeme que le programme n'a pas interet a perturber. **C'est une raison de contre-doser, pas de rejeter.**

### 4. Ce qu'il faut mesurer

1. **Dosage enzymatique `15-PGDH`** — jamais effectue.
2. **Contre-dosage `MT1`/`MT2` humains** : l'essai existant est ovin, et l'affinite humaine peut differer d'un ordre de grandeur.
3. Si l'activite sur la cible est micromolaire comme l'antagonisme melatoninergique, le candidat est a abandonner faute de fenetre.

### 5. Descripteurs

`cLogP = 4.14`, `TPSA = 38.33 A2`, `MW = 333.4`, `7` liaisons rotatives, amarrage `-10.261 kcal/mol`, `max Tanimoto = 0.2254`.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Antagoniste du recepteur de la melatonine a `962`-`2610 nM`, au-dessus du seuil. Le point a retenir pour le pipeline est la forme de la mesure : un `Kd` ecrit `9.62E-7` **sans unite**, invisible a tout filtre qui exige `nM`.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*