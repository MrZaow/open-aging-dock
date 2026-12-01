# Audit IA - `CHEMBL117004` sur `15-PGDH`

- **Candidat** : `15pgdh_CHEMBL117004` - ChEMBL37, phase annoncee `Catalog`
- **InChIKey recalcule depuis le SMILES** : `FMSSZDIKCKZIRN-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

| grandeur | valeur |
|---|---|
| consensus | `-9.965 kcal/mol` |
| conformation 1 (`9PFL`) | `-10.392` |
| conformation 2 (`9PFM`) | `-9.537` |
| contacts | `13`, dont `1` polaire |
| Tanimoto max annonce | `0.2083` |
| QED | `0.625` |

Ecart entre conformations : **`0.855 kcal/mol`**, parmi les plus eleves du lot.

## 2. Identite resolue (verifiee cette session)

- **InChIKey exact** -> **`CHEMBL117004`**, sans nom, **aucun mecanisme declare**.

## 3. Deux raisons independantes d'ecarter

### a. La molecule amarree n'est pas celle qui circulerait

Alerte **BRENK** : `phenol_ester`. Confirme par sous-structure : `c[OX2]C(=O)[#6]`
- un **ester d'aryle**, ici un phenylacetate porte par un phenol. Les esters
d'aryle sont hydrolyses par les esterases plasmatiques et hepatiques.

Ce qui reste apres hydrolyse est l'**amide d'aminophenol** `[NX3]c:cO`, egalement
confirme par sous-structure. Les aminophenols sont une classe de toxicite
etablie : `aminophenol` + hepatotoxicite/nephrotoxicite donne **164 articles**
(verifie cette session). Le precedent le plus connu de ce motif est le metabolite
reactif du paracetamol.

> **Le projet a amarre l'ester.** La pose decrite, les `13` contacts, les
> `-9.965 kcal/mol` portent sur une structure que l'organisme defait. C'est
> exactement le defaut deja releve sur le **quinestrol** et le **desoxycorticosterone
> pivalate** dans un lot precedent : le profilage porte sur la molecule dessinee,
> jamais sur celle qui est liberee.

### b. Sa seule mesure est un resultat negatif

| Cible | Relation | Valeur |
|---|---|---|
| Cholesteryl ester transfer protein | **`>`** | `300000 nM` |

`> 300 micromolaire`, c'est-a-dire **aucune activite detectable**. Cette entree
existe dans ChEMBL comme **point negatif d'une serie d'inhibiteurs de la CETP**
(`CETP inhibitor` : **301 articles**) : elle a ete synthetisee, testee, et jugee
inactive.

Un filtre qui ne lit que `value_nM` sans lire `standard_relation` voit ici
`300000` et conclut, correctement, « au-dessus du seuil ». Mais il manque le
fait que **ce nombre n'est pas une affinite, c'est l'absence d'affinite**. La
molecule n'a aucune pharmacologie connue, et ce n'est pas faute d'avoir ete
testee.

## 4. Signalement de methode

`standard_relation` est un champ que le contre-criblage du projet n'utilise pas.
Confondre `= 300000 nM` et `> 300000 nM` est sans consequence sur ce candidat-ci,
mais ne le serait pas sur un `< 10 nM`, qui signifie « au moins aussi puissant
que 10 nM » et doit etre traite comme disqualifiant. **Le champ est present dans
la reponse de l'API et ne coute rien a lire.**
