# Audit IA — `CHEMBL107541` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL107541`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1ccccc1COc1ccc2c(C)c(C)c(=O)oc2c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.364 kcal/mol`** (conformations : `-10.639` / `-10.089` kcal/mol)
- Dispersion inter-conformations : `0.550 kcal/mol`
- Nouveaute : Tanimoto max `0.2388` · QED `0.6761`
- Contacts de poche : `15` dont `2` polaire(s)
- Residus contactes : `ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, MET143_A, MET213_A, NAD302_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.83 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 294.35` · `AlogP = 4.30` · `QED = 0.68` · `PSA = 39.44` · `HBA/HBD = 3/0` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 6 mesures ChEMBL, 3 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Amine oxidase [flavin-containing] B | Rattus norvegicus | `IC50` | **`8.71 nM`** |
| Amine oxidase [flavin-containing] A | Rattus norvegicus | `IC50` | **`2290.87 nM`** |
| Acetylcholinesterase | Homo sapiens | `IC50` | **`3000 nM`** |

> Hors-cible le plus puissant : **Amine oxidase [flavin-containing] B a `8.71 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL107541` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Inhibiteur puissant et selectif de la monoamine oxydase B

ChEMBL, interroge cette session : **`Amine oxidase [flavin-containing] B`, `IC50 = 8.71 nM`** (Rattus norvegicus).

`8.71 nM`, soit **11.5 fois sous le seuil de `100 nM`** du projet. La regle `FAIL_KNOWN_OFFTARGET` s'applique sans discussion.

La selectivite est nette : `Amine oxidase [flavin-containing] A` a `2290.87 nM`, soit un facteur **263** en faveur de la forme B. Ce profil — `MAO-B` nanomolaire, `MAO-A` micromolaire — est la signature recherchee de la classe des inhibiteurs utilises en neurologie.

Le chassis est coherent : le `SMILES` `Cc1ccccc1COc1ccc2c(C)c(C)c(=O)oc2c1` est une **coumarine 3,4-disubstituee portant un ether benzylique**, chimiotype classique et bien documente d'inhibition de la `MAO-B`.

### 2. Pourquoi c'est disqualifiant pour un usage chronique preventif

L'inhibition de la `MAO-B` n'est pas un effet lateral discret : c'est une **intervention sur le metabolisme des monoamines centrales**, utilisee en therapeutique comme traitement de fond de la maladie de Parkinson.

Dans le contexte vise — administration chronique a des sujets ages pour restaurer la masse musculaire — cela pose trois problemes :

- **Effets centraux** (insomnie, agitation, hallucinations chez le sujet age) a une dose produisant une exposition tissulaire utile.
- **Interactions medicamenteuses** avec les serotoninergiques, frequents dans cette population, avec un risque de syndrome serotoninergique. Le risque est reduit par la selectivite B, il n'est pas nul aux doses elevees ou la selectivite se perd.
- **Facteur de confusion experimental** : la `MAO-B` augmente avec l'age et son inhibition a des effets propres sur le stress oxydatif. Un benefice observe serait difficile a attribuer a `15-PGDH`.

### 3. Une remarque sur la composition de la chimiotheque

Observation, pas reproche. Cette meme file contient `CHEMBL118219`, que j'ai rejete pour porter le toxicophore **4-aryl-tetrahydropyridine de la `MPTP`** — une neurotoxine dont l'activation **depend precisement de la `MAO-B`**.

Les deux composes n'ont aucun lien entre eux, et je ne suggere aucune interaction. Mais trouver dans la meme file un substrat potentiel de la `MAO-B` et un inhibiteur puissant de cette enzyme indique que **la chimiotheque criblee est riche en pharmacologie du systeme nerveux central**. C'est coherent avec les autres rejets de cette session : serie serotoninergique, antipsychotiques, ligand `sigma-1`, antagoniste `D4`, bloqueurs `alpha-1`.

Ce n'est pas un defaut du pipeline, c'est une propriete de la source. Mais elle implique qu'**un contre-criblage systematique sur les cibles aminergiques et les canaux centraux rapporterait beaucoup ici**, bien plus qu'un filtre generique.

### 4. Descripteurs et pose

`cLogP = 4.3`, `TPSA = 39.44 A2`, `MW = 294.4`. Pose : `-10.364 kcal/mol`, `15` contacts dont `2` polaires, dynamique `STABLE_BINDER` a `RMSD 1.83 A`.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Inhibition de la `MAO-B` a `8.71 nM`, 11.5 fois sous le seuil du projet, sur un chassis coumarine typique de cette classe. Pharmacologie centrale etablie, incompatible avec une administration chronique preventive chez le sujet age.
---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct, descripteurs et sous-structures RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*