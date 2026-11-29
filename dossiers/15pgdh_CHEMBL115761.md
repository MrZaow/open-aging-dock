# Audit IA — `CHEMBL115761` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL115761`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `C(#Cc1ccc2[nH]nnc2c1)CN1CCC(Cc2ccccc2)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-11.015 kcal/mol`** (conformations : `-11.062` / `-10.969` kcal/mol)
- Dispersion inter-conformations : `0.093 kcal/mol`
- Nouveaute : Tanimoto max `0.16` · QED `0.7498`
- Contacts de poche : `15` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, PRO183_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.192 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 330.44` · `AlogP = 3.26` · `QED = 0.75` · `PSA = 44.81` · `HBA/HBD = 3/1` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Glutamate receptor ionotropic, NMDA 1 | Homo sapiens | `IC50` | **`420 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Glutamate receptor ionotropic, NMDA 1 a `420 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL115761` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. L'activite annotee est au-dessus du seuil — je ne rejette pas

ChEMBL, interroge cette session : **`Glutamate receptor ionotropic, NMDA 1`, `IC50 = 420 nM`** (Homo sapiens).

`420 nM` est **au-dessus** de la barre des `100 nM` du projet. La regle `FAIL_KNOWN_OFFTARGET` ne se declenche pas, et il serait malhonnete de rejeter sur cette base. `3` mesures au total, `0` publication PubMed.

Mais une activite `NMDA` sous le micromolaire sur une molecule destinee a une **administration chronique chez le sujet age** n'est pas negligeable : la modulation `NMDA` touche la cognition, et c'est la population la plus exposee. Le dossier appelle donc une mesure, pas un classement.

### 2. L'interet principal de ce candidat est ailleurs : il eclaire les molecules de novo du projet

### Le motif 4-benzylpiperidine traverse la file — y compris les molecules de novo

Recherche de sous-structure RDKit faite ici sur les 40 molecules de la file : **6 portent le motif 4-benzylpiperidine**. Les voici : `AI_PERI_07`, `CHEMBL4300673`, `AI_PERI_06`, `AI_PERI_04`, `CHEMBL115761`, `CHEMBL123937`.

Trois d'entre elles sont des composes de catalogue a pharmacologie centrale mesuree, dont **`CHEMBL115761` (`Glutamate receptor ionotropic, NMDA 1`, `IC50 = 420 nM`)** et **`CHEMBL123937` (`Sigma non-opioid intracellular receptor 1`, `Ki = 11 nM`)**.

**Les trois autres sont les molecules concues de novo par le projet** (`AI_PERI_04`, `AI_PERI_06`, `AI_PERI_07`). Tanimoto de Morgan (r=2, 2048 bits) calcules ici :

| Molecule de novo | vs `CHEMBL115761` (NMDA) | vs `CHEMBL123937` (sigma-1) |
|---|---|---|
| `AI_PERI_04` | `0.387` | `0.181` |
| `AI_PERI_06` | `0.484` | `0.141` |
| `AI_PERI_07` | `0.455` | `0.139` |

`AI_PERI_06` et `AI_PERI_07` partagent en outre un **squelette de Murcko generique identique** : `CC(C1CCC(CC2CCCCC2)CC1)C1CCC2CCCC2C1`.

Ces similarites (`0.39` a `0.48`) sont **en dessous** du seuil de nouveaute du projet : par la metrique employee, ces molecules sont legitimement neuves, et je ne remets pas ce point en cause. Mais la mesure dit autre chose : **le generateur de novo a reutilise un chassis deja present dans la chimiotheque criblee, ou il porte deux pharmacologies centrales puissantes.** La nouveaute au sens Tanimoto et la nouveaute au sens du squelette ne sont pas la meme chose, et c'est la seconde qui gouverne les hors-cibles.

Consequence operationnelle concrete, et elle me concerne directement : au tour precedent j'ai promu `AI_PERI_07` comme le meilleur candidat de cette file. Cette analyse ne l'infirme pas — l'acylation de la piperidine y supprime l'azote basique, et c'est bien ce qui detruit le pharmacophore NMDA. Mais elle ajoute une experience a faire : **un contre-dosage `sigma-1`**, puisqu'un compose du meme chassis atteint `11 nM` sur cette cible dans la file meme. Les ligands `sigma-1` requierent generalement un azote basique, donc je m'attends a ce que `AI_PERI_07` soit propre — mais c'est une prediction testable, pas une hypothese a laisser implicite.


### 3. Ce que cela change, concretement

Rien de ce que j'ai conclu sur `AI_PERI_07` au tour precedent n'est invalide : son absence d'analogue ChEMBL a `70 %` de similarite reste vraie, et la suppression de l'azote basique par acylation reste la modification qui detruit le pharmacophore `NMDA`. Les similarites mesurees ici (`0.39` a `0.48`) sont bien en dessous de ce seuil.

Mais la lecture change de niveau. **La nouveaute au sens Tanimoto et la nouveaute au sens du squelette sont deux choses differentes, et c'est la seconde qui gouverne le profil hors-cible.** Deux molecules peuvent etre a `0.45` de Tanimoto et partager le chassis qui porte l'activite.

Trois recommandations qui en decoulent directement :

1. **Ajouter un regroupement par squelette de Murcko** au filtre de nouveaute, en complement du Tanimoto. Cout : quelques lignes de RDKit. Il aurait signale les trois `AI_PERI` comme partageant un chassis de la chimiotheque, et il replierait aussi les cinq naphtols `5-LOX` et les trois enols `LDHA` de cette file.
2. **Contre-doser `NMDA` et `sigma-1`** sur les molecules `AI_PERI` si elles sont synthetisees — les deux pharmacologies sont presentes sur ce chassis dans la file meme.
3. **Verifier ce que le generateur de novo a recu en entree.** S'il a vu la chimiotheque criblee, le fait qu'il reutilise un chassis aminergique n'est pas un hasard, et c'est corrigeable par une penalite de squelette dans la fonction objectif.

### 4. Ce qu'il faudrait mesurer sur ce candidat precis

1. **Dosage enzymatique `15-PGDH`** : jamais fait, et c'est la seule donnee qui tranche.
2. **Contre-dosage `NMDA` fonctionnel** pour situer l'activite `420 nM` dans des conditions proches de l'usage.
3. **Panel aminergique**, le dossier ChEMBL comptant `3` mesures seulement.

### 5. Descripteurs et pose

`cLogP = 3.26`, `TPSA = 44.81 A2`, `MW = 330.4`, azote basique present. Pose : `-11.015 kcal/mol` — **troisieme score de la file** — `15` contacts dont **`1` polaire** seulement, dynamique `STABLE_BINDER` a `RMSD 1.192 A`.

Un unique contact polaire dans une poche construite autour du cofacteur `NAD`, pour le troisieme meilleur score de la file : c'est exactement le biais anti-polaire que j'ai mesure sur l'ensemble des candidats.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. L'activite `NMDA` annotee (`420 nM`) est au-dessus du seuil de rejet et le dossier ChEMBL est trop mince pour conclure. La valeur de ce candidat est surtout informative : il etablit que le chassis 4-benzylpiperidine des trois molecules de novo du projet est deja present dans la chimiotheque criblee, porteur de deux pharmacologies centrales puissantes.
---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct, descripteurs et sous-structures RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*