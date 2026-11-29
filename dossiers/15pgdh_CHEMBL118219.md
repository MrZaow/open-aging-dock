# Audit IA — `CHEMBL118219` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL118219`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Fc1ccc(C2=CCC[C@@H](CN3CC=C(c4ccccc4)CC3)C2)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.87 kcal/mol`** (conformations : `-11.058` / `-10.683` kcal/mol)
- Dispersion inter-conformations : `0.375 kcal/mol`
- Nouveaute : Tanimoto max `0.1667` · QED `0.6756`
- Contacts de poche : `17` dont `2` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `0.941 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 347.48` · `AlogP = 5.80` · `QED = 0.68` · `PSA = 3.24` · `HBA/HBD = 1/0` · `RotB = 4` · violations Ro5 : `1`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| D(2) dopamine receptor | Rattus norvegicus | `IC50` | **`76 nM`** |

> Hors-cible le plus puissant : **D(2) dopamine receptor a `76 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL118219` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Hors-cible sous le seuil : recepteur `D2` a `76 nM`

ChEMBL, interroge cette session : **`D(2) dopamine receptor`, `IC50 = 76 nM`** (Rattus norvegicus). Sous la barre des `100 nM` du projet, donc `FAIL_KNOWN_OFFTARGET`.

Une affinite `D2` a `76 nM` est une pharmacologie d'antipsychotique. En administration chronique chez le sujet age, cela signifie syndrome extrapyramidal, dyskinesie tardive et instabilite posturale — c'est-a-dire des chutes, dans la population que le traitement vise a renforcer. Les antipsychotiques portent d'ailleurs un avertissement de surmortalite chez le sujet age dement.

### 2. Alerte structurale : le noyau de la `MPTP`

Recherche de sous-structure RDKit faite ici : la molecule contient un motif **4-aryl-1,2,3,6-tetrahydropyridine**.

C'est le coeur de la `MPTP` (1-methyl-4-phenyl-1,2,3,6-tetrahydropyridine), la neurotoxine qui detruit selectivement les neurones dopaminergiques de la substance noire et qui sert de modele animal standard de la maladie de Parkinson.

**Je dois etre precis sur la portee de cette alerte** : la toxicite de la `MPTP` passe par son oxydation par la `MAO-B` en ion pyridinium `MPP+`, qui est ensuite concentre par le transporteur de la dopamine. Ici l'azote de la tetrahydropyridine porte un bras `CH2` vers un cyclohexene, pas un methyle. **Je n'affirme donc pas que cette molecule est neurotoxique** — je constate qu'elle porte le toxicophore et que la question doit etre tranchee experimentalement, pas par analogie.

Ce qui rend l'alerte serieuse plutot que theorique, c'est la conjonction : le meme compose porte le toxicophore dopaminergique **et** une affinite `D2` a `76 nM`, donc une distribution vers les memes tissus. Un test d'oxydation par la `MAO-B` est un prealable absolu a tout usage in vivo.

### 3. Une molecule sans surface polaire

Descripteurs calcules ici : `TPSA = 3.24 A2`. Pour donner l'echelle, c'est la **plus faible surface polaire de toute la file d'audit**, et c'est une valeur quasi nulle dans l'absolu — la molecule n'a pratiquement aucun atome capable de faire une liaison hydrogene avec le solvant ou avec la proteine. Avec `cLogP = 5.8` et `MW = 347.5`, c'est un corps gras.

Or la cible est une **deshydrogenase a cofacteur `NAD+`**, dont le site actif est organise autour d'un nucleotide tres polaire. Une molecule a `TPSA 3.24` ne peut pas etablir de reconnaissance specifique dans un tel environnement : elle peut s'y loger, pas s'y reconnaitre.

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


Ce candidat est la demonstration par l'absurde : `TPSA 3.24`, et pourtant **6e sur 40** au classement.

### 4. La pose

`-10.87 kcal/mol`, `17` contacts dont `2` polaires, `RMSD` moyen de dynamique `0.941 A` — formellement une bonne pose. Elle ne change rien au verdict : le probleme n'est pas la plausibilite de la liaison, il est la pharmacologie deja etablie de la molecule et son alerte structurale.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Affinite `D2` a `76 nM` sous le seuil du projet, incompatible avec une administration chronique geriatrique, **et** presence du toxicophore 4-aryl-tetrahydropyridine de la `MPTP` sur une molecule qui se distribue justement vers le systeme dopaminergique. A ecarter sans contre-expertise.
---

*Note de methode : ce dossier distingue explicitement ce qui est mesure (valeurs ChEMBL/PubMed interrogees en direct, descripteurs RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*