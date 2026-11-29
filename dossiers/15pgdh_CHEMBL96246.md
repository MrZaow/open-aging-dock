# Audit IA — `CHEMBL96246` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL96246`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `C(=C/C1CCN(Cc2ccccc2)CC1)/c1noc2ccccc12`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-11.066 kcal/mol`** (conformations : `-10.984` / `-11.149` kcal/mol)
- Dispersion inter-conformations : `0.165 kcal/mol`
- Nouveaute : Tanimoto max `0.169` · QED `0.6947`
- Contacts de poche : `15` dont `2` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD301_A, PHE185_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.169 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 318.42` · `AlogP = 4.75` · `QED = 0.69` · `PSA = 29.27` · `HBA/HBD = 3/0` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Acetylcholinesterase | Homo sapiens | `IC50` | **`210 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Acetylcholinesterase a `210 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL96246` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Ce que dit ChEMBL, et ce qu'il ne dit pas

Une seule activite quantifiee : **`acetylcholinesterase` humaine, `IC50 = 210 nM`**. C'est **au-dessus** du seuil de `100 nM` du projet : la regle `FAIL_KNOWN_OFFTARGET` ne se declenche pas, et ce serait malhonnete de rejeter sur cette base.

Mais une seule mesure, ce n'est pas un profil propre — c'est un dossier vide. `1` mesure(s) au total dans ChEMBL, `0` publication PubMed sur l'identifiant. L'absence d'annotation hors-cible ici est une **absence de donnees**, pas une preuve de selectivite.

### 2. Le chassis, lui, est parlant

Le `SMILES` est `C(=C/C1CCN(Cc2ccccc2)CC1)/c1noc2ccccc12`. On y lit deux motifs tres identifiables de la pharmacologie du systeme nerveux central :

- une **benzylpiperidine** — le pharmacophore de liaison au site peripherique de l'acetylcholinesterase, celui du donepezil ;
- un **benzisoxazole relie a la piperidine**, motif du chassis des antipsychotiques de la famille risperidone/paliperidone.

*(Inference structurale de ma part, a verifier : je constate les motifs, je n'ai pas mesure d'affinite sur ces cibles. Mais l'`IC50` `acetylcholinesterase` a `210 nM` est coherente avec la premiere lecture, et c'est justement ce qui empeche de considerer le dossier comme vide.)*

### 3. Le risque specifique a la population visee

Le projet vise une **administration chronique chez le sujet age**. Deux proprietes calculees ici posent probleme dans ce contexte precis :

- `cLogP = 4.75` combine a **un azote basique**. C'est la combinaison classiquement associee au blocage du canal `hERG` et a l'accumulation lysosomale. Elle n'implique rien a elle seule, mais elle impose un test.
- Une inhibition de l'acetylcholinesterase, meme a `210 nM`, produit en chronique bradycardie et syncopes — donc des chutes, dans la population meme que le traitement cherche a renforcer.

### 4. La pose, elle, est bonne

`-11.066 kcal/mol` avec un ecart inter-conformations de `0.165 kcal/mol`, `15` contacts, un contact avec le cofacteur `NAD`, et une dynamique moleculaire a 310 K qui conclut `STABLE_BINDER` avec un `RMSD` moyen de `1.169 A`. Deuxieme score de la file.

Il faut toutefois le lire avec la mesure suivante.

### Mesure commune : le classement d'amarrage est anti-polaire

Avant d'entrer dans le cas particulier, une mesure faite sur **l'ensemble des 40 molecules de la file d'audit**, descripteurs RDKit calcules pendant cette session, correlation de Spearman entre la qualite d'amarrage (`-consensus_kcal`) et chaque descripteur :

| Variable | rho |
|---|---|
| Surface polaire topologique (`TPSA`) | **`-0.390`** |
| Nombre de contacts polaires dans la pose | **`-0.402`** |
| Lipophilie calculee (`cLogP`) | `+0.249` |
| Nombre total de contacts | `+0.060` |

Deux choses a en tirer, et elles comptent pour interpreter n'importe quel score de cette file :

1. **Le nombre de contacts n'explique rien** (`rho = +0.060`, soit zero). Le classement n'est donc pas porte par la complementarite de forme.
2. **La polarite est penalisee**, deux fois : par la surface polaire de la molecule (`-0.390`) et par le nombre de liaisons polaires effectivement formees dans la pose (`-0.402`). Plus une molecule fait de liaisons hydrogene dans le site, plus son score se degrade.

C'est la signature classique d'une fonction de score qui sous-estime le cout de desolvatation : enfouir une surface apolaire ne coute presque rien au score, enfouir un donneur de liaison hydrogene coute cher en realite et pas assez dans le calcul. `26/40` molecules de la file ont un `cLogP > 4`.

Consequence pratique : **le haut de ce classement selectionne de la graisse, pas de la reconnaissance moleculaire.** Et le candidat que j'ai juge le plus prometteur de toute la file au tour precedent, `AI_PERI_07` (`TPSA = 104.97`), n'arrive qu'en **15e position sur 40** — le classement travaille contre les molecules les plus plausibles.


Avec `TPSA = 29.27 A2` et `2` contacts polaires, ce candidat est du bon cote de ce biais : une partie de son score vient de sa surface apolaire enfouie.

### 5. Ce qu'il faudrait pour trancher

Trois experiences, dans cet ordre, peu couteuses :

1. **Dosage enzymatique `15-PGDH`** — l'activite sur la cible n'a jamais ete mesuree, seulement calculee.
2. **Contre-dosage `hERG`** — impose par la combinaison azote basique + `cLogP 4.75`.
3. **Panel de selectivite** sur les cibles aminergiques centrales (`D2`, `5-HT2A`, `alpha-1`), suggere par le chassis benzisoxazole-piperidine.

Si le `hERG` est propre et que la `15-PGDH` est touchee sous le micromolaire, le dossier redevient interessant. Sinon il rejoint la serie monoaminergique deja ecartee dans cette file.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Le seul hors-cible annote (`acetylcholinesterase`, `210 nM`) est au-dessus du seuil de rejet, donc je ne rejette pas. Mais le dossier ChEMBL est quasi vide et le chassis est celui de deux familles de psychotropes : l'absence d'annotation ne vaut pas selectivite.
---

*Note de methode : ce dossier distingue explicitement ce qui est mesure (valeurs ChEMBL/PubMed interrogees en direct, descripteurs RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*